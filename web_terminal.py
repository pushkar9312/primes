"""Authenticated browser terminal and its owner-only administration panel."""

from __future__ import annotations

import asyncio
import ipaddress
import json
import logging
import os
import re
import secrets
import shutil
import tempfile
import time
import zipfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Awaitable, Callable, Dict, Optional, Tuple
from urllib.parse import urlsplit

import aiohttp
from aiohttp import web
import asyncssh
import jwt

logger = logging.getLogger(__name__)

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "web_terminal_assets"
ASSET_BUNDLE = ROOT / "web_terminal_assets_bundle.zip"
ASSET_FILES = (
    "terminal.html",
    "terminal.css",
    "terminal.js",
    "admin.html",
    "admin.js",
    "xterm.js",
    "xterm.css",
    "addon-fit.js",
    "xterm-LICENSE",
    "addon-fit-LICENSE",
    "THIRD_PARTY_NOTICES.txt",
)
CONFIG_PATH = ROOT / "data" / "web_terminal_config.json"
BACKGROUND_PATH = ROOT / "data" / "web_terminal_background.gif"
ADMIN_COOKIE = "webterm_admin"
SESSION_COOKIE = "webterm_session"
TICKET_TTL = 15 * 60
SESSION_TTL = 2 * 60 * 60
MAX_ACTIVE_SESSIONS = 32


@dataclass
class Ticket:
    container: str
    owner_id: str
    expires_at: float
    failures: int = 0


@dataclass
class TerminalSession:
    container: str
    owner_id: str
    connection: Any
    expires_at: float
    process: Any = None
    last_seen: float = field(default_factory=time.monotonic)
    disconnected_at: Optional[float] = None


class WebTerminalError(RuntimeError):
    pass


def ensure_web_terminal_assets() -> None:
    missing = [name for name in ASSET_FILES if not (ASSETS / name).is_file()]
    if not missing:
        return

    try:
        with zipfile.ZipFile(ASSET_BUNDLE) as bundle:
            available = set(bundle.namelist())
            unavailable = [name for name in missing if name not in available]
            if unavailable:
                raise WebTerminalError(
                    "The bundled web terminal assets are incomplete: "
                    + ", ".join(unavailable)
                )
            contents = {name: bundle.read(name) for name in missing}
    except (OSError, zipfile.BadZipFile, KeyError) as exc:
        raise WebTerminalError(
            f"Web terminal assets are missing and could not be restored from "
            f"{ASSET_BUNDLE.name}."
        ) from exc

    ASSETS.mkdir(parents=True, exist_ok=True)
    for name, content in contents.items():
        destination = ASSETS / name
        if destination.exists():
            continue
        temporary = destination.with_name(destination.name + ".tmp")
        try:
            temporary.write_bytes(content)
            os.replace(temporary, destination)
        except OSError as exc:
            raise WebTerminalError(
                f"Could not create web terminal asset {destination.name}."
            ) from exc
        finally:
            try:
                temporary.unlink(missing_ok=True)
            except OSError:
                logger.warning("Could not remove temporary asset %s.", temporary)


class WebTerminalService:
    def __init__(
        self,
        resolve_target: Callable[[str, str], Awaitable[Dict[str, str]]],
        get_status: Callable[[str, str], Awaitable[str]],
    ) -> None:
        ensure_web_terminal_assets()
        self.resolve_target = resolve_target
        self.get_status = get_status
        self.tickets: Dict[str, Ticket] = {}
        self.sessions: Dict[str, TerminalSession] = {}
        self.admin_sessions: Dict[str, float] = {}
        self.login_failures: Dict[str, Tuple[int, float]] = {}
        self.runner: Optional[web.AppRunner] = None
        self.site: Optional[web.TCPSite] = None
        self.tunnel: Optional[asyncio.subprocess.Process] = None
        self.tunnel_reader: Optional[asyncio.Task] = None
        self.tunnel_output = []
        self.tunnel_url: Optional[str] = None
        self.tunnel_mode: Optional[str] = None
        self.tunnel_settings: Optional[Tuple[Any, ...]] = None
        self.tunnel_token_file: Optional[str] = None
        self.access_keys: Dict[str, Any] = {}
        self.access_keys_expiry = 0.0
        self._lock = asyncio.Lock()
        self._reader_event = asyncio.Event()
        self.config = self._load_config()
        self.app = web.Application(
            client_max_size=5 * 1024 * 1024,
            middlewares=[self._security_middleware],
        )
        self.app.add_routes(
            [
                web.get("/", self._terminal_page),
                web.get("/admin", self._admin_page),
                web.get("/background.gif", self._uploaded_background),
                web.get("/assets/{name}", self._asset),
                web.post("/api/login", self._terminal_login),
                web.post("/api/logout", self._terminal_logout),
                web.get("/api/status", self._terminal_status),
                web.get("/api/config", self._public_terminal_config),
                web.get("/ws", self._terminal_websocket),
                web.post("/api/admin/login", self._admin_login),
                web.post("/api/admin/logout", self._admin_logout),
                web.get("/api/admin/config", self._admin_get_config),
                web.post("/api/admin/config", self._admin_save_config),
                web.post("/api/admin/background", self._admin_upload_background),
                web.post("/api/admin/tunnel/start", self._admin_start_tunnel),
                web.post("/api/admin/tunnel/stop", self._admin_stop_tunnel),
                web.get("/api/admin/status", self._admin_status),
            ]
        )
        self.app.on_cleanup.append(self._cleanup)

    @staticmethod
    def _default_config() -> Dict[str, Any]:
        return {
            "port": 8765,
            "background_gif": "",
            "ip_allowlist": [],
            "require_cloudflare_access": False,
            "tunnel_mode": "quick",
            "tunnel_name": "",
            "hostname": "",
        }

    def _load_config(self) -> Dict[str, Any]:
        config = self._default_config()
        try:
            saved = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
            if isinstance(saved, dict):
                config.update(saved)
        except FileNotFoundError:
            pass
        except (OSError, json.JSONDecodeError) as exc:
            logger.error("Could not read web terminal settings: %s", exc)
        return config

    def _save_config(self) -> None:
        CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
        temp_path = CONFIG_PATH.with_suffix(".tmp")
        temp_path.write_text(
            json.dumps(self.config, indent=2, sort_keys=True),
            encoding="utf-8",
        )
        try:
            os.chmod(temp_path, 0o600)
        except OSError:
            pass
        os.replace(temp_path, CONFIG_PATH)

    @staticmethod
    def _admin_credentials() -> Tuple[str, str]:
        username = os.environ.get("WEB_TERMINAL_ADMIN_USERNAME", "").strip()
        password = os.environ.get("WEB_TERMINAL_ADMIN_PASSWORD", "")
        if not username or len(password) < 16:
            raise WebTerminalError(
                "Set WEB_TERMINAL_ADMIN_USERNAME and a unique "
                "WEB_TERMINAL_ADMIN_PASSWORD of at least 16 characters."
            )
        return username, password

    @staticmethod
    def _forwarded_https(request: web.Request) -> bool:
        return request.headers.get("X-Forwarded-Proto", "").lower() == "https"

    @staticmethod
    def _request_ip(request: web.Request) -> Optional[ipaddress._BaseAddress]:
        raw_ip = request.headers.get("CF-Connecting-IP", "").strip()
        if not raw_ip:
            raw_ip = request.remote or ""
        try:
            return ipaddress.ip_address(raw_ip)
        except ValueError:
            return None

    @web.middleware
    async def _security_middleware(self, request: web.Request, handler):
        response = None
        if self.config.get("require_cloudflare_access"):
            try:
                await self._verify_cloudflare_access(request)
            except WebTerminalError as exc:
                response = web.Response(status=403, text=str(exc))

        if response is None:
            raw_ranges = self.config.get("ip_allowlist", [])
            if raw_ranges:
                client_ip = self._request_ip(request)
                try:
                    allowed = client_ip is not None and any(
                        client_ip in ipaddress.ip_network(entry, strict=False)
                        for entry in raw_ranges
                    )
                except (TypeError, ValueError):
                    allowed = False
                if not allowed:
                    response = web.Response(status=403, text="This address is not allowed.")

        if response is None:
            response = await handler(request)

        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("Referrer-Policy", "no-referrer")
        response.headers.setdefault("X-Frame-Options", "DENY")
        response.headers.setdefault(
            "Content-Security-Policy",
            "default-src 'self'; script-src 'self'; style-src 'self'; "
            "img-src 'self' https: data:; connect-src 'self' wss:; "
            "frame-ancestors 'none'; base-uri 'self'; form-action 'self'",
        )
        response.headers.setdefault("Cache-Control", "no-store")
        return response

    async def _verify_cloudflare_access(self, request: web.Request) -> None:
        team = os.environ.get("WEB_TERMINAL_CF_ACCESS_TEAM", "").strip().rstrip("/")
        audience = os.environ.get("WEB_TERMINAL_CF_ACCESS_AUD", "").strip()
        team_url = urlsplit(team)
        if (
            team_url.scheme != "https"
            or not team_url.hostname
            or team_url.path
            or team_url.username
            or team_url.password
            or not audience
        ):
            raise WebTerminalError(
                "Cloudflare Access requires a valid HTTPS team URL and application audience on the host."
            )
        token = request.headers.get("Cf-Access-Jwt-Assertion", "")
        if not token:
            raise WebTerminalError("Cloudflare Access authentication is required.")

        try:
            if time.monotonic() >= self.access_keys_expiry:
                cert_url = f"{team}/cdn-cgi/access/certs"
                timeout = aiohttp.ClientTimeout(total=8)
                async with aiohttp.ClientSession(timeout=timeout) as session:
                    async with session.get(cert_url) as response:
                        response.raise_for_status()
                        data = await response.json()
                keys = data.get("keys", [])
                if not isinstance(keys, list):
                    raise ValueError("Invalid Access signing-key response.")
                self.access_keys = {
                    str(item.get("kid")): jwt.PyJWK.from_dict(item).key
                    for item in keys
                    if isinstance(item, dict) and item.get("kid")
                }
                self.access_keys_expiry = time.monotonic() + 300

            header = jwt.get_unverified_header(token)
            key = self.access_keys.get(str(header.get("kid")))
            if key is None:
                self.access_keys_expiry = 0
                raise ValueError("Unknown Access signing key.")
            jwt.decode(
                token,
                key,
                algorithms=["RS256"],
                audience=audience,
                issuer=team,
                options={"require": ["exp", "iss", "aud"]},
            )
        except (aiohttp.ClientError, jwt.PyJWTError, ValueError, TypeError) as exc:
            logger.warning("Cloudflare Access request validation failed: %s", exc)
            raise WebTerminalError("Cloudflare Access validation failed.") from exc

    @staticmethod
    def _same_origin(request: web.Request) -> bool:
        origin = request.headers.get("Origin")
        if not origin:
            return False
        try:
            parsed = urlsplit(origin)
            expected_scheme = (
                "https" if WebTerminalService._forwarded_https(request) else request.scheme
            )
            return (
                parsed.scheme == expected_scheme
                and parsed.netloc.casefold() == request.host.casefold()
            )
        except ValueError:
            return False

    @staticmethod
    def _admin_session_cookie(request: web.Request) -> Optional[str]:
        return request.cookies.get(ADMIN_COOKIE)

    def _require_admin(self, request: web.Request) -> str:
        session_id = self._admin_session_cookie(request)
        if not session_id or self.admin_sessions.get(session_id, 0) <= time.monotonic():
            raise web.HTTPUnauthorized(text="Admin login required.")
        return session_id

    async def _terminal_page(self, _request: web.Request) -> web.Response:
        _ = _request
        return await self._read_asset_response(ASSETS / "terminal.html", "text/html")

    async def _admin_page(self, _request: web.Request) -> web.Response:
        _ = _request
        return await self._read_asset_response(ASSETS / "admin.html", "text/html")

    async def _asset(self, request: web.Request) -> web.Response:
        name = request.match_info["name"]
        allowed_assets = {
            "terminal.js": (ASSETS / "terminal.js", "text/javascript"),
            "admin.js": (ASSETS / "admin.js", "text/javascript"),
            "terminal.css": (ASSETS / "terminal.css", "text/css"),
            "xterm.js": (ASSETS / "xterm.js", "text/javascript"),
            "xterm.css": (ASSETS / "xterm.css", "text/css"),
            "addon-fit.js": (ASSETS / "addon-fit.js", "text/javascript"),
        }
        asset = allowed_assets.get(name)
        if not asset:
            raise web.HTTPNotFound()
        path, content_type = asset
        return await self._read_asset_response(path, content_type)

    async def _uploaded_background(self, _request: web.Request) -> web.FileResponse:
        if not BACKGROUND_PATH.is_file():
            raise web.HTTPNotFound()
        return web.FileResponse(
            BACKGROUND_PATH,
            headers={"X-Content-Type-Options": "nosniff"},
        )

    @staticmethod
    async def _read_asset_response(path: Path, content_type: str) -> web.Response:
        try:
            content = await asyncio.to_thread(path.read_text, encoding="utf-8")
        except OSError as exc:
            logger.error("Web terminal asset %s is unavailable: %s", path.name, exc)
            raise web.HTTPServiceUnavailable(
                text="Web terminal assets are not installed."
            ) from exc
        return web.Response(text=content, content_type=content_type)

    def _rate_limited(self, client_ip: str) -> bool:
        _, blocked_until = self.login_failures.get(client_ip, (0, 0.0))
        return blocked_until > time.monotonic()

    def _record_login_failure(self, client_ip: str) -> None:
        failures, blocked_until = self.login_failures.get(client_ip, (0, 0.0))
        failures += 1
        if failures >= 5:
            blocked_until = time.monotonic() + 300
            failures = 0
        self.login_failures[client_ip] = (failures, blocked_until)

    async def _terminal_login(self, request: web.Request) -> web.Response:
        if not self._same_origin(request):
            raise web.HTTPForbidden(text="Invalid request origin.")
        client_ip_obj = self._request_ip(request)
        client_ip = str(client_ip_obj) if client_ip_obj else "unknown"
        if self._rate_limited(client_ip):
            raise web.HTTPTooManyRequests(text="Too many login attempts. Try again later.")
        ticket_token = request.headers.get("X-WebTerminal-Ticket", "")
        ticket = self.tickets.get(ticket_token)
        if not ticket or ticket.expires_at <= time.monotonic():
            self.tickets.pop(ticket_token, None)
            raise web.HTTPUnauthorized(text="This terminal link has expired. Open it again from .manage.")

        try:
            payload = await request.json()
        except (json.JSONDecodeError, aiohttp.ContentTypeError) as exc:
            raise web.HTTPBadRequest(text="Invalid login request.") from exc
        username = payload.get("username") if isinstance(payload, dict) else None
        password = payload.get("password") if isinstance(payload, dict) else None
        if (
            not isinstance(username, str)
            or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.-]{0,31}", username)
            or not isinstance(password, str)
            or not password
            or len(password) > 1024
            or any(char in password for char in "\r\n\0")
        ):
            raise web.HTTPBadRequest(text="Enter a valid VPS username and password.")
        if len(self.sessions) >= MAX_ACTIVE_SESSIONS:
            raise web.HTTPServiceUnavailable(text="Terminal capacity is full. Try again later.")

        try:
            target = await self.resolve_target(ticket.container, ticket.owner_id)
        except WebTerminalError as exc:
            raise web.HTTPServiceUnavailable(text=str(exc)) from exc
        ip_address = str(ipaddress.ip_address(target["ip"]))
        host_key = target.get("host_key", "").strip()
        if not re.fullmatch(r"ssh-ed25519 [A-Za-z0-9+/=]+(?: .*)?", host_key):
            raise web.HTTPServiceUnavailable(
                text="This VPS has no verifiable SSH host key. Start it and retry."
            )

        known_hosts_path = None
        connection = None
        try:
            with tempfile.NamedTemporaryFile(
                mode="w", encoding="utf-8", prefix="webterm-known-hosts-", delete=False
            ) as known_hosts:
                known_hosts.write(f"{ip_address} {host_key}\n")
                known_hosts_path = known_hosts.name
            os.chmod(known_hosts_path, 0o600)
            connection = await asyncio.wait_for(
                asyncssh.connect(
                    ip_address,
                    port=22,
                    username=username,
                    password=password,
                    known_hosts=known_hosts_path,
                    client_keys=[],
                    agent_path=None,
                    connect_timeout=8,
                    login_timeout=8,
                    keepalive_interval=20,
                    keepalive_count_max=3,
                ),
                timeout=12,
            )
        except (asyncssh.PermissionDenied, asyncssh.ConnectionLost) as exc:
            ticket.failures += 1
            self._record_login_failure(client_ip)
            if ticket.failures >= 5:
                self.tickets.pop(ticket_token, None)
            raise web.HTTPUnauthorized(
                text="VPS login failed. Check the username and password. If needed, use .manage → Change Password."
            ) from exc
        except (OSError, asyncio.TimeoutError, asyncssh.Error) as exc:
            logger.warning("Web terminal SSH connection failed for %s: %s", ticket.container, exc)
            raise web.HTTPBadGateway(
                text="Could not reach SSH on this VPS. Confirm it is running and SSH is enabled."
            ) from exc
        finally:
            if known_hosts_path:
                try:
                    os.unlink(known_hosts_path)
                except OSError:
                    logger.warning("Could not remove temporary SSH host-key file.")

        self.login_failures.pop(client_ip, None)
        self.tickets.pop(ticket_token, None)
        session_id = secrets.token_urlsafe(32)
        self.sessions[session_id] = TerminalSession(
            container=ticket.container,
            owner_id=ticket.owner_id,
            connection=connection,
            expires_at=time.monotonic() + SESSION_TTL,
        )
        response = web.json_response({"ok": True})
        response.set_cookie(
            SESSION_COOKIE,
            session_id,
            httponly=True,
            secure=True,
            samesite="Strict",
            max_age=SESSION_TTL,
            path="/",
        )
        return response

    async def _session_for_request(self, request: web.Request) -> TerminalSession:
        session_id = request.cookies.get(SESSION_COOKIE)
        session = self.sessions.get(session_id or "")
        if not session or session.expires_at <= time.monotonic():
            if session_id:
                await self._drop_session(session_id)
            raise web.HTTPUnauthorized(text="Terminal session ended. Log in again.")
        session.last_seen = time.monotonic()
        session.expires_at = time.monotonic() + SESSION_TTL
        return session

    async def _terminal_status(self, request: web.Request) -> web.Response:
        session = await self._session_for_request(request)
        try:
            state = (await self.get_status(session.container, session.owner_id)).lower()
        except Exception as exc:
            logger.warning("Could not read terminal VPS status: %s", exc)
            state = "unknown"
        active = session.process is not None and session.process.exit_status is None
        if state in {"restarting", "starting", "stopping"}:
            label = "restarting"
        elif state != "running":
            label = "offline"
        elif session.disconnected_at and time.monotonic() - session.disconnected_at < 30:
            label = "restarting"
        else:
            label = "online" if active else "offline"
        return web.json_response({"status": label})

    async def _terminal_logout(self, request: web.Request) -> web.Response:
        if not self._same_origin(request):
            raise web.HTTPForbidden(text="Invalid request origin.")
        session_id = request.cookies.get(SESSION_COOKIE, "")
        await self._drop_session(session_id)
        response = web.json_response({"ok": True})
        response.del_cookie(SESSION_COOKIE, path="/")
        return response

    async def _public_terminal_config(self, _request: web.Request) -> web.Response:
        _ = _request
        return web.json_response(
            {"background_gif": self.config.get("background_gif", "")}
        )

    async def _terminal_websocket(self, request: web.Request) -> web.WebSocketResponse:
        if not self._same_origin(request):
            raise web.HTTPForbidden(text="Invalid request origin.")
        session = await self._session_for_request(request)
        if session.process is not None and session.process.exit_status is None:
            raise web.HTTPConflict(text="This terminal session is already connected.")

        try:
            process = await session.connection.create_process(
                term_type="xterm-256color",
                term_size=(120, 35),
                encoding=None,
            )
        except (OSError, asyncssh.Error) as exc:
            logger.warning("Could not open VPS terminal channel: %s", exc)
            await self._drop_session(request.cookies.get(SESSION_COOKIE, ""))
            raise web.HTTPBadGateway(text="The VPS terminal could not be opened.") from exc

        session.process = process
        ws = web.WebSocketResponse(heartbeat=25, max_msg_size=4096)
        await ws.prepare(request)

        async def send_output() -> None:
            try:
                while True:
                    data = await process.stdout.read(4096)
                    if not data:
                        break
                    await ws.send_json(
                        {"type": "output", "data": data.decode("utf-8", errors="replace")}
                    )
                if not ws.closed:
                    await ws.close()
            except (asyncio.CancelledError, ConnectionError, RuntimeError):
                raise

        output_task = asyncio.create_task(send_output())
        try:
            async for message in ws:
                if message.type != aiohttp.WSMsgType.TEXT:
                    if message.type == aiohttp.WSMsgType.ERROR:
                        break
                    continue
                try:
                    event = json.loads(message.data)
                except json.JSONDecodeError:
                    continue
                if not isinstance(event, dict):
                    continue
                if event.get("type") == "input" and isinstance(event.get("data"), str):
                    data = event["data"]
                    if len(data) <= 2048:
                        process.stdin.write(data.encode("utf-8"))
                        await process.stdin.drain()
                elif event.get("type") == "resize":
                    try:
                        cols = max(20, min(300, int(event.get("cols", 120))))
                        rows = max(5, min(120, int(event.get("rows", 35))))
                        process.change_terminal_size(cols, rows)
                    except (TypeError, ValueError, asyncssh.Error):
                        continue
        finally:
            output_task.cancel()
            await asyncio.gather(output_task, return_exceptions=True)
            if session.process is process:
                session.process = None
                session.disconnected_at = (
                    time.monotonic()
                    if session.connection.is_closed()
                    else None
                )
            process.close()
            try:
                await process.wait_closed()
            except (asyncssh.Error, OSError):
                pass
        return ws

    async def _admin_login(self, request: web.Request) -> web.Response:
        if not self._same_origin(request):
            raise web.HTTPForbidden(text="Invalid request origin.")
        client_ip_obj = self._request_ip(request)
        client_ip = str(client_ip_obj) if client_ip_obj else "unknown"
        if self._rate_limited("admin:" + client_ip):
            raise web.HTTPTooManyRequests(text="Too many login attempts. Try again later.")
        try:
            payload = await request.json()
            username = payload.get("username", "")
            password = payload.get("password", "")
            expected_username, expected_password = self._admin_credentials()
        except (json.JSONDecodeError, aiohttp.ContentTypeError, WebTerminalError) as exc:
            raise web.HTTPServiceUnavailable(text=str(exc)) from exc
        if not (
            isinstance(username, str)
            and isinstance(password, str)
            and secrets.compare_digest(username, expected_username)
            and secrets.compare_digest(password, expected_password)
        ):
            self._record_login_failure("admin:" + client_ip)
            raise web.HTTPUnauthorized(text="Invalid administrator credentials.")
        self.login_failures.pop("admin:" + client_ip, None)
        session_id = secrets.token_urlsafe(32)
        self.admin_sessions[session_id] = time.monotonic() + SESSION_TTL
        response = web.json_response({"ok": True, "config": self._public_config()})
        response.set_cookie(
            ADMIN_COOKIE,
            session_id,
            httponly=True,
            secure=True,
            samesite="Strict",
            max_age=SESSION_TTL,
            path="/",
        )
        return response

    async def _admin_logout(self, request: web.Request) -> web.Response:
        if not self._same_origin(request):
            raise web.HTTPForbidden(text="Invalid request origin.")
        session_id = self._require_admin(request)
        self.admin_sessions.pop(session_id, None)
        response = web.json_response({"ok": True})
        response.del_cookie(ADMIN_COOKIE, path="/")
        return response

    def _public_config(self) -> Dict[str, Any]:
        return {
            **self.config,
            "cloudflare_access_available": bool(
                os.environ.get("WEB_TERMINAL_CF_ACCESS_TEAM")
                and os.environ.get("WEB_TERMINAL_CF_ACCESS_AUD")
            ),
            "cloudflare_token_env": (
                "WEB_TERMINAL_CLOUDFLARE_TUNNEL_TOKEN_"
                + re.sub(r"[^A-Za-z0-9]", "_", str(self.config.get("tunnel_name", ""))).upper()
                if self.config.get("tunnel_name")
                else ""
            ),
        }

    async def _admin_get_config(self, request: web.Request) -> web.Response:
        self._require_admin(request)
        return web.json_response(self._public_config())

    async def _admin_upload_background(self, request: web.Request) -> web.Response:
        if not self._same_origin(request):
            raise web.HTTPForbidden(text="Invalid request origin.")
        self._require_admin(request)
        try:
            reader = await request.multipart()
            field = await reader.next()
        except (ValueError, aiohttp.MultipartParseError) as exc:
            raise web.HTTPBadRequest(text="Choose a GIF image to upload.") from exc
        if field is None or field.name != "background" or not field.filename:
            raise web.HTTPBadRequest(text="Choose a GIF image to upload.")

        payload = bytearray()
        while chunk := await field.read_chunk(size=64 * 1024):
            payload.extend(chunk)
            if len(payload) > 4 * 1024 * 1024:
                raise web.HTTPRequestEntityTooLarge(
                    max_size=4 * 1024 * 1024,
                    actual_size=len(payload),
                )
        if not (payload.startswith(b"GIF87a") or payload.startswith(b"GIF89a")):
            raise web.HTTPBadRequest(text="The uploaded file is not a GIF image.")

        BACKGROUND_PATH.parent.mkdir(parents=True, exist_ok=True)
        temp_path = BACKGROUND_PATH.with_suffix(".tmp")
        temp_path.write_bytes(payload)
        try:
            os.chmod(temp_path, 0o600)
        except OSError:
            pass
        os.replace(temp_path, BACKGROUND_PATH)
        self.config["background_gif"] = "/background.gif"
        self._save_config()
        return web.json_response({"ok": True, "config": self._public_config()})

    async def _admin_save_config(self, request: web.Request) -> web.Response:
        if not self._same_origin(request):
            raise web.HTTPForbidden(text="Invalid request origin.")
        self._require_admin(request)
        try:
            payload = await request.json()
            config = self._validate_config(payload)
        except (json.JSONDecodeError, ValueError, TypeError, WebTerminalError) as exc:
            raise web.HTTPBadRequest(text=str(exc)) from exc

        previous_port = self.config["port"]
        self.config.update(config)
        self._save_config()
        if previous_port != self.config["port"]:
            asyncio.create_task(self._restart_listener())
        return web.json_response(
            {
                "ok": True,
                "config": self._public_config(),
                "restarting": previous_port != self.config["port"],
            }
        )

    def _validate_config(self, payload: Any) -> Dict[str, Any]:
        if not isinstance(payload, dict):
            raise ValueError("Invalid settings.")
        port = int(payload.get("port", self.config["port"]))
        if not 1024 <= port <= 65535:
            raise ValueError("Local web terminal port must be between 1024 and 65535.")

        background = str(payload.get("background_gif", "")).strip()
        if background == "/background.gif":
            if not BACKGROUND_PATH.is_file():
                raise ValueError("Upload a GIF before selecting the local background.")
        elif background:
            parsed = urlsplit(background)
            if (
                parsed.scheme != "https"
                or not parsed.hostname
                or parsed.username
                or parsed.password
                or len(background) > 1000
            ):
                raise ValueError("Background image must be a public HTTPS URL.")

        raw_allowlist = payload.get("ip_allowlist", [])
        if not isinstance(raw_allowlist, list) or len(raw_allowlist) > 100:
            raise ValueError("IP allowlist must be a list of at most 100 CIDR entries.")
        allowlist = []
        for item in raw_allowlist:
            if not isinstance(item, str):
                raise ValueError("IP allowlist entries must be CIDR strings.")
            allowlist.append(str(ipaddress.ip_network(item.strip(), strict=False)))

        raw_access_enabled = payload.get("require_cloudflare_access", False)
        if not isinstance(raw_access_enabled, bool):
            raise ValueError("Cloudflare Access setting must be enabled or disabled.")
        access_enabled = raw_access_enabled
        if access_enabled and not (
            os.environ.get("WEB_TERMINAL_CF_ACCESS_TEAM")
            and os.environ.get("WEB_TERMINAL_CF_ACCESS_AUD")
        ):
            raise ValueError(
                "Set WEB_TERMINAL_CF_ACCESS_TEAM and WEB_TERMINAL_CF_ACCESS_AUD before enabling Cloudflare Access."
            )

        tunnel_mode = str(payload.get("tunnel_mode", "quick"))
        if tunnel_mode not in {"quick", "named"}:
            raise ValueError("Tunnel mode must be Quick or Named.")
        if access_enabled and tunnel_mode != "named":
            raise ValueError(
                "Cloudflare Access requires a named Tunnel and a Cloudflare-protected hostname."
            )
        tunnel_name = str(payload.get("tunnel_name", "")).strip()
        hostname = str(payload.get("hostname", "")).strip().lower()
        if tunnel_mode == "named":
            if not re.fullmatch(r"[A-Za-z0-9_-]{1,48}", tunnel_name):
                raise ValueError("Named Tunnel name may contain letters, numbers, underscores, and hyphens.")
            if not re.fullmatch(
                r"(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}",
                hostname,
            ):
                raise ValueError("Enter a valid custom hostname for the named Tunnel.")

        return {
            "port": port,
            "background_gif": background,
            "ip_allowlist": allowlist,
            "require_cloudflare_access": access_enabled,
            "tunnel_mode": tunnel_mode,
            "tunnel_name": tunnel_name,
            "hostname": hostname,
        }

    async def _admin_start_tunnel(self, request: web.Request) -> web.Response:
        if not self._same_origin(request):
            raise web.HTTPForbidden(text="Invalid request origin.")
        self._require_admin(request)
        try:
            await self._ensure_tunnel()
        except WebTerminalError as exc:
            raise web.HTTPServiceUnavailable(text=str(exc)) from exc
        return web.json_response(self._tunnel_status())

    async def _admin_stop_tunnel(self, request: web.Request) -> web.Response:
        if not self._same_origin(request):
            raise web.HTTPForbidden(text="Invalid request origin.")
        self._require_admin(request)
        await self._stop_tunnel()
        return web.json_response(self._tunnel_status())

    async def _admin_status(self, request: web.Request) -> web.Response:
        self._require_admin(request)
        return web.json_response(self._tunnel_status())

    def _tunnel_status(self) -> Dict[str, Any]:
        process_running = bool(self.tunnel and self.tunnel.returncode is None)
        settings_match = self.tunnel_settings == self._tunnel_settings_key()
        return {
            "running": process_running and settings_match,
            "needs_restart": process_running and not settings_match,
            "url": self.tunnel_url,
            "mode": self.tunnel_mode,
            "output": self.tunnel_output[-12:],
        }

    def _tunnel_settings_key(self) -> Tuple[Any, ...]:
        return (
            self.config.get("tunnel_mode"),
            self.config.get("tunnel_name"),
            self.config.get("hostname"),
            self.config.get("port"),
        )

    async def _ensure_server(self) -> None:
        if self.runner:
            return
        try:
            self._admin_credentials()
        except WebTerminalError as exc:
            raise WebTerminalError(str(exc)) from exc
        self.runner = web.AppRunner(self.app, access_log=None)
        await self.runner.setup()
        self.site = web.TCPSite(
            self.runner,
            host="127.0.0.1",
            port=int(self.config["port"]),
            reuse_address=True,
        )
        try:
            await self.site.start()
        except OSError as exc:
            await self.runner.cleanup()
            self.runner = None
            self.site = None
            raise WebTerminalError(
                f"Could not bind the web terminal to localhost:{self.config['port']}."
            ) from exc

    async def _restart_listener(self) -> None:
        await asyncio.sleep(0.5)
        try:
            await self._stop_tunnel()
            if self.site:
                await self.site.stop()
                self.site = None
            if self.runner:
                await self.runner.cleanup()
                self.runner = None
            await self._ensure_server()
            if self.tickets:
                await self._ensure_tunnel()
        except Exception:
            logger.exception("Could not restart the web terminal listener.")

    async def issue_ticket(self, container: str, owner_id: str) -> str:
        await self._ensure_server()
        await self._ensure_tunnel()
        self._expire_old_records()
        token = secrets.token_urlsafe(32)
        self.tickets[token] = Ticket(
            container=container,
            owner_id=str(owner_id),
            expires_at=time.monotonic() + TICKET_TTL,
        )
        return f"{self.tunnel_url}/#{token}"

    async def _ensure_tunnel(self) -> None:
        async with self._lock:
            if (
                self.tunnel
                and self.tunnel.returncode is None
                and self.tunnel_url
                and self.tunnel_settings == self._tunnel_settings_key()
            ):
                return
            if self.tunnel:
                await self._stop_tunnel()
            await self._ensure_server()
            executable = shutil.which("cloudflared")
            if not executable:
                raise WebTerminalError(
                    "cloudflared is not installed on the Linux bot host."
                )

            mode = self.config.get("tunnel_mode", "quick")
            self.tunnel_output = []
            self.tunnel_url = None
            self.tunnel_mode = mode
            if mode == "quick":
                args = [
                    executable,
                    "tunnel",
                    "--url",
                    f"http://127.0.0.1:{self.config['port']}",
                    "--no-autoupdate",
                ]
                try:
                    self.tunnel = await asyncio.create_subprocess_exec(
                        *args,
                        stdout=asyncio.subprocess.PIPE,
                        stderr=asyncio.subprocess.STDOUT,
                    )
                except OSError as exc:
                    raise WebTerminalError(
                        f"Could not launch cloudflared on the bot host: {exc}"
                    ) from exc
                self._reader_event = asyncio.Event()
                self.tunnel_reader = asyncio.create_task(self._read_tunnel_output(quick=True))
                try:
                    await asyncio.wait_for(self._reader_event.wait(), timeout=25)
                except asyncio.TimeoutError as exc:
                    details = "\n".join(self.tunnel_output[-6:])
                    await self._stop_tunnel()
                    raise WebTerminalError(
                        "Quick Tunnel did not return a URL within 25 seconds."
                        + (f" {details}" if details else "")
                    ) from exc
                if not self.tunnel_url:
                    details = "\n".join(self.tunnel_output[-6:])
                    await self._stop_tunnel()
                    raise WebTerminalError(
                        "Quick Tunnel exited before becoming ready."
                        + (f" {details}" if details else "")
                    )
                self.tunnel_settings = self._tunnel_settings_key()
                return

            tunnel_name = re.sub(
                r"[^A-Za-z0-9]", "_", str(self.config.get("tunnel_name", ""))
            ).upper()
            token_env = f"WEB_TERMINAL_CLOUDFLARE_TUNNEL_TOKEN_{tunnel_name}"
            tunnel_token = os.environ.get(token_env, "").strip()
            if not tunnel_token:
                raise WebTerminalError(
                    f"Set the named Tunnel token in host environment variable {token_env}."
                )
            if not self.config.get("hostname"):
                raise WebTerminalError("Set the custom hostname in the admin panel.")
            token_dir = Path(tempfile.mkdtemp(prefix="webterm-cloudflared-"))
            self.tunnel_token_file = str(token_dir / "token")
            descriptor = os.open(
                self.tunnel_token_file,
                os.O_WRONLY | os.O_CREAT | os.O_EXCL,
                0o600,
            )
            with os.fdopen(descriptor, "w", encoding="utf-8") as token_file:
                token_file.write(tunnel_token)
            tunnel_token = ""
            try:
                try:
                    self.tunnel = await asyncio.create_subprocess_exec(
                        executable,
                        "tunnel",
                        "run",
                        "--token-file",
                        self.tunnel_token_file,
                        stdout=asyncio.subprocess.PIPE,
                        stderr=asyncio.subprocess.STDOUT,
                    )
                except OSError as exc:
                    raise WebTerminalError(
                        f"Could not launch the named cloudflared Tunnel: {exc}"
                    ) from exc
                self.tunnel_url = f"https://{self.config['hostname']}"
                self._reader_event = asyncio.Event()
                self.tunnel_reader = asyncio.create_task(self._read_tunnel_output(quick=False))
                try:
                    await asyncio.wait_for(self._reader_event.wait(), timeout=20)
                except asyncio.TimeoutError:
                    details = "\n".join(self.tunnel_output[-6:])
                    await self._stop_tunnel()
                    raise WebTerminalError(
                        "Named Tunnel did not confirm a Cloudflare connection within 20 seconds."
                        + (f" {details}" if details else "")
                    )
                if self.tunnel.returncode is not None:
                    details = "\n".join(self.tunnel_output[-6:])
                    await self._stop_tunnel()
                    raise WebTerminalError(
                        "Named Tunnel process exited during startup."
                        + (f" {details}" if details else "")
                    )
                self.tunnel_settings = self._tunnel_settings_key()
            except Exception:
                await self._remove_token_file()
                raise

    async def _read_tunnel_output(self, quick: bool) -> None:
        process = self.tunnel
        if not process or not process.stdout:
            return
        try:
            while line := await process.stdout.readline():
                text = line.decode("utf-8", errors="replace").strip()
                if text:
                    self.tunnel_output.append(text[:500])
                    self.tunnel_output = self.tunnel_output[-40:]
                if quick:
                    match = re.search(r"https://[a-z0-9-]+\.trycloudflare\.com", text)
                    if match:
                        self.tunnel_url = match.group(0)
                        self._reader_event.set()
                elif re.search(r"registered tunnel connection|connection registered", text, re.I):
                    self._reader_event.set()
        except asyncio.CancelledError:
            raise

    async def _stop_tunnel(self) -> None:
        process = self.tunnel
        self.tunnel = None
        self.tunnel_url = None
        self.tunnel_mode = None
        self.tunnel_settings = None
        if process and process.returncode is None:
            process.terminate()
            try:
                await asyncio.wait_for(process.wait(), timeout=8)
            except asyncio.TimeoutError:
                process.kill()
                await process.wait()
        if self.tunnel_reader:
            self.tunnel_reader.cancel()
            await asyncio.gather(self.tunnel_reader, return_exceptions=True)
            self.tunnel_reader = None
        await self._remove_token_file()

    async def _remove_token_file(self) -> None:
        if not self.tunnel_token_file:
            return
        token_path = Path(self.tunnel_token_file)
        try:
            token_path.unlink(missing_ok=True)
            token_path.parent.rmdir()
        except OSError:
            logger.warning("Could not remove the temporary named Tunnel token file.")
        self.tunnel_token_file = None

    async def _drop_session(self, session_id: str) -> None:
        session = self.sessions.pop(session_id, None)
        if not session:
            return
        if session.process:
            session.process.close()
            try:
                await session.process.wait_closed()
            except (asyncssh.Error, OSError):
                pass
        session.connection.close()
        try:
            await session.connection.wait_closed()
        except (asyncssh.Error, OSError):
            pass

    def _expire_old_records(self) -> None:
        now = time.monotonic()
        for token, ticket in list(self.tickets.items()):
            if ticket.expires_at <= now:
                self.tickets.pop(token, None)
        for session_id, session in list(self.sessions.items()):
            if session.expires_at <= now:
                asyncio.create_task(self._drop_session(session_id))
        for session_id, expiry in list(self.admin_sessions.items()):
            if expiry <= now:
                self.admin_sessions.pop(session_id, None)

    async def _cleanup(self, _app: web.Application) -> None:
        _ = _app
        await self._stop_tunnel()
        for session_id in list(self.sessions):
            await self._drop_session(session_id)

    async def stop(self) -> None:
        if self.runner:
            runner = self.runner
            self.runner = None
            self.site = None
            await runner.cleanup()
        else:
            await self._cleanup(self.app)
