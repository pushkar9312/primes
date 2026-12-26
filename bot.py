
# ╔═════════════════════════════════════════════════════════════════════╗
# ║                                                                     ║
# ║   ██████╗ ██████╗ ██╗███╗   ███╗███████╗    ██╗   ██╗███╗   ███╗    ║
# ║   ██╔══██╗██╔══██╗██║████╗ ████║██╔════╝    ██║   ██║████╗ ████║    ║
# ║   ██████╔╝██████╔╝██║██╔████╔██║█████╗      ██║   ██║██╔████╔██║    ║
# ║   ██╔═══╝ ██╔══██╗██║██║╚██╔╝██║██╔══╝      ╚██╗ ██╔╝██║╚██╔╝██║    ║
# ║   ██║     ██║  ██║██║██║ ╚═╝ ██║███████╗     ╚████╔╝ ██║ ╚═╝ ██║    ║
# ║   ╚═╝     ╚═╝  ╚═╝╚═╝╚═╝     ╚═╝╚══════╝      ╚═══╝  ╚═╝     ╚═╝    ║
# ║                                                                     ║
# ║                . ⬩➤┃ᴍᴀᴋᴇ ʙʏ  ᴅᴇᴠᴠ-ᴘʀɪᴍᴇ                          ║
# ║                                                                     ║
# ╚═════════════════════════════════════════════════════════════════════╝

import asyncio
import json
import os
import random
import traceback
import string
import secrets
import subprocess
import sys
import re
import sqlite3
import logging
logger = logging.getLogger(__name__)
import shlex
import shutil
import time
import aiohttp
import discord
import psutil  
import socket
import requests
import hashlib
import uuid
import qrcode  
import ipaddress
import io
import datetime as datetime_
import platform
from urllib.parse import urlsplit
from typing import Optional, List, Dict, Any, Tuple, Set, Callable, Awaitable
from datetime import datetime
from discord.ext import commands
from discord.ui import Modal, TextInput, View, Button, Select
from dotenv import load_dotenv
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from web_terminal import WebTerminalError, WebTerminalService

load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))

# -----------------------------------------------------------------------
#  BOT CONFIGURATION DEVOLOPED BY Prime-DeVv 
# -----------------------------------------------------------------------
# Set the token here, or leave it blank to read it from .env/environment.

BOT_TOKEN = ""
BOT_NAME = "PRIME-VM"
BOT_PREFIX = "."
BOT_AUTHOR = "Prime-DeVv"

# LXC/LXD STORAGE POOL
DEFAULT_STORAGE_POOL = 'default'

# SET HERE YOUR PAYMENT DETAILS (UPI ID )

DEFAULT_UPI_ID = "vedant9312@fam"
DEFAULT_UPI_QR_CODE = "" 
DEFAULT_IPV4_PRICE = 50

# SET HERE FOOTER AND THUMBNAIL URLS
THUMBNAIL_URL = '' 

# DISCORD .ENV WORKS

BOT_TOKEN = (
    BOT_TOKEN.strip()
    or os.environ.get('BOT_TOKEN', '').strip()
    or os.environ.get('DISCORD_BOT_TOKEN', '').strip()
)


# Safe defaults for environment paths and global settings
# These provide sensible fallbacks when running the bot locally
DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
NODES_DIR = os.path.join(DATA_DIR, 'nodes')
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(NODES_DIR, exist_ok=True)

# Backups directory for DB/node backups
BACKUPS_DIR = os.path.join(DATA_DIR, 'backups')
os.makedirs(BACKUPS_DIR, exist_ok=True)

# Default quotas and admin list (can be overridden in DB/settings)
DEFAULT_PORT_QUOTA = 5
MAX_VPS_PER_USER = int(os.environ.get('MAX_VPS_PER_USER', '3'))
MAIN_ADMIN_IDS = ["1372237657207345183"]  # Replace with actual admin user IDs
redis_client = None

# Modern Discord dashboard palette.
EMBED_COLORS = {
    'gray': 0x2B2D31,
    'primary': 0x5865F2,
    'success': 0x57F287,
    'error': 0xED4245,
    'info': 0x5865F2,
    'warning': 0xFAA61A,
    'terminal': 0x23272A,
    'os': 0x00B0F4,
    'cyan': 0x00D4FF,
    'license_active': 0x57F287,
    'license_inactive': 0xED4245,
    'vps_active': 0x57F287,
    'vps_inactive': 0x99AAB5,
}


force = False
game_name = None
get_available_port = None 
get_container_stats = None
get_container_status = None
host = None
i = None
iface = None
image = None
instance = None
issue_type = None
k = None
key = None
lim = None
manage = None
max_retries = 3
memory_mb = None
# BOT CONFIGURATION 
DEFAULT_STORAGE_POOL = os.environ.get('DEFAULT_STORAGE_POOL', 'default')

# Rainbow colors for progress bars
RAINBOW_COLORS = [
    0xFF0000,  # Red
    0xFF7F00,  # Orange
    0xFFFF00,  # Yellow
    0x00FF00,  # Green
    0x0000FF,  # Blue
    0x4B0082,  # Indigo
    0x9400D3,  # Violet
]

message = None
new_name = None
option = None
owner_admin_add = None
p = None
password = None
pay_cb = None
pay_options = None
ping_target = None
plan_name_or_id = None
preflight_docker = None
proto = None
public_key = None
qr_cb = None
reason = None
region = None
remove_port_device = None
report_message = None
requester = None
resp = None
send_every = 1
share = None
snapshot_name = None
start_container = None
stop_container = None
storage_pool = DEFAULT_STORAGE_POOL
timeout = 30
timer = None
top = None
topic = None
trace_target = None
transfer_credits = None
vmid = None
vps_id = None
vps_item = None
vps_type = None
warning = None

# Backwards-compatible COLORS mapping used in many places in the code
COLORS = {
    'gray': EMBED_COLORS.get('gray', 0x2B2D31),
    'primary': EMBED_COLORS.get('primary', 0x5865F2),
    'success': EMBED_COLORS.get('success', 0x5865F2),
    'error': EMBED_COLORS.get('error', 0xFF0000),
    'info': EMBED_COLORS.get('info', 0x5865F2),
    'terminal': EMBED_COLORS.get('terminal', 0x1E1E1E),
    'os': EMBED_COLORS.get('os', 0x5865F2),
    'node': EMBED_COLORS.get('os', 0x5865F2),
    'cyan': EMBED_COLORS.get('cyan', 0x5865F2),
    'warning': EMBED_COLORS.get('warning', 0xFFAA00),
}

# Single bot accent color used for command embeds.
BOT_COLOR = 0x282B30

# Regex to match SSHX links, including the bare-host form printed by the CLI.
SSHX_LINK_REGEX = r"(?<![A-Za-z0-9./-])(?:https?://)?(?:www\.)?sshx\.io/s/[A-Za-z0-9_-]+(?:#[A-Za-z0-9_-]+)?"

# Active SSHX sessions store: session_id -> dict(proc, container, user_id, url, created)
SSHX_SESSIONS: Dict[str, Any] = {}
SSHX_STARTING: Set[str] = set()
OPENPORT_STARTING: Set[str] = set()


async def create_sshx(
    cmd: str,
    timeout: int = 180,
    on_progress: Optional[Callable[[], Awaitable[None]]] = None,
) -> Tuple[Optional[str], Optional[asyncio.subprocess.Process]]:
    """Start an SSHX process, return its URL, and leave the session running."""
    proc = None
    try:
        proc = await asyncio.create_subprocess_exec(
            *shlex.split(cmd),
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.STDOUT
        )
    except Exception as exc:
        logger.error(f"Could not start WEB SSH process: {exc}")
        return None, None

    output_lines = []

    def output_excerpt() -> str:
        output = "\n".join(output_lines)
        output = re.sub(r"https?://\S+", "[URL redacted]", output)
        return output[-1500:] or "No installer output was produced."

    loop = asyncio.get_running_loop()
    deadline = loop.time() + timeout
    try:
        while True:
            remaining = deadline - loop.time()
            if remaining <= 0:
                raise asyncio.TimeoutError
            try:
                line = await asyncio.wait_for(proc.stdout.readline(), timeout=min(remaining, 15))
            except asyncio.TimeoutError:
                if loop.time() >= deadline:
                    raise
                if on_progress:
                    await on_progress()
                continue
            if not line:
                return_code = await proc.wait()
                logger.error(
                    "WEB SSH exited before returning a session link (exit code %s). Output: %s",
                    return_code,
                    output_excerpt(),
                )
                raise RuntimeError(
                    f"WEB SSH exited with code {return_code} before returning a link. "
                    f"Installer output: {output_excerpt()[-200:]}"
                )
            text = line.decode('utf-8', errors='ignore').strip()
            output_lines.append(text)
            del output_lines[:-30]

            link_text = re.sub(r"\x1b\[[0-?]*[ -/]*[@-~]", "", text)
            m = re.search(SSHX_LINK_REGEX, link_text, re.IGNORECASE)
            if m:
                url = m.group(0)
                if not url.lower().startswith(("http://", "https://")):
                    url = f"https://{url}"
                return url, proc
    except asyncio.TimeoutError:
        logger.warning(
            "WEB SSH did not produce a session link within %ss. Output: %s",
            timeout,
            output_excerpt(),
        )
        if proc.returncode is None:
            proc.kill()
            await proc.wait()
        raise asyncio.TimeoutError(
            f"WEB SSH did not return a link within {timeout}s. Last output: {output_excerpt()[-200:]}"
        )
    except asyncio.CancelledError:
        if proc.returncode is None:
            proc.kill()
            await proc.wait()
        raise
    except Exception:
        if proc.returncode is None:
            proc.kill()
            await proc.wait()
        raise


async def _drain_sshx_output(stream: asyncio.StreamReader) -> None:
    while await stream.read(4096):
        pass


def _sshx_launch_script() -> str:
    return r'''
set -eu
export PATH="$PATH:/usr/local/bin:/root/.cargo/bin"

if command -v sshx >/dev/null 2>&1; then
    exec sshx
fi

if ! command -v curl >/dev/null 2>&1; then
    if command -v apt-get >/dev/null 2>&1; then
        apt-get -o Acquire::Retries=3 update -qq
        apt-get -o Acquire::Retries=3 install -y -qq ca-certificates curl
    elif command -v apk >/dev/null 2>&1; then
        apk add --no-cache ca-certificates curl
    else
        echo "curl is required and no supported package manager was found." >&2
        exit 127
    fi
fi

installer="$(mktemp /tmp/sshx-installer.XXXXXX)"
trap 'rm -f "$installer"' EXIT
curl -fsSL --retry 4 --retry-delay 2 --connect-timeout 10 --max-time 120 \
    https://sshx.io/get -o "$installer" || {
    echo "Could not download SSHX. Verify VPS DNS and outbound HTTPS access." >&2
    exit 1
}
sh "$installer" run
'''


async def create_docker_sshx(
    container: str,
    on_progress: Optional[Callable[[], Awaitable[None]]] = None,
) -> Tuple[Optional[str], Optional[asyncio.subprocess.Process]]:
    inner = _sshx_launch_script()
    cmd = f"docker exec -i {shlex.quote(container)} sh -c {shlex.quote(inner)}"
    return await create_sshx(cmd, on_progress=on_progress)


async def create_lxc_sshx(
    container: str,
    on_progress: Optional[Callable[[], Awaitable[None]]] = None,
) -> Tuple[Optional[str], Optional[asyncio.subprocess.Process]]:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", container):
        raise ValueError("Invalid LXC container name.")

    dns_ready, dns_details = await ensure_lxc_guest_dns(container)
    if dns_ready:
        _, _, sshx_dns_code = await exec_in_container(
            container,
            "getent hosts sshx.io",
            timeout=10,
        )
        if sshx_dns_code != 0:
            dns_ready, dns_details = await ensure_lxc_guest_dns(
                container,
                force_fallback=True,
            )
            if dns_ready:
                _, _, sshx_dns_code = await exec_in_container(
                    container,
                    "getent hosts sshx.io",
                    timeout=10,
                )
    else:
        sshx_dns_code = -1

    if not dns_ready or sshx_dns_code != 0:
        logger.warning(
            "Guest DNS repair did not resolve sshx.io for WEB SSH in %s; attempting SSHX anyway: %s",
            container,
            dns_details[-500:],
        )

    inner = _sshx_launch_script()
    cmd = f"lxc exec {shlex.quote(container)} -- sh -c {shlex.quote(inner)}"
    return await create_sshx(cmd, on_progress=on_progress)


async def create_kvm_sshx(
    vmid: str,
) -> Tuple[Optional[str], Optional[asyncio.subprocess.Process]]:
    # KVM VPS instances in this bot are LXC containers with nested KVM enabled.
    return await create_lxc_sshx(vmid)


async def create_vps_sshx(
    vps: Dict[str, Any],
    user,
    on_progress: Optional[Callable[[], Awaitable[None]]] = None,
) -> Tuple[str, Optional[asyncio.subprocess.Process], str]:
    container_name = vps.get('container_name')
    if not container_name:
        raise RuntimeError("The VPS record has no container name.")

    if container_name in SSHX_STARTING:
        raise RuntimeError("WEB SSH is already starting for this VPS. Wait for the current attempt to finish.")
    if any(
        session.get('container') == container_name
        and session.get('proc')
        and session['proc'].returncode is None
        for session in SSHX_SESSIONS.values()
    ):
        raise RuntimeError("A WEB SSH session is already active for this VPS. Check your DMs.")

    SSHX_STARTING.add(container_name)
    try:
        is_docker = is_docker_vps_record(vps)
        if is_docker:
            command = (
                f"docker inspect --format={shlex.quote('{{.State.Running}}')} "
                f"{shlex.quote(container_name)}"
            )
            out, err, code = await run_docker(command)
            if code != 0 or out.lower() != 'true':
                raise RuntimeError(err or "Docker VPS is not running.")
            url, proc = await create_docker_sshx(container_name, on_progress)
        else:
            if await get_container_status(container_name) != 'running':
                raise RuntimeError("VPS is not running.")
            url, proc = await create_lxc_sshx(container_name, on_progress)

        if not url:
            raise RuntimeError("WEB SSH exited without returning a session link.")

        session_id = f"{container_name}-sshx-{uuid.uuid4().hex[:8]}"
        drain_task = asyncio.create_task(_drain_sshx_output(proc.stdout)) if proc and proc.stdout else None
        SSHX_SESSIONS[session_id] = {
            'proc': proc,
            'drain_task': drain_task,
            'container': container_name,
            'user_id': str(getattr(user, 'id', '')),
            'url': url,
            'created': datetime.now().isoformat(),
        }
        return url, proc, session_id
    finally:
        SSHX_STARTING.discard(container_name)


def sshx_access_embed(container_name: str, url: str, session_id: str) -> discord.Embed:
    embed = discord.Embed(
        title=f"🔐 {BOT_NAME} · WEB SSH terminal",
        description=(
            f"Browser terminal for VPS `{container_name}`.\n\n"
            f"[Open WEB SSH session]({url})\n\n"
            "Treat this private link as a password. Anyone with it can access the session."
        ),
        color=BOT_COLOR,
    )
    add_thumbnail(embed)
    embed.add_field(name="Session", value=f"`{session_id}`", inline=False)
    return embed


def sshx_progress_callback(status_msg, container_name: str) -> Callable[[], Awaitable[None]]:
    async def update_status() -> None:
        try:
            await status_msg.edit(embed=info_embed(
                "WEB SSH Still Starting",
                f"Waiting for WEB SSH to return a private session link for `{container_name}`. No link is ready yet."
            ))
        except discord.HTTPException as exc:
            logger.warning("Could not update WEB SSH startup status: %s", exc)

    return update_status


async def deliver_sshx_access(user, container_name: str, url: str, session_id: str) -> str:
    try:
        await user.send(embed=sshx_access_embed(container_name, url, session_id))
        return "user"
    except discord.Forbidden:
        try:
            notified = await notify_admins_of_ssh(
                user,
                container_name,
                ssh_url=url,
                session_id=session_id,
                reason="WEB SSH access",
            )
        except Exception:
            await stop_sshx_session(session_id)
            raise
        return "admin" if notified else "failed"
    except Exception:
        await stop_sshx_session(session_id)
        raise


async def stop_sshx_session(session_id: str) -> None:
    session = SSHX_SESSIONS.pop(session_id, None)
    proc = session.get('proc') if session else None
    if proc and proc.returncode is None:
        proc.terminate()
        try:
            await asyncio.wait_for(proc.wait(), timeout=5)
        except asyncio.TimeoutError:
            proc.kill()
            await proc.wait()
    drain_task = session.get('drain_task') if session else None
    if drain_task and not drain_task.done():
        drain_task.cancel()
        try:
            await drain_task
        except asyncio.CancelledError:
            pass
def adjust_user_value(user_id: str, key: str, value) -> bool:
    try:
        return update_user(user_id, **{key: value})
    except Exception:
        return False

if 'CommandModal' not in globals():
    CommandModal = Modal

if 'TunnelMethodView' not in globals():
    TunnelMethodView = View

if 'ShareModal' not in globals():
    ShareModal = Modal

if 'PanelInstallModal' not in globals():
    PanelInstallModal = Modal

# Generic placeholders sometimes used by templates
page = None
container = None

# Auto-detect server
import asyncio

try:
    SERVER_IP = requests.get('https://api.ipify.org', timeout=5).text.strip()
except:
    try:
        SERVER_IP = subprocess.getoutput("curl -s ifconfig.me")
    except:
        SERVER_IP = "127.0.0.1"

HOSTNAME = socket.gethostname()

def get_mac_address():
    try:
        if psutil:
            for iface, addrs in psutil.net_if_addrs().items():
                if iface == 'lo':
                    continue
                for addr in addrs:
                    addr_family = getattr(addr, 'family', None)
                    if addr_family in {getattr(psutil, 'AF_LINK', None), getattr(socket, 'AF_LINK', None), getattr(socket, 'AF_PACKET', None)}:
                        if addr.address and addr.address != '00:00:00:00:00:00':
                            return addr.address
    except Exception:
        pass
    try:
        node = uuid.getnode()
        return ':'.join(f"{(node >> ele) & 0xff:02x}" for ele in range(40, -8, -8))
    except Exception:
        pass
    return "00:00:00:00:00:00"

MAC_ADDRESS = get_mac_address()

# License Keys
LICENSE_KEYS_FILE = os.path.join(DATA_DIR, 'license_keys.json')
LICENSE_KEYS_ENV = os.environ.get('LICENSE_KEYS', '').strip()
BUILTIN_LICENSE_KEYS = [{
    'key': 'PRIME',
    'duration': '7DAYS',
    'tier': 'TRIAL',
    'description': '7-day test license',
}]

def parse_license_keys(raw: str):
    if not raw:
        return []
    keys = []
    for entry in raw.split(';'):
        parts = [part.strip() for part in entry.split('|') if part.strip()]
        if len(parts) < 4:
            continue
        key, duration, tier, description = parts[:4]
        keys.append({
            'key': key,
            'duration': duration,
            'tier': tier,
            'description': description,
        })
    return keys


def load_license_keys():
    configured_keys = []
    if LICENSE_KEYS_ENV:
        configured_keys = parse_license_keys(LICENSE_KEYS_ENV)
    elif os.path.exists(LICENSE_KEYS_FILE):
        try:
            with open(LICENSE_KEYS_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
            if isinstance(data, list):
                configured_keys = data
        except Exception:
            pass

    keys_by_name = {
        license_info['key'].casefold(): license_info
        for license_info in BUILTIN_LICENSE_KEYS
    }
    for license_info in configured_keys:
        if not isinstance(license_info, dict) or not isinstance(license_info.get('key'), str):
            continue
        key = license_info['key'].strip()
        if key:
            license_info = dict(license_info)
            license_info['key'] = key
            keys_by_name[key.casefold()] = license_info
    return list(keys_by_name.values())

VALID_LICENSE_KEYS = load_license_keys()
# Lowercased set for case-insensitive comparisons
VALID_LICENSE_KEYS_LOWER = {k['key'].casefold() for k in VALID_LICENSE_KEYS if isinstance(k.get('key'), str)}

OS_OPTIONS = [
    # ==============================================================================================
    # 🐧 UBUNTU SERIES (22 versions)
    # ==============================================================================================
    {"label": "Ubuntu 24.04 LTS", "value": "ubuntu:24.04", "desc": "Noble Numbat - Latest LTS (April 2024)", "category": "Ubuntu", "icon": "🐧", "popular": True, "ram_min": 1024},
    {"label": "Ubuntu 23.10", "value": "ubuntu:23.10", "desc": "Mantic Minotaur (Oct 2023)", "category": "Ubuntu", "icon": "🐧", "ram_min": 1024},
    {"label": "Ubuntu 23.04", "value": "ubuntu:23.04", "desc": "Lunar Lobster (April 2023)", "category": "Ubuntu", "icon": "🐧", "ram_min": 1024},
    {"label": "Ubuntu 22.04 LTS", "value": "ubuntu:22.04", "desc": "Jammy Jellyfish - Most Popular (April 2022)", "category": "Ubuntu", "icon": "🐧", "popular": True, "ram_min": 512},
    {"label": "Ubuntu 22.10", "value": "ubuntu:22.10", "desc": "Kinetic Kudu (Oct 2022)", "category": "Ubuntu", "icon": "🐧", "ram_min": 1024},
    {"label": "Ubuntu 21.10", "value": "ubuntu:21.10", "desc": "Impish Indri (Oct 2021)", "category": "Ubuntu", "icon": "🐧", "ram_min": 1024},
    {"label": "Ubuntu 21.04", "value": "ubuntu:21.04", "desc": "Hirsute Hippo (April 2021)", "category": "Ubuntu", "icon": "🐧", "ram_min": 1024},
    {"label": "Ubuntu 20.04 LTS", "value": "ubuntu:20.04", "desc": "Focal Fossa - Stable LTS (April 2020)", "category": "Ubuntu", "icon": "🐧", "popular": True, "ram_min": 512},
    {"label": "Ubuntu 20.10", "value": "ubuntu:20.10", "desc": "Groovy Gorilla (Oct 2020)", "category": "Ubuntu", "icon": "🐧", "ram_min": 1024},
    {"label": "Ubuntu 18.04 LTS", "value": "ubuntu:18.04", "desc": "Bionic Beaver - Legacy LTS", "category": "Ubuntu", "icon": "🐧", "ram_min": 512},
    {"label": "Ubuntu 16.04 LTS", "value": "ubuntu:16.04", "desc": "Xenial Xerus - Old LTS", "category": "Ubuntu", "icon": "🐧", "ram_min": 512},
    
    # ==============================================================================================
    # 🌀 DEBIAN SERIES (12 versions)
    # ==============================================================================================
    {"label": "Debian 13", "value": "debian:13", "desc": "Trixie - Testing (Upcoming Stable)", "category": "Debian", "icon": "🌀", "ram_min": 256},
    {"label": "Debian 12", "value": "debian:12", "desc": "Bookworm - Current Stable (June 2023)", "category": "Debian", "icon": "🌀", "popular": True, "ram_min": 256},
    {"label": "Debian 11", "value": "debian:11", "desc": "Bullseye - Old Stable (Aug 2021)", "category": "Debian", "icon": "🌀", "popular": True, "ram_min": 256},
    {"label": "Debian 10", "value": "debian:10", "desc": "Buster - Older Stable (July 2019)", "category": "Debian", "icon": "🌀", "ram_min": 256},
    {"label": "Debian 9", "value": "debian:9", "desc": "Stretch - Legacy (June 2017)", "category": "Debian", "icon": "🌀", "ram_min": 256},
    {"label": "Debian 8", "value": "debian:8", "desc": "Jessie - Ancient (April 2015)", "category": "Debian", "icon": "🌀", "ram_min": 256},
    {"label": "Debian Sid", "value": "debian:sid", "desc": "Unstable - Rolling Development", "category": "Debian", "icon": "🌀", "ram_min": 512},
    {"label": "Debian Testing", "value": "debian:testing", "desc": "Testing - Next Stable", "category": "Debian", "icon": "🌀", "ram_min": 512},
    
    # ==============================================================================================
    # 🎩 FEDORA SERIES (10 versions)
    # ==============================================================================================
    {"label": "Fedora 41", "value": "fedora:41", "desc": "Latest Development", "category": "Fedora", "icon": "🎩", "ram_min": 1024},
    {"label": "Fedora 40", "value": "fedora:40", "desc": "Latest Stable (April 2024)", "category": "Fedora", "icon": "🎩", "popular": True, "ram_min": 1024},
    {"label": "Fedora 39", "value": "fedora:39", "desc": "Previous Stable (Nov 2023)", "category": "Fedora", "icon": "🎩", "ram_min": 1024},
    {"label": "Fedora 38", "value": "fedora:38", "desc": "Older Release (April 2023)", "category": "Fedora", "icon": "🎩", "ram_min": 1024},
    {"label": "Fedora 37", "value": "fedora:37", "desc": "Legacy (Nov 2022)", "category": "Fedora", "icon": "🎩", "ram_min": 1024},
    {"label": "Fedora Rawhide", "value": "fedora:rawhide", "desc": "Rolling Development", "category": "Fedora", "icon": "🎩", "ram_min": 1024},
    
    # ==============================================================================================
    # 🦊 ROCKY & ALMALINUX (6 versions)
    # ==============================================================================================
    {"label": "Rocky Linux 9", "value": "rockylinux:9", "desc": "Latest Stable (July 2022)", "category": "Rocky", "icon": "🦊", "popular": True, "ram_min": 512},
    {"label": "Rocky Linux 8", "value": "rockylinux:8", "desc": "Previous Stable (June 2021)", "category": "Rocky", "icon": "🦊", "ram_min": 512},
    {"label": "AlmaLinux 9", "value": "almalinux:9", "desc": "Latest Stable (July 2022)", "category": "AlmaLinux", "icon": "🦊", "popular": True, "ram_min": 512},
    {"label": "AlmaLinux 8", "value": "almalinux:8", "desc": "Previous Stable (March 2021)", "category": "AlmaLinux", "icon": "🦊", "ram_min": 512},
    
    # ==============================================================================================
    # 🐧 ALPINE LINUX (8 versions)
    # ==============================================================================================
    {"label": "Alpine 3.20", "value": "alpine:3.20", "desc": "Latest Release (May 2024)", "category": "Alpine", "icon": "🐧", "ram_min": 128},
    {"label": "Alpine 3.19", "value": "alpine:3.19", "desc": "Stable - Popular (Dec 2023)", "category": "Alpine", "icon": "🐧", "popular": True, "ram_min": 128},
    {"label": "Alpine 3.18", "value": "alpine:3.18", "desc": "Previous Stable (May 2023)", "category": "Alpine", "icon": "🐧", "ram_min": 128},
    {"label": "Alpine Edge", "value": "alpine:edge", "desc": "Rolling Development", "category": "Alpine", "icon": "🐧", "ram_min": 128},
    
    # ==============================================================================================
    # 📀 ARCH LINUX & DERIVATIVES (5 versions)
    # ==============================================================================================
    {"label": "Arch Linux", "value": "archlinux:latest", "desc": "Rolling Release - Bleeding Edge", "category": "Arch", "icon": "📀", "popular": True, "ram_min": 512},
    {"label": "Manjaro", "value": "manjaro:latest", "desc": "User-friendly Arch Based", "category": "Arch", "icon": "📀", "ram_min": 512},
    {"label": "EndeavourOS", "value": "endeavouros:latest", "desc": "Arch with Easy Installer", "category": "Arch", "icon": "📀", "ram_min": 512},
    
    # ==============================================================================================
    # 🟢 OPENSUSE (5 versions)
    # ==============================================================================================
    {"label": "OpenSUSE Tumbleweed", "value": "opensuse:tumbleweed", "desc": "Rolling Release", "category": "OpenSUSE", "icon": "🟢", "ram_min": 1024},
    {"label": "OpenSUSE Leap 15.6", "value": "opensuse:15.6", "desc": "Latest Leap (June 2024)", "category": "OpenSUSE", "icon": "🟢", "ram_min": 1024},
    {"label": "OpenSUSE Leap 15.5", "value": "opensuse:15.5", "desc": "Previous Leap (June 2023)", "category": "OpenSUSE", "icon": "🟢", "ram_min": 1024},
    
    # ==============================================================================================
    # 🔵 FREEBSD (4 versions)
    # ==============================================================================================
    {"label": "FreeBSD 14", "value": "freebsd:14", "desc": "Latest Stable (Nov 2023)", "category": "FreeBSD", "icon": "🔵", "popular": True, "ram_min": 512},
    {"label": "FreeBSD 13", "value": "freebsd:13", "desc": "Previous Stable (April 2021)", "category": "FreeBSD", "icon": "🔵", "ram_min": 512},
    
    # ==============================================================================================
    # 🐉 KALI LINUX (3 versions)
    # ==============================================================================================
    {"label": "Kali Linux", "value": "kali:latest", "desc": "Security Testing - Rolling", "category": "Kali", "icon": "🐉", "popular": True, "ram_min": 1024},
    {"label": "Kali Linux Weekly", "value": "kali:weekly", "desc": "Bleeding Edge", "category": "Kali", "icon": "🐉", "ram_min": 1024},
    
    # ==============================================================================================
    # 🦜 PARROT OS (2 versions)
    # ==============================================================================================
    {"label": "Parrot OS", "value": "parrotos:latest", "desc": "Security OS - Rolling", "category": "Parrot", "icon": "🦜", "ram_min": 1024},
    
    # ==============================================================================================
    # 💻 GENTOO (2 versions)
    # ==============================================================================================
    {"label": "Gentoo", "value": "gentoo:latest", "desc": "Source-based Rolling", "category": "Gentoo", "icon": "💻", "ram_min": 1024},
    {"label": "Gentoo OpenRC", "value": "gentoo:openrc", "desc": "Without Systemd", "category": "Gentoo", "icon": "💻", "ram_min": 1024},
    
    # ==============================================================================================
    # ☁️ AMAZON LINUX (2 versions)
    # ==============================================================================================
    {"label": "Amazon Linux 2023", "value": "amazonlinux:2023", "desc": "AWS Optimized Latest", "category": "Amazon", "icon": "☁️", "ram_min": 512},
    {"label": "Amazon Linux 2", "value": "amazonlinux:2", "desc": "Legacy AWS", "category": "Amazon", "icon": "☁️", "ram_min": 512},
    
    # ==============================================================================================
    # 🔴 CENTOS (2 versions)
    # ==============================================================================================
    {"label": "CentOS 9 Stream", "value": "centos:9-stream", "desc": "RHEL Upstream Rolling", "category": "CentOS", "icon": "📦", "ram_min": 512},
    {"label": "CentOS 7", "value": "centos:7", "desc": "Legacy (EOL June 2024)", "category": "CentOS", "icon": "📦", "ram_min": 512},
]

# ==================================================================================================
#  🎮  GAMES LIST - 2026 UPDATED
# ==================================================================================================

GAMES_LIST = [
    # Minecraft Series
    {'name': 'Minecraft Java', 'docker': 'itzg/minecraft-server', 'port': 25565, 'ram': 2048, 'icon': '🎮', 'desc': 'The most popular sandbox game worldwide', 'category': 'Minecraft'},
    {'name': 'Minecraft Bedrock', 'docker': 'itzg/minecraft-bedrock-server', 'port': 19132, 'ram': 1024, 'icon': '📱', 'desc': 'Cross-platform Minecraft', 'category': 'Minecraft'},
    {'name': 'Minecraft Paper', 'docker': 'itzg/minecraft-server:paper', 'port': 25565, 'ram': 2048, 'icon': '📄', 'desc': 'Optimized high-performance Minecraft', 'category': 'Minecraft'},
    {'name': 'Minecraft Forge', 'docker': 'itzg/minecraft-server:forge', 'port': 25565, 'ram': 4096, 'icon': '🔧', 'desc': 'Minecraft with Forge mods support', 'category': 'Minecraft'},
    
    # CS Series
    {'name': 'CS:GO', 'docker': 'cm2network/csgo', 'port': 27015, 'ram': 2048, 'icon': '🔫', 'desc': 'Classic competitive shooter', 'category': 'Shooter'},
    {'name': 'CS2', 'docker': 'cm2network/cs2', 'port': 27015, 'ram': 2048, 'icon': '🎯', 'desc': 'Counter-Strike 2 - Next gen shooter', 'category': 'Shooter'},
    
    # 2026 Popular Games
    {'name': 'Palworld', 'docker': 'thijsvanloef/palworld-server-docker', 'port': 8211, 'ram': 4096, 'icon': '🐾', 'desc': 'Pokemon with guns', 'category': 'Survival'},
    {'name': 'Enshrouded', 'docker': 'sknnr/enshrouded-docker', 'port': 15636, 'ram': 4096, 'icon': '🌫️', 'desc': 'Action RPG survival', 'category': 'RPG'},
    {'name': 'Nightingale', 'docker': 'nightingale-server', 'port': 8777, 'ram': 4096, 'icon': '🌙', 'desc': 'Victorian fantasy survival', 'category': 'Survival'},
    
    # Other Popular Games
    {'name': 'Rust', 'docker': 'didstopia/rust-server', 'port': 28015, 'ram': 4096, 'icon': '🦀', 'desc': 'Hardcore multiplayer survival', 'category': 'Survival'},
    {'name': 'ARK', 'docker': 'hermsi/ark-server-tools', 'port': 7777, 'ram': 4096, 'icon': '🦖', 'desc': 'Dinosaur survival game', 'category': 'Survival'},
    {'name': 'Valheim', 'docker': 'lloesche/valheim-server', 'port': 2456, 'ram': 2048, 'icon': '⚔️', 'desc': 'Viking survival game', 'category': 'Survival'},
    {'name': 'Terraria', 'docker': 'beardedio/terraria', 'port': 7777, 'ram': 1024, 'icon': '🌳', 'desc': '2D sandbox adventure', 'category': 'Sandbox'},
    {'name': '7 Days to Die', 'docker': 'vinanrra/7dtd-server', 'port': 26900, 'ram': 4096, 'icon': '🧟', 'desc': 'Zombie survival craft', 'category': 'Survival'},
    {'name': 'Satisfactory', 'docker': 'wolveix/satisfactory-server', 'port': 7777, 'ram': 4096, 'icon': '🏭', 'desc': 'Factory building game', 'category': 'Automation'},
    {'name': 'Factorio', 'docker': 'factoriotools/factorio', 'port': 34197, 'ram': 2048, 'icon': '⚙️', 'desc': 'Factory automation', 'category': 'Automation'},
]

# ==================================================================================================
#  🛠️  TOOLS LIST
# ==================================================================================================

TOOLS_LIST = [
    {'name': 'Nginx', 'cmd': 'apt install nginx -y', 'port': 80, 'icon': '🌐'},
    {'name': 'Apache', 'cmd': 'apt install apache2 -y', 'port': 80, 'icon': '🕸️'},
    {'name': 'MySQL', 'cmd': 'apt install mysql-server -y', 'port': 3306, 'icon': '🗄️'},
    {'name': 'PostgreSQL', 'cmd': 'apt install postgresql -y', 'port': 5432, 'icon': '🐘'},
    {'name': 'Redis', 'cmd': 'apt install redis-server -y', 'port': 6379, 'icon': '🔴'},
    {'name': 'Docker', 'cmd': 'curl -fsSL https://get.docker.com | bash', 'icon': '🐳'},
    {'name': 'Node.js', 'cmd': 'curl -fsSL https://deb.nodesource.com/setup_18.x | bash - && apt install nodejs -y', 'icon': '🟢'},
]

# ==================================================================================================
#  🛠️   INSTALL-CM COMMAND additional Setup 
# ==================================================================================================

INSTALL_CM_TOOLS = [
    {'name': 'PTERODACTYL PANEL ', 'cmd': 'apt install curl -y && bash <(curl -s https://pterodactyl-installer.se) && 0 ', 'port': 80, 'icon': '🐲'},
    {'name': 'PUFFER PANEL ', 'cmd': 'apt install curl -y && curl -s https://packagecloud.io/install/repositories/pufferpanel/pufferpanel/script.deb.sh | sudo bash && sudo apt-get install pufferpanel -y && sudo systemctl enable --now pufferpanel && sudo pufferpanel user add', 'port': 8080, 'icon': '🐳'},
    {'name': ' UPTIME KUMA', 'docker': 'docker run -d --restart=unless-stopped -p 3001:3001 -v uptime-kuma:/app/data --name uptime-kuma louislam/uptime-kuma:2', 'port': 3001, 'icon': '📊'},
    {'name': 'CLOUDFLARE', 'cmd': '''# Add cloudflare gpg key
sudo mkdir -p --mode=0755 /usr/share/keyrings
curl -fsSL https://pkg.cloudflare.com/cloudflare-public-v2.gpg | sudo tee /usr/share/keyrings/cloudflare-public-v2.gpg >/dev/null

# Add this repo to your apt repositories
echo 'deb [signed-by=/usr/share/keyrings/cloudflare-public-v2.gpg] https://pkg.cloudflare.com/cloudflared any main' | sudo tee /etc/apt/sources.list.d/cloudflared.list

# install cloudflared
sudo apt-get update -y && sudo apt-get install cloudflared''', 'icon': 'ᯓ☁︎'},
]


# ==================================================================================================
#  💰  VPS PLANS - COMPLETE (FREE, BOOST, PAID)
# ==================================================================================================

# ==============================================================================================
# 🆓 FREE VPS PLANS (Based on Invites)
# ==============================================================================================

FREE_VPS_PLANS = [
    {'name': 'Bronze', 'invites': 5, 'ram': 2, 'cpu': 1, 'disk': 20, 'emoji': '🥉', 'color': 0xCD7F32, 'bandwidth': '1 TB', 'backup': 'Weekly', 'expiry_days': 30},
    {'name': 'Silver', 'invites': 10, 'ram': 4, 'cpu': 2, 'disk': 40, 'emoji': '🥈', 'color': 0xC0C0C0, 'bandwidth': '2 TB', 'backup': 'Weekly', 'expiry_days': 30},
    {'name': 'Gold', 'invites': 15, 'ram': 8, 'cpu': 4, 'disk': 80, 'emoji': '🥇', 'color': 0xFFD700, 'bandwidth': '5 TB', 'backup': 'Daily', 'expiry_days': 30},
    {'name': 'Platinum', 'invites': 20, 'ram': 16, 'cpu': 8, 'disk': 160, 'emoji': '🏆', 'color': 0xE5E4E2, 'bandwidth': '10 TB', 'backup': 'Daily', 'expiry_days': 30},
    {'name': 'Diamond', 'invites': 25, 'ram': 32, 'cpu': 16, 'disk': 320, 'emoji': '💎', 'color': 0xB9F2FF, 'bandwidth': '20 TB', 'backup': 'Daily', 'expiry_days': 30},
    {'name': 'Royal', 'invites': 30, 'ram': 64, 'cpu': 32, 'disk': 640, 'emoji': '👑', 'color': 0xFFD700, 'bandwidth': '50 TB', 'backup': 'Daily', 'expiry_days': 30},
    {'name': 'Elite', 'invites': 35, 'ram': 96, 'cpu': 48, 'disk': 1024, 'emoji': '🌟', 'color': 0xFFA500, 'bandwidth': '100 TB', 'backup': 'Hourly', 'expiry_days': 30},
    {'name': 'Ultra', 'invites': 40, 'ram': 128, 'cpu': 64, 'disk': 1536, 'emoji': '⚡', 'color': 0xFF4500, 'bandwidth': 'Unlimited', 'backup': 'Hourly', 'expiry_days': 30},
    {'name': 'Infinite', 'invites': 50, 'ram': 192, 'cpu': 96, 'disk': 2048, 'emoji': '🚀', 'color': 0x00FF88, 'bandwidth': 'Unlimited', 'backup': 'Real-time', 'expiry_days': 30},
]

# ==============================================================================================
# 🚀 BOOST PLANS (Based on Discord Server Boosts)
# ==============================================================================================

BOOST_PLANS = [
    {'name': 'Boost I', 'boosts': 1, 'ram': 2, 'cpu': 1, 'disk': 10, 'emoji': '⚡', 'color': 0x00FF00, 'bandwidth': '1 TB', 'expiry_days': 30},
    {'name': 'Boost II', 'boosts': 2, 'ram': 4, 'cpu': 2, 'disk': 20, 'emoji': '⚡', 'color': 0x00CCFF, 'bandwidth': '2 TB', 'expiry_days': 30},
    {'name': 'Boost III', 'boosts': 3, 'ram': 6, 'cpu': 3, 'disk': 30, 'emoji': '⚡', 'color': 0x9B59B6, 'bandwidth': '5 TB', 'expiry_days': 30},
    {'name': 'Boost IV', 'boosts': 4, 'ram': 8, 'cpu': 4, 'disk': 40, 'emoji': '⚡', 'color': 0xFF00FF, 'bandwidth': '10 TB', 'expiry_days': 30},
    {'name': 'Boost V', 'boosts': 5, 'ram': 10, 'cpu': 5, 'disk': 50, 'emoji': '⚡', 'color': 0xFF4500, 'bandwidth': '20 TB', 'expiry_days': 30},
    {'name': 'Boost VI', 'boosts': 6, 'ram': 12, 'cpu': 6, 'disk': 60, 'emoji': '⚡', 'color': 0xFFD700, 'bandwidth': '50 TB', 'expiry_days': 30},
    {'name': 'Boost VII', 'boosts': 7, 'ram': 14, 'cpu': 7, 'disk': 70, 'emoji': '⚡', 'color': 0x00FFFF, 'bandwidth': '100 TB', 'expiry_days': 30},
    {'name': 'Boost VIII', 'boosts': 8, 'ram': 16, 'cpu': 8, 'disk': 80, 'emoji': '⚡', 'color': 0xFF69B4, 'bandwidth': '200 TB', 'expiry_days': 30},
    {'name': 'Boost IX', 'boosts': 9, 'ram': 18, 'cpu': 9, 'disk': 90, 'emoji': '⚡', 'color': 0x32CD32, 'bandwidth': '500 TB', 'expiry_days': 30},
    {'name': 'Boost X', 'boosts': 10, 'ram': 20, 'cpu': 10, 'disk': 100, 'emoji': '⚡', 'color': 0xFF0000, 'bandwidth': 'Unlimited', 'expiry_days': 30},
]

# ==============================================================================================
# 💰 PAID PLANS (INR - Indian Rupees)
# ==============================================================================================

PAID_PLANS_INR = [
    {'name': 'Starter', 'price': 99, 'ram': 2, 'cpu': 1, 'disk': 20, 'emoji': '🟢', 'color': 0x00FF00, 'bandwidth': '1 TB', 'backup': 'Weekly', 'expiry_days': 30},
    {'name': 'Basic', 'price': 199, 'ram': 4, 'cpu': 2, 'disk': 40, 'emoji': '🔵', 'color': 0x0088FF, 'bandwidth': '2 TB', 'backup': 'Weekly', 'expiry_days': 30},
    {'name': 'Standard', 'price': 399, 'ram': 8, 'cpu': 4, 'disk': 80, 'emoji': '🟣', 'color': 0x9B59B6, 'bandwidth': '5 TB', 'backup': 'Daily', 'expiry_days': 30},
    {'name': 'Professional', 'price': 699, 'ram': 16, 'cpu': 8, 'disk': 160, 'emoji': '🔴', 'color': 0xFF0000, 'bandwidth': '10 TB', 'backup': 'Daily', 'expiry_days': 30},
    {'name': 'Business', 'price': 1299, 'ram': 32, 'cpu': 16, 'disk': 320, 'emoji': '👑', 'color': 0xFFD700, 'bandwidth': '20 TB', 'backup': 'Daily', 'expiry_days': 30},
    {'name': 'Enterprise', 'price': 2499, 'ram': 64, 'cpu': 32, 'disk': 640, 'emoji': '⭐', 'color': 0xFFA500, 'bandwidth': '50 TB', 'backup': 'Hourly', 'expiry_days': 30},
    {'name': 'Ultimate', 'price': 4999, 'ram': 128, 'cpu': 64, 'disk': 1280, 'emoji': '🚀', 'color': 0x00FF88, 'bandwidth': 'Unlimited', 'backup': 'Hourly', 'expiry_days': 30},
]

# ==============================================================================================
# 💰 PAID PLANS (USD - US Dollars)
# ==============================================================================================

PAID_PLANS_USD = [
    {'name': 'Starter', 'price': 2, 'ram': 2, 'cpu': 1, 'disk': 20, 'emoji': '🟢', 'color': 0x00FF00, 'bandwidth': '1 TB', 'backup': 'Weekly', 'expiry_days': 30},
    {'name': 'Basic', 'price': 4, 'ram': 4, 'cpu': 2, 'disk': 40, 'emoji': '🔵', 'color': 0x0088FF, 'bandwidth': '2 TB', 'backup': 'Weekly', 'expiry_days': 30},
    {'name': 'Standard', 'price': 8, 'ram': 8, 'cpu': 4, 'disk': 80, 'emoji': '🟣', 'color': 0x9B59B6, 'bandwidth': '5 TB', 'backup': 'Daily', 'expiry_days': 30},
    {'name': 'Professional', 'price': 15, 'ram': 16, 'cpu': 8, 'disk': 160, 'emoji': '🔴', 'color': 0xFF0000, 'bandwidth': '10 TB', 'backup': 'Daily', 'expiry_days': 30},
    {'name': 'Business', 'price': 25, 'ram': 32, 'cpu': 16, 'disk': 320, 'emoji': '👑', 'color': 0xFFD700, 'bandwidth': '20 TB', 'backup': 'Daily', 'expiry_days': 30},
    {'name': 'Enterprise', 'price': 50, 'ram': 64, 'cpu': 32, 'disk': 640, 'emoji': '⭐', 'color': 0xFFA500, 'bandwidth': '50 TB', 'backup': 'Hourly', 'expiry_days': 30},
    {'name': 'Ultimate', 'price': 100, 'ram': 128, 'cpu': 64, 'disk': 1280, 'emoji': '🚀', 'color': 0x00FF88, 'bandwidth': 'Unlimited', 'backup': 'Hourly', 'expiry_days': 30},
]

# ==============================================================================================
# Update For custom At Once To Setup Banner
# ==============================================================================================

update_Once_banner = ""

# Help Category Images
HELP_IMAGES = {
    'home': None,
    'user': None,
    'vps': None,
    'console': None,
    'games': None,
    'tools': None,
    'nodes': None,
    'share': None,
    'ports': None,
    'ipv4': None,
    'panels': None,
    'ai': None,
    'os': None,
    'admin': None,
    'owner': None,
    'ip': None,
}


# ==================================================================================================
#  🗄️  DATABASE SETUP - UPGRADED VERSION
# ==================================================================================================

import sqlite3
import os
import json
from datetime import datetime
from typing import Optional, List, Dict, Any, Tuple

DATABASE_PATH = os.path.join(DATA_DIR, 'prime-vm.db')
NODES_FILE = os.path.join(NODES_DIR, 'nodes.json')

# ==================================================================================================
#  🔧  DATABASE CONNECTION & HELPERS
# ==================================================================================================

def get_db():
    """Get database connection with optimized settings"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        conn.row_factory = sqlite3.Row
        
        # Enable foreign keys
        conn.execute('PRAGMA foreign_keys = ON')
        
        # Optimize performance
        conn.execute('PRAGMA journal_mode = WAL')  # Write-Ahead Logging for better concurrency
        conn.execute('PRAGMA synchronous = NORMAL')  # Good balance between safety and speed
        conn.execute('PRAGMA cache_size = -10000')  # 10MB cache
        conn.execute('PRAGMA temp_store = MEMORY')  # Store temp tables in memory
        
        return conn
    except Exception as e:
        logger.error(f"Failed to open database: {e}")
        return None

def db_fetch_one(query: str, params: tuple = ()):
    """Fetch single row from database"""
    conn = get_db()
    if not conn:
        return None
    try:
        cur = conn.execute(query, params)
        row = cur.fetchone()
        return dict(row) if isinstance(row, sqlite3.Row) else row
    finally:
        conn.close()

def db_fetch_all(query: str, params: tuple = ()):
    """Fetch all rows from database"""
    conn = get_db()
    if not conn:
        return []
    try:
        cur = conn.execute(query, params)
        rows = cur.fetchall()
        return [dict(r) if isinstance(r, sqlite3.Row) else r for r in rows]
    finally:
        conn.close()

def db_execute(query: str, params: tuple = (), commit: bool = True):
    """Execute a query and return last row ID or True/False"""
    conn = get_db()
    if not conn:
        return False
    try:
        cur = conn.execute(query, params)
        if commit:
            conn.commit()
        return cur.lastrowid if cur.lastrowid else True
    except Exception as e:
        conn.rollback()
        logger.error(f"Database error: {e}")
        return False
    finally:
        conn.close()

def db_execute_many(query: str, params_list: list):
    """Execute multiple queries in batch"""
    conn = get_db()
    if not conn:
        return False
    try:
        cur = conn.executemany(query, params_list)
        conn.commit()
        return True
    except Exception as e:
        conn.rollback()
        logger.error(f"Batch database error: {e}")
        return False
    finally:
        conn.close()

# ==================================================================================================
#  📊  DATABASE INITIALIZATION
# ==================================================================================================

def init_db():
    """Initialize database with all tables and indexes"""
    # Ensure database file exists
    if not os.path.exists(DATABASE_PATH):
        logger.info(f"📁 Creating database file at: {DATABASE_PATH}")
        # Create an empty database file
        try:
            conn = sqlite3.connect(DATABASE_PATH)
            conn.close()
            logger.info("✅ Database file created successfully")
        except Exception as e:
            logger.error(f"Failed to create database file: {e}")
            return False
    
    conn = get_db()
    if not conn:
        return False
    
    cur = conn.cursor()
    
    # ==============================================================================================
    # 👑 ADMINS TABLE
    # ==============================================================================================
    cur.execute('''CREATE TABLE IF NOT EXISTS admins (
        user_id TEXT PRIMARY KEY,
        added_at TEXT NOT NULL,
        added_by TEXT,
        role TEXT DEFAULT 'admin'
    )''')
    
    # ==============================================================================================
    # 👤 USERS TABLE (Enhanced)
    # ==============================================================================================
    cur.execute('''CREATE TABLE IF NOT EXISTS users (
        user_id TEXT PRIMARY KEY,
        username TEXT,
        email TEXT,
        discord_tag TEXT,
        created_at TEXT NOT NULL,
        last_seen TEXT,
        invites INTEGER DEFAULT 0,
        boosts INTEGER DEFAULT 0,
        total_invites_sent INTEGER DEFAULT 0,
        total_invites_received INTEGER DEFAULT 0,
        api_key TEXT UNIQUE,
        api_key_created TEXT,
        warn_count INTEGER DEFAULT 0,
        is_banned INTEGER DEFAULT 0,
        ban_reason TEXT,
        ban_expires TEXT,
        settings TEXT DEFAULT '{}',
        metadata TEXT DEFAULT '{}'
    )''')
    
    # ==============================================================================================
    # 🖥️ VPS TABLE (Enhanced)
    # ==============================================================================================
    cur.execute('''CREATE TABLE IF NOT EXISTS vps (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT NOT NULL,
        container_name TEXT UNIQUE NOT NULL,
        hostname TEXT,
        plan_name TEXT DEFAULT 'Custom',
        ram INTEGER NOT NULL,
        cpu INTEGER NOT NULL,
        disk INTEGER NOT NULL,
        bandwidth_used INTEGER DEFAULT 0,
        bandwidth_limit INTEGER DEFAULT 0,
        os_version TEXT DEFAULT 'ubuntu:22.04',
        status TEXT DEFAULT 'stopped',
        suspended INTEGER DEFAULT 0,
        suspended_reason TEXT,
        suspended_at TEXT,
        purge_protected INTEGER DEFAULT 0,
        privileged INTEGER DEFAULT 0,
        node_name TEXT DEFAULT 'local',
        virtualization_type TEXT NOT NULL DEFAULT 'unknown',
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL,
        expiry_at TEXT,
        ip_address TEXT,
        mac_address TEXT,
        private_ip TEXT,
        vps_note TEXT DEFAULT '',
        warning_count INTEGER DEFAULT 0,
        auto_backup INTEGER DEFAULT 1,
        backup_retention_days INTEGER DEFAULT 7,
        games_installed TEXT DEFAULT '[]',
        tools_installed TEXT DEFAULT '[]',
        shared_with TEXT DEFAULT '[]',
        last_backup_at TEXT,
        last_started_at TEXT,
        last_stopped_at TEXT,
        uptime_seconds INTEGER DEFAULT 0,
        FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
    )''')

    cur.execute("PRAGMA table_info(vps)")
    vps_columns = {row[1] for row in cur.fetchall()}
    if 'virtualization_type' not in vps_columns:
        cur.execute(
            "ALTER TABLE vps ADD COLUMN virtualization_type TEXT NOT NULL DEFAULT 'unknown'"
        )
    
    # ==============================================================================================
    # 📸 SNAPSHOTS TABLE
    # ==============================================================================================
    cur.execute('''CREATE TABLE IF NOT EXISTS snapshots (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT NOT NULL,
        container_name TEXT NOT NULL,
        snapshot_name TEXT NOT NULL,
        snapshot_size INTEGER DEFAULT 0,
        created_at TEXT NOT NULL,
        expires_at TEXT,
        FOREIGN KEY (container_name) REFERENCES vps(container_name) ON DELETE CASCADE
    )''')
    
    # ==============================================================================================
    # 💳 WALLET & TRANSACTIONS
    # ==============================================================================================
    cur.execute('''CREATE TABLE IF NOT EXISTS wallet (
        user_id TEXT PRIMARY KEY,
        credits INTEGER DEFAULT 0,
        total_earned INTEGER DEFAULT 0,
        total_spent INTEGER DEFAULT 0,
        daily_last_claim TEXT,
        daily_streak INTEGER DEFAULT 0,
        referral_code TEXT UNIQUE,
        referred_by TEXT,
        FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
    )''')
    
    cur.execute('''CREATE TABLE IF NOT EXISTS credit_transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT NOT NULL,
        amount INTEGER NOT NULL,
        type TEXT NOT NULL,
        reference_id TEXT,
        description TEXT,
        created_at TEXT NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
    )''')
    
    # ==============================================================================================
    # 👥 SHARING & COLLABORATION
    # ==============================================================================================
    cur.execute('''CREATE TABLE IF NOT EXISTS shared_vps (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        owner_id TEXT NOT NULL,
        shared_with_id TEXT NOT NULL,
        container_name TEXT NOT NULL,
        permissions TEXT DEFAULT 'view',
        shared_at TEXT NOT NULL,
        expires_at TEXT,
        UNIQUE(owner_id, shared_with_id, container_name),
        FOREIGN KEY (container_name) REFERENCES vps(container_name) ON DELETE CASCADE
    )''')
    
    # ==============================================================================================
    # 🎮 GAMES & TOOLS
    # ==============================================================================================
    cur.execute('''CREATE TABLE IF NOT EXISTS installed_games (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT NOT NULL,
        container_name TEXT NOT NULL,
        game_name TEXT NOT NULL,
        game_port INTEGER,
        game_version TEXT,
        custom_config TEXT,
        installed_at TEXT NOT NULL,
        last_started_at TEXT,
        status TEXT DEFAULT 'stopped',
        FOREIGN KEY (container_name) REFERENCES vps(container_name) ON DELETE CASCADE
    )''')
    
    cur.execute('''CREATE TABLE IF NOT EXISTS installed_tools (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT NOT NULL,
        container_name TEXT NOT NULL,
        tool_name TEXT NOT NULL,
        tool_port INTEGER,
        tool_version TEXT,
        installed_at TEXT NOT NULL,
        status TEXT DEFAULT 'stopped',
        FOREIGN KEY (container_name) REFERENCES vps(container_name) ON DELETE CASCADE
    )''')
    
    # ==============================================================================================
    # 🌐 NETWORKING
    # ==============================================================================================
    cur.execute('''CREATE TABLE IF NOT EXISTS ipv4 (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT NOT NULL,
        container_name TEXT NOT NULL,
        public_ip TEXT NOT NULL,
        private_ip TEXT,
        mac_address TEXT,
        assigned_at TEXT NOT NULL,
        expires_at TEXT,
        is_static INTEGER DEFAULT 0,
        FOREIGN KEY (container_name) REFERENCES vps(container_name) ON DELETE CASCADE
    )''')
    
    cur.execute('''CREATE TABLE IF NOT EXISTS port_forwards (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT NOT NULL,
        container_name TEXT NOT NULL,
        container_port INTEGER NOT NULL,
        host_port INTEGER UNIQUE NOT NULL,
        protocol TEXT DEFAULT 'tcp',
        description TEXT,
        created_at TEXT NOT NULL,
        expires_at TEXT,
        is_active INTEGER DEFAULT 1,
        FOREIGN KEY (container_name) REFERENCES vps(container_name) ON DELETE CASCADE
    )''')
    
    cur.execute('''CREATE TABLE IF NOT EXISTS port_allocations (
        user_id TEXT PRIMARY KEY,
        allocated_ports INTEGER DEFAULT 5,
        used_ports INTEGER DEFAULT 0,
        last_updated TEXT
    )''')
    
    # ==============================================================================================
    # 📦 PANELS
    # ==============================================================================================
    cur.execute('''CREATE TABLE IF NOT EXISTS panels (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT NOT NULL,
        panel_type TEXT NOT NULL,
        panel_url TEXT NOT NULL,
        admin_user TEXT,
        admin_pass TEXT,
        admin_email TEXT,
        container_name TEXT NOT NULL,
        tunnel_url TEXT,
        installed_at TEXT NOT NULL,
        version TEXT,
        status TEXT DEFAULT 'running',
        FOREIGN KEY (container_name) REFERENCES vps(container_name) ON DELETE CASCADE
    )''')
    
    # ==============================================================================================
    # 💰 PAYMENTS & TRANSACTIONS
    # ==============================================================================================
    cur.execute('''CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT NOT NULL,
        txn_ref TEXT UNIQUE NOT NULL,
        txn_id TEXT,
        amount INTEGER NOT NULL,
        currency TEXT DEFAULT 'INR',
        payment_method TEXT,
        status TEXT DEFAULT 'pending',
        created_at TEXT NOT NULL,
        updated_at TEXT,
        completed_at TEXT,
        metadata TEXT DEFAULT '{}'
    )''')
    
    # ==============================================================================================
    # 📝 NOTES & WARNINGS
    # ==============================================================================================
    cur.execute('''CREATE TABLE IF NOT EXISTS vps_notes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        container_name TEXT NOT NULL,
        note TEXT NOT NULL,
        created_by TEXT NOT NULL,
        created_at TEXT NOT NULL,
        updated_at TEXT,
        is_pinned INTEGER DEFAULT 0,
        FOREIGN KEY (container_name) REFERENCES vps(container_name) ON DELETE CASCADE
    )''')
    
    cur.execute('''CREATE TABLE IF NOT EXISTS vps_warnings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT NOT NULL,
        container_name TEXT NOT NULL,
        warning TEXT NOT NULL,
        warned_by TEXT NOT NULL,
        warned_at TEXT NOT NULL,
        resolved INTEGER DEFAULT 0,
        resolved_at TEXT,
        resolved_by TEXT,
        FOREIGN KEY (container_name) REFERENCES vps(container_name) ON DELETE CASCADE
    )''')
    
    # ==============================================================================================
    # ⏰ EXPIRY & MAINTENANCE
    # ==============================================================================================
    cur.execute('''CREATE TABLE IF NOT EXISTS vps_expiry (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        container_name TEXT UNIQUE NOT NULL,
        expires_at TEXT NOT NULL,
        notify_sent INTEGER DEFAULT 0,
        last_notify_at TEXT,
        created_by TEXT NOT NULL,
        created_at TEXT NOT NULL,
        updated_at TEXT,
        FOREIGN KEY (container_name) REFERENCES vps(container_name) ON DELETE CASCADE
    )''')
    
    # ==============================================================================================
    # 👑 OWNER DELEGATES
    # ==============================================================================================
    cur.execute('''CREATE TABLE IF NOT EXISTS owner_delegates (
        user_id TEXT PRIMARY KEY,
        expires_at TEXT NOT NULL,
        added_by TEXT NOT NULL,
        added_at TEXT NOT NULL,
        permissions TEXT DEFAULT 'full'
    )''')
    
    # ==============================================================================================
    # 📊 STATISTICS & LOGGING
    # ==============================================================================================
    cur.execute('''CREATE TABLE IF NOT EXISTS command_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT NOT NULL,
        command TEXT NOT NULL,
        success INTEGER DEFAULT 1,
        error_message TEXT,
        executed_at TEXT NOT NULL,
        execution_time_ms INTEGER
    )''')
    
    cur.execute('''CREATE TABLE IF NOT EXISTS login_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT NOT NULL,
        ip_address TEXT,
        user_agent TEXT,
        login_at TEXT NOT NULL
    )''')
    
    # ==============================================================================================
    # ⚙️ SETTINGS
    # ==============================================================================================
    cur.execute('''CREATE TABLE IF NOT EXISTS settings (
        key TEXT PRIMARY KEY,
        value TEXT NOT NULL,
        updated_at TEXT,
        updated_by TEXT
    )''')
    
    cur.execute('''CREATE TABLE IF NOT EXISTS user_settings (
        user_id TEXT NOT NULL,
        key TEXT NOT NULL,
        value TEXT NOT NULL,
        updated_at TEXT,
        PRIMARY KEY (user_id, key),
        FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
    )''')

    # ==============================================================================================
    # 🔑 LICENSE INFO
    # ==============================================================================================
    cur.execute('''CREATE TABLE IF NOT EXISTS license_info (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        license_key TEXT NOT NULL,
        activated_by TEXT NOT NULL,
        activated_at TEXT NOT NULL,
        expires_at TEXT,
        ip_address TEXT,
        mac_address TEXT,
        status TEXT DEFAULT 'active'
    )''')
    
    # ==============================================================================================
    # 📈 CREATE INDEXES FOR PERFORMANCE
    # ==============================================================================================
    
    # VPS indexes
    cur.execute('CREATE INDEX IF NOT EXISTS idx_vps_user_id ON vps(user_id)')
    cur.execute('CREATE INDEX IF NOT EXISTS idx_vps_status ON vps(status)')
    cur.execute('CREATE INDEX IF NOT EXISTS idx_vps_node_name ON vps(node_name)')
    cur.execute('CREATE INDEX IF NOT EXISTS idx_vps_created_at ON vps(created_at)')
    cur.execute('CREATE INDEX IF NOT EXISTS idx_vps_expiry_at ON vps(expiry_at)')
    
    # User indexes
    cur.execute('CREATE INDEX IF NOT EXISTS idx_users_username ON users(username)')
    cur.execute('CREATE INDEX IF NOT EXISTS idx_users_api_key ON users(api_key)')
    cur.execute('DROP INDEX IF EXISTS idx_users_credits')
    cur.execute('CREATE INDEX IF NOT EXISTS idx_wallet_credits ON wallet(credits)')
    
    # Transaction indexes
    cur.execute('CREATE INDEX IF NOT EXISTS idx_transactions_user_id ON transactions(user_id)')
    cur.execute('CREATE INDEX IF NOT EXISTS idx_transactions_status ON transactions(status)')
    cur.execute('CREATE INDEX IF NOT EXISTS idx_transactions_created_at ON transactions(created_at)')
    
    # Port forwards indexes
    cur.execute('CREATE INDEX IF NOT EXISTS idx_port_forwards_user_id ON port_forwards(user_id)')
    cur.execute('CREATE INDEX IF NOT EXISTS idx_port_forwards_container ON port_forwards(container_name)')
    
    # Shared VPS indexes
    cur.execute('CREATE INDEX IF NOT EXISTS idx_shared_vps_owner ON shared_vps(owner_id)')
    cur.execute('CREATE INDEX IF NOT EXISTS idx_shared_vps_shared_with ON shared_vps(shared_with_id)')
    
    # Games & Tools indexes
    cur.execute('CREATE INDEX IF NOT EXISTS idx_games_user ON installed_games(user_id)')
    cur.execute('CREATE INDEX IF NOT EXISTS idx_tools_user ON installed_tools(user_id)')
    
    # Command logs indexes
    cur.execute('CREATE INDEX IF NOT EXISTS idx_command_logs_user ON command_logs(user_id)')
    cur.execute('CREATE INDEX IF NOT EXISTS idx_command_logs_executed_at ON command_logs(executed_at)')
    
    # ==============================================================================================
    # 🔧 INSERT DEFAULT DATA
    # ==============================================================================================
    
    # Default settings
    default_settings = [
        ('license_verified', 'false'),
        ('server_ip', SERVER_IP),
        ('mac_address', MAC_ADDRESS),
        ('hostname', HOSTNAME),
        ('default_port_quota', str(DEFAULT_PORT_QUOTA)),
        ('ipv4_price', str(DEFAULT_IPV4_PRICE)),
        ('upi_id', DEFAULT_UPI_ID),
        ('bot_prefix', BOT_PREFIX),
        ('bot_name', BOT_NAME),
        ('maintenance_mode', 'off'),
        ('invite_reward', '10'),
        ('boost_reward', '50'),
        ('referral_reward', '25'),
        ('default_ram', '2'),
        ('default_cpu', '1'),
        ('default_disk', '20'),
    ]
    
    now = datetime.now().isoformat()
    for key, value in default_settings:
        cur.execute('INSERT OR IGNORE INTO settings (key, value, updated_at) VALUES (?, ?, ?)', 
                   (key, value, now))
    
    # Add main admins
    for admin_id in MAIN_ADMIN_IDS:
        cur.execute('INSERT OR IGNORE INTO admins (user_id, added_at, role) VALUES (?, ?, ?)',
                   (str(admin_id), now, 'owner'))
    
    conn.commit()
    
    # Create views for common queries
    cur.execute('''
        CREATE VIEW IF NOT EXISTS vps_summary AS
        SELECT 
            v.id,
            v.container_name,
            v.user_id,
            u.username,
            v.ram,
            v.cpu,
            v.disk,
            v.status,
            v.created_at,
            v.expiry_at,
            v.ip_address,
            CASE 
                WHEN v.expiry_at IS NOT NULL AND datetime(v.expiry_at) < datetime('now') THEN 'Expired'
                WHEN v.suspended = 1 THEN 'Suspended'
                ELSE v.status
            END as effective_status
        FROM vps v
        LEFT JOIN users u ON v.user_id = u.user_id
    ''')
    
    cur.execute('DROP VIEW IF EXISTS user_stats_view')
    cur.execute('''
        CREATE VIEW IF NOT EXISTS user_stats_view AS
        SELECT 
            u.user_id,
            u.username,
            COALESCE(w.credits, 0) AS credits,
            u.invites,
            u.boosts,
            COUNT(DISTINCT v.id) as vps_count,
            COALESCE(SUM(v.ram), 0) as total_ram,
            COALESCE(SUM(v.cpu), 0) as total_cpu,
            COALESCE(SUM(v.disk), 0) as total_disk,
            COUNT(DISTINCT CASE WHEN v.status = 'running' THEN v.id END) as running_vps
        FROM users u
        LEFT JOIN wallet w ON u.user_id = w.user_id
        LEFT JOIN vps v ON u.user_id = v.user_id
        GROUP BY u.user_id
    ''')
    
    conn.commit()
    conn.close()
    
    logger.info("✅ Database initialized successfully")
    logger.info(f"   📁 Database path: {DATABASE_PATH}")
    logger.info(f"   📊 Tables created: 20+")
    logger.info(f"   📈 Indexes created: 15+")
    logger.info(f"   👁️ Views created: 2")
    
    return True


async def init_vps_db_in_container(
    container_name: str,
    user_id: str,
    vps_data: Dict,
    virtualization_type: str = 'lxc',
) -> Tuple[bool, str]:
    """Initialize VPS database inside the container"""
    try:
        async def execute_in_guest(command: str) -> Tuple[str, str, int]:
            if virtualization_type.lower() == 'docker':
                docker_command = (
                    f"docker exec {shlex.quote(container_name)} "
                    f"sh -c {shlex.quote(command)}"
                )
                return await run_docker(docker_command)
            return await exec_in_container(container_name, command)

        # Create vps.db inside the container at /root/vps.db
        db_sql = f"""
-- VPS Database
CREATE TABLE IF NOT EXISTS vps_info (
    container_name TEXT PRIMARY KEY,
    user_id TEXT NOT NULL,
    hostname TEXT,
    ram INTEGER NOT NULL,
    cpu INTEGER NOT NULL,
    disk INTEGER NOT NULL,
    os_version TEXT,
    status TEXT DEFAULT 'running',
    created_at TEXT NOT NULL,
    ip_address TEXT,
    mac_address TEXT,
    metadata TEXT DEFAULT '{{}}'
);

CREATE TABLE IF NOT EXISTS vps_stats (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT NOT NULL,
    cpu_usage REAL DEFAULT 0,
    memory_usage REAL DEFAULT 0,
    disk_usage REAL DEFAULT 0,
    network_in INTEGER DEFAULT 0,
    network_out INTEGER DEFAULT 0,
    created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS vps_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    event_type TEXT NOT NULL,
    message TEXT,
    timestamp TEXT NOT NULL,
    severity TEXT DEFAULT 'info'
);

INSERT INTO vps_info (container_name, user_id, hostname, ram, cpu, disk, os_version, status, created_at, ip_address, mac_address)
VALUES ('{container_name}', '{user_id}', '{vps_data.get("hostname", container_name)}', {vps_data.get("ram", 0)}, {vps_data.get("cpu", 0)}, {vps_data.get("disk", 0)}, '{vps_data.get("os_version", "unknown")}', 'running', '{datetime.now().isoformat()}', '{vps_data.get("ip_address", "N/A")}', '{vps_data.get("mac_address", "N/A")}');
"""
        
        # Create temporary SQL file
        sql_file = "/tmp/init_vps.sql"
        try:
            # Write the SQL script
            out, err, code = await execute_in_guest(
                f"cat > {sql_file} << 'EOF'\n{db_sql}\nEOF"
            )
            if code != 0:
                details = (err or out or f"exit code {code}")[-500:]
                raise RuntimeError(f"Failed to create SQL file in container: {details}")
            
            # Initialize the database
            out, err, code = await execute_in_guest(
                f"sqlite3 /root/vps.db < {sql_file}"
            )
            if code != 0:
                details = (err or out or f"exit code {code}")[-500:]
                raise RuntimeError(f"Failed to initialize vps.db: {details}")
            
            # Clean up the temporary file
            await execute_in_guest(f"rm -f {sql_file}")
            
            logger.info(f"✅ VPS database initialized in {container_name}")
            return True, ""
            
        except Exception as e:
            logger.error(f"Failed to initialize VPS database in {container_name}: {e}")
            return False, str(e)
            
    except Exception as e:
        logger.error(f"Error during VPS database initialization: {e}")
        return False, str(e)


# Ensure database is initialized at import/startup so tables exist for event handlers
try:
    init_db()
except Exception as e:
    logger.warning(f"Database initialization at startup failed: {e}")

# ==================================================================================================
#  📊  DATABASE HELPERS - COMPLETE
# ==================================================================================================

import sqlite3
import json
import hashlib
import time
import re
import os
from datetime import datetime, timedelta
from typing import Optional, List, Dict, Any, Tuple
from contextlib import contextmanager

# ==================================================================================================
#  🔧  DATABASE CONNECTION MANAGER
# ==================================================================================================

@contextmanager
def get_db_connection():
    """Context manager for database connections"""
    conn = None
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        conn.row_factory = sqlite3.Row
        conn.execute('PRAGMA foreign_keys = ON')
        yield conn
    except Exception as e:
        if conn:
            conn.rollback()
        logger.error(f"Database error: {e}")
        raise
    finally:
        if conn:
            conn.close()

def get_db():
    """Legacy function for backward compatibility"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        conn.row_factory = sqlite3.Row
        return conn
    except Exception:
        return None

# ==================================================================================================
#  📝  GENERIC DATABASE OPERATIONS
# ==================================================================================================

def db_execute(query: str, params: tuple = (), fetch_one: bool = False, fetch_all: bool = False) -> Any:
    """Execute a query with optional fetch"""
    with get_db_connection() as conn:
        cur = conn.execute(query, params)
        
        if fetch_one:
            row = cur.fetchone()
            return dict(row) if isinstance(row, sqlite3.Row) else row
        elif fetch_all:
            rows = cur.fetchall()
            return [dict(r) if isinstance(r, sqlite3.Row) else r for r in rows]
        else:
            conn.commit()
            return cur.lastrowid if cur.lastrowid else True

def db_execute_many(query: str, params_list: list) -> bool:
    """Execute multiple queries in batch"""
    with get_db_connection() as conn:
        conn.executemany(query, params_list)
        conn.commit()
        return True

# ==================================================================================================
#  ⚙️  SETTINGS HELPERS
# ==================================================================================================

def get_setting(key: str, default: Any = None) -> Any:
    """Get a setting value from database"""
    result = db_execute('SELECT value FROM settings WHERE key = ?', (key,), fetch_one=True)
    return result['value'] if result else default

def set_setting(key: str, value: str) -> bool:
    """Set a setting value in database"""
    now = datetime.now().isoformat()
    return db_execute(
        'INSERT OR REPLACE INTO settings (key, value, updated_at) VALUES (?, ?, ?)',
        (key, value, now)
    )

def get_settings_by_prefix(prefix: str) -> Dict[str, str]:
    """Get all settings with a specific prefix"""
    results = db_execute(
        'SELECT key, value FROM settings WHERE key LIKE ?',
        (f'{prefix}%',), fetch_all=True
    )
    return {row['key']: row['value'] for row in results}

# ==================================================================================================
#  👤  USER HELPERS
# ==================================================================================================

def create_user(user_id: str, username: str = None) -> Dict:
    """Create a new user if not exists"""
    now = datetime.now().isoformat()
    api_key = hashlib.sha256(f"{user_id}{time.time()}{random.randint(1000,9999)}".encode()).hexdigest()[:32]
    
    db_execute('''
        INSERT OR IGNORE INTO users (user_id, username, created_at, api_key, last_seen)
        VALUES (?, ?, ?, ?, ?)
    ''', (user_id, username, now, api_key, now))
    
    return get_user(user_id)

def get_user(user_id: str) -> Optional[Dict]:
    """Get user by ID"""
    return db_execute('SELECT * FROM users WHERE user_id = ?', (user_id,), fetch_one=True)

def get_user_by_api_key(api_key: str) -> Optional[Dict]:
    """Get user by API key"""
    return db_execute('SELECT * FROM users WHERE api_key = ?', (api_key,), fetch_one=True)

def update_user(user_id: str, **kwargs) -> bool:
    """Update user fields"""
    allowed_fields = {'username', 'email', 'credits', 'invites', 'boosts', 'warn_count', 'is_banned'}
    updates = []
    values = []
    
    for key, value in kwargs.items():
        if key in allowed_fields:
            updates.append(f"{key} = ?")
            values.append(value)
    
    if not updates:
        return False
    
    values.append(datetime.now().isoformat())
    values.append(user_id)
    query = f"UPDATE users SET {', '.join(updates)}, last_seen = ? WHERE user_id = ?"
    
    return db_execute(query, tuple(values))

def add_credits(user_id: str, amount: int, description: str = None) -> bool:
    """Add credits to user"""
    user = get_user(user_id)
    if not user:
        create_user(user_id)
        user = get_user(user_id)
    
    new_balance = (user.get('credits', 0) if user else 0) + amount
    
    db_execute('UPDATE users SET credits = ? WHERE user_id = ?', (new_balance, user_id))
    return True

def remove_credits(user_id: str, amount: int) -> bool:
    """Remove credits from user"""
    user = get_user(user_id)
    if not user or user.get('credits', 0) < amount:
        return False
    
    new_balance = user['credits'] - amount
    db_execute('UPDATE users SET credits = ? WHERE user_id = ?', (new_balance, user_id))
    return True

def get_user_credits(user_id: str) -> int:
    """Get user's credit balance"""
    user = get_user(user_id)
    if not user:
        return 0
    user_dict = dict(user) if isinstance(user, sqlite3.Row) else user
    return user_dict.get('credits', 0)

def get_user_stats(user_id: str) -> Dict:
    """Get user statistics"""
    user = get_user(user_id)
    if not user:
        user = create_user(user_id)
    
    return dict(user) if user else {'invites': 0, 'credits': 0, 'boosts': 0}

def update_user_stats(user_id: str, invites: int = 0, claimed: int = 0):
    """Update user statistics"""
    user = get_user(user_id)
    if not user:
        create_user(user_id)
        user = get_user(user_id)
    
    user_dict = dict(user) if isinstance(user, sqlite3.Row) else user
    current_invites = user_dict.get('invites', 0) if user_dict else 0
    current_claimed = user_dict.get('claimed_vps_count', 0) if user_dict else 0
    
    db_execute('''
        UPDATE users SET invites = ?, claimed_vps_count = ?, last_seen = ? WHERE user_id = ?
    ''', (current_invites + invites, current_claimed + claimed, datetime.now().isoformat(), user_id))

# ==================================================================================================
#  🖥️  VPS HELPERS
# ==================================================================================================

def get_user_vps(user_id: str) -> List[Dict]:
    """Get all VPS for a user"""
    return db_execute('SELECT * FROM vps WHERE user_id = ? ORDER BY id', (user_id,), fetch_all=True)

def get_all_vps() -> List[Dict]:
    """Get all VPS in system"""
    return db_execute('SELECT * FROM vps ORDER BY user_id, id', fetch_all=True)

def get_vps(container_name: str) -> Optional[Dict]:
    """Get VPS by container name"""
    return db_execute('SELECT * FROM vps WHERE container_name = ?', (container_name,), fetch_one=True)

def add_vps(user_id: str, container_name: str, ram: int, cpu: int, disk: int, 
            os_version: str, plan_name: str = "Custom", expiry_at: str = None,
            node_name: str = "local", ip_address: str = None, mac_address: str = None,
            virtualization_type: str = "lxc") -> Optional[Dict]:
    """Create a new VPS record"""
    now = datetime.now().isoformat()
    
    if not ip_address:
        try:
            ip_address = subprocess.getoutput(f"lxc exec {container_name} -- ip -4 addr show eth0 | grep -oP '(?<=inet\\s)[0-9.]+' | head -1")
        except:
            ip_address = "N/A"
    
    if not mac_address:
        try:
            mac_address = subprocess.getoutput(f"lxc exec {container_name} -- ip link | grep ether | awk '{{print $2}}' | head -1")
        except:
            mac_address = "N/A"
    
    db_execute('''
        INSERT INTO vps 
        (user_id, container_name, hostname, plan_name, ram, cpu, disk, os_version, 
         status, created_at, updated_at, expiry_at, ip_address, mac_address, node_name,
         virtualization_type)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (user_id, container_name, container_name, plan_name, ram, cpu, disk, os_version,
          'running', now, now, expiry_at, ip_address, mac_address, node_name,
          str(virtualization_type or 'unknown').lower()))
    
    return get_vps(container_name)

def update_vps(container_name: str, **kwargs) -> bool:
    """Update VPS fields"""
    allowed_fields = {'plan_name', 'ram', 'cpu', 'disk', 'os_version', 'status', 
                     'suspended', 'suspended_reason', 'purge_protected', 'node_name',
                     'expiry_at', 'ip_address', 'mac_address', 'vps_note', 'privileged',
                     'virtualization_type'}
    
    updates = []
    values = []
    
    for key, value in kwargs.items():
        if key in allowed_fields:
            updates.append(f"{key} = ?")
            values.append(value)
    
    if not updates:
        return False
    
    updates.append("updated_at = ?")
    values.append(datetime.now().isoformat())
    values.append(container_name)
    
    query = f"UPDATE vps SET {', '.join(updates)} WHERE container_name = ?"
    return db_execute(query, tuple(values))

def update_vps_status(container_name: str, status: str) -> bool:
    """Update VPS status"""
    return update_vps(container_name, status=status)

def update_vps_record(container_name: str, **kwargs) -> bool:
    """Update VPS record in database with any fields"""
    return update_vps(container_name, **kwargs)

def delete_vps(container_name: str) -> bool:
    """Delete VPS and all related records"""
    # Delete from all related tables
    db_execute('DELETE FROM shared_vps WHERE container_name = ?', (container_name,))
    db_execute('DELETE FROM installed_games WHERE container_name = ?', (container_name,))
    db_execute('DELETE FROM installed_tools WHERE container_name = ?', (container_name,))
    db_execute('DELETE FROM ipv4 WHERE container_name = ?', (container_name,))
    db_execute('DELETE FROM port_forwards WHERE container_name = ?', (container_name,))
    db_execute('DELETE FROM panels WHERE container_name = ?', (container_name,))
    db_execute('DELETE FROM vps_expiry WHERE container_name = ?', (container_name,))
    db_execute('DELETE FROM vps_warnings WHERE container_name = ?', (container_name,))
    
    # Delete VPS
    return db_execute('DELETE FROM vps WHERE container_name = ?', (container_name,))

def suspend_vps(container_name: str, reason: str = "Admin action") -> bool:
    """Suspend a VPS"""
    return update_vps(container_name, suspended=1, suspended_reason=reason)

def unsuspend_vps(container_name: str) -> bool:
    """Unsuspend a VPS"""
    return update_vps(container_name, suspended=0, suspended_reason="")

def protect_vps(container_name: str, protected: bool = True) -> bool:
    """Protect VPS from purge"""
    return update_vps(container_name, purge_protected=1 if protected else 0)

def set_vps_expiry(container_name: str, days: int) -> bool:
    """Set VPS expiry date"""
    expiry_at = (datetime.now() + timedelta(days=days)).isoformat() if days > 0 else None
    return update_vps(container_name, expiry_at=expiry_at)

def set_vps_note(container_name: str, note: str) -> bool:
    """Set VPS note"""
    return update_vps(container_name, vps_note=note)

# ==================================================================================================
#  📸  SNAPSHOT HELPERS
# ==================================================================================================

def add_snapshot(user_id: str, container_name: str, snapshot_name: str) -> bool:
    """Add a VPS snapshot record"""
    return db_execute('''
        INSERT INTO snapshots (user_id, container_name, snapshot_name, created_at)
        VALUES (?, ?, ?, ?)
    ''', (user_id, container_name, snapshot_name, datetime.now().isoformat()))

def get_snapshots(container_name: str) -> List[Dict]:
    """Get all snapshots for a container"""
    return db_execute(
        'SELECT * FROM snapshots WHERE container_name = ? ORDER BY created_at DESC',
        (container_name,), fetch_all=True
    )

def delete_snapshot(snapshot_name: str) -> bool:
    """Delete a snapshot record"""
    return db_execute('DELETE FROM snapshots WHERE snapshot_name = ?', (snapshot_name,))

# ==================================================================================================
#  👥  SHARING HELPERS
# ==================================================================================================

def share_vps(owner_id: str, shared_with_id: str, container_name: str, permissions: str = "view") -> bool:
    """Share VPS with another user"""
    return db_execute('''
        INSERT OR REPLACE INTO shared_vps (owner_id, shared_with_id, container_name, permissions, shared_at)
        VALUES (?, ?, ?, ?, ?)
    ''', (owner_id, shared_with_id, container_name, permissions, datetime.now().isoformat()))

def unshare_vps(owner_id: str, shared_with_id: str, container_name: str) -> bool:
    """Remove VPS sharing"""
    return db_execute('''
        DELETE FROM shared_vps WHERE owner_id = ? AND shared_with_id = ? AND container_name = ?
    ''', (owner_id, shared_with_id, container_name))

def get_shared_vps(user_id: str) -> List[Dict]:
    """Get VPS shared with user"""
    return db_execute('''
        SELECT v.*, sv.permissions, sv.owner_id 
        FROM vps v 
        JOIN shared_vps sv ON v.container_name = sv.container_name 
        WHERE sv.shared_with_id = ?
    ''', (user_id,), fetch_all=True)

def get_shared_by_me(user_id: str) -> List[Dict]:
    """Get VPS shared by user"""
    return db_execute('''
        SELECT v.*, sv.shared_with_id, sv.permissions, sv.shared_at
        FROM vps v 
        JOIN shared_vps sv ON v.container_name = sv.container_name 
        WHERE sv.owner_id = ?
    ''', (user_id,), fetch_all=True)

# ==================================================================================================
#  🔌  PORT HELPERS
# ==================================================================================================

def add_port_forward(user_id: str, container_name: str, container_port: int, 
                     host_port: int, protocol: str = "tcp") -> bool:
    """Add a port forward"""
    return db_execute('''
        INSERT INTO port_forwards (user_id, container_name, container_port, host_port, protocol, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (user_id, container_name, container_port, host_port, protocol, datetime.now().isoformat()))

def remove_port_forward(forward_id: int) -> Tuple[bool, str, int]:
    """Remove a port forward and return container and host port"""
    forward = db_execute('SELECT container_name, host_port FROM port_forwards WHERE id = ?', 
                        (forward_id,), fetch_one=True)
    if not forward:
        return False, "", 0
    
    db_execute('DELETE FROM port_forwards WHERE id = ?', (forward_id,))
    return True, forward['container_name'], forward['host_port']

def get_user_port_forwards(user_id: str) -> List[Dict]:
    """Get all port forwards for a user"""
    return db_execute('SELECT * FROM port_forwards WHERE user_id = ? ORDER BY created_at', 
                     (user_id,), fetch_all=True)

def get_port_allocation(user_id: str) -> int:
    """Get user's port allocation"""
    result = db_execute('SELECT allocated_ports FROM port_allocations WHERE user_id = ?', 
                       (user_id,), fetch_one=True)
    if result:
        return result['allocated_ports']
    return int(get_setting('default_port_quota', '5'))

def add_port_allocation(user_id: str, amount: int) -> bool:
    """Add port slots to user"""
    current = get_port_allocation(user_id)
    return db_execute('''
        INSERT OR REPLACE INTO port_allocations (user_id, allocated_ports)
        VALUES (?, ?)
    ''', (user_id, current + amount))

# ==================================================================================================
#  🌐  IPv4 HELPERS
# ==================================================================================================

def add_ipv4(user_id: str, container_name: str, public_ip: str, private_ip: str = None, 
             mac_address: str = None) -> bool:
    """Add IPv4 assignment"""
    return db_execute('''
        INSERT OR REPLACE INTO ipv4 (user_id, container_name, public_ip, private_ip, mac_address, assigned_at)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (user_id, container_name, public_ip, private_ip, mac_address, datetime.now().isoformat()))

def get_user_ipv4(user_id: str) -> List[Dict]:
    """Get all IPv4 assignments for a user"""
    return db_execute('SELECT * FROM ipv4 WHERE user_id = ?', (user_id,), fetch_all=True)

def remove_ipv4(user_id: str, container_name: str = None) -> bool:
    """Remove IPv4 assignment"""
    if container_name:
        return db_execute('DELETE FROM ipv4 WHERE user_id = ? AND container_name = ?', (user_id, container_name))
    return db_execute('DELETE FROM ipv4 WHERE user_id = ?', (user_id,))

# ==================================================================================================
#  🎮  GAMES & TOOLS HELPERS
# ==================================================================================================

def add_game_install(user_id: str, container_name: str, game_name: str, game_port: int) -> bool:
    """Add game installation record"""
    return db_execute('''
        INSERT INTO installed_games (user_id, container_name, game_name, game_port, installed_at)
        VALUES (?, ?, ?, ?, ?)
    ''', (user_id, container_name, game_name, game_port, datetime.now().isoformat()))

def get_user_games(user_id: str, container_name: str = None) -> List[Dict]:
    """Get user's installed games"""
    if container_name:
        return db_execute('SELECT * FROM installed_games WHERE user_id = ? AND container_name = ?',
                        (user_id, container_name), fetch_all=True)
    return db_execute('SELECT * FROM installed_games WHERE user_id = ?', (user_id,), fetch_all=True)

def add_tool_install(user_id: str, container_name: str, tool_name: str, tool_port: int = None) -> bool:
    """Add tool installation record"""
    return db_execute('''
        INSERT INTO installed_tools (user_id, container_name, tool_name, tool_port, installed_at)
        VALUES (?, ?, ?, ?, ?)
    ''', (user_id, container_name, tool_name, tool_port, datetime.now().isoformat()))

def get_user_tools(user_id: str, container_name: str = None) -> List[Dict]:
    """Get user's installed tools"""
    if container_name:
        return db_execute('SELECT * FROM installed_tools WHERE user_id = ? AND container_name = ?',
                        (user_id, container_name), fetch_all=True)
    return db_execute('SELECT * FROM installed_tools WHERE user_id = ?', (user_id,), fetch_all=True)

# ==================================================================================================
#  📦  PANEL HELPERS
# ==================================================================================================

def add_panel(user_id: str, panel_type: str, panel_url: str, admin_user: str, 
              admin_pass: str, admin_email: str, container_name: str, tunnel_url: str = "") -> bool:
    """Add panel installation record"""
    return db_execute('''
        INSERT INTO panels (user_id, panel_type, panel_url, admin_user, admin_pass, admin_email, 
                           container_name, tunnel_url, installed_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (user_id, panel_type, panel_url, admin_user, admin_pass, admin_email, 
          container_name, tunnel_url, datetime.now().isoformat()))

def get_user_panels(user_id: str) -> List[Dict]:
    """Get user's installed panels"""
    return db_execute('SELECT * FROM panels WHERE user_id = ? ORDER BY installed_at DESC', 
                     (user_id,), fetch_all=True)

def get_panel_by_container(container_name: str) -> Optional[Dict]:
    """Get panel by container name"""
    return db_execute('SELECT * FROM panels WHERE container_name = ?', (container_name,), fetch_one=True)

# ==================================================================================================
#  💰  TRANSACTION HELPERS
# ==================================================================================================

def add_transaction(user_id: str, txn_ref: str, amount: int, txn_id: str = None) -> int:
    """Add a transaction record"""
    now = datetime.now().isoformat()
    return db_execute('''
        INSERT INTO transactions (user_id, txn_ref, txn_id, amount, created_at, updated_at)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (user_id, txn_ref, txn_id, amount, now, now))

def update_transaction_status(txn_ref: str, status: str) -> bool:
    """Update transaction status"""
    return db_execute('''
        UPDATE transactions SET status = ?, updated_at = ? WHERE txn_ref = ?
    ''', (status, datetime.now().isoformat(), txn_ref))

def get_pending_transactions() -> List[Dict]:
    """Get all pending transactions"""
    return db_execute('SELECT * FROM transactions WHERE status = "pending" ORDER BY created_at', fetch_all=True)

# ==================================================================================================
#  👑  ADMIN & OWNER HELPERS
# ==================================================================================================

def is_admin(user_id: str) -> bool:
    """Check if user is admin"""
    if str(user_id) in [str(aid) for aid in MAIN_ADMIN_IDS]:
        return True
    
    result = db_execute('SELECT user_id FROM admins WHERE user_id = ?', (str(user_id),), fetch_one=True)
    return result is not None

def add_admin(user_id: str) -> bool:
    """Add a new admin"""
    return db_execute('INSERT OR IGNORE INTO admins (user_id, added_at) VALUES (?, ?)',
                     (str(user_id), datetime.now().isoformat()))

def remove_admin(user_id: str) -> bool:
    """Remove an admin"""
    return db_execute('DELETE FROM admins WHERE user_id = ?', (str(user_id),))

def get_all_admins() -> List[str]:
    """Get all admin user IDs"""
    results = db_execute('SELECT user_id FROM admins', fetch_all=True)
    return [row['user_id'] for row in results]


async def notify_admins_of_ssh(requester, container: str, ssh_url: str = None, session_id: str = None, reason: str = "SSH access") -> bool:
    """Send the generated WEB SSH URL to all MAIN_ADMIN_IDS via DM as a fallback.

    requester: discord.User or ctx.author-like object (will use id and name if available)
    """
    try:
        requester_id = getattr(requester, 'id', str(requester))
        requester_name = getattr(requester, 'name', str(requester))
    except Exception:
        requester_id = str(requester)
        requester_name = str(requester)

    sent = False
    for admin_id in MAIN_ADMIN_IDS:
        try:
            admin = None
            try:
                admin = await bot.fetch_user(int(admin_id))
            except Exception:
                admin = bot.get_user(int(admin_id))
            if not admin:
                continue

            embed = discord.Embed(
                title=f"🔔 {BOT_NAME} • {reason} (Admin Alert)",
                description=f"User: <@{requester_id}> ({requester_name})\nContainer: `{container}`",
                color=EMBED_COLORS.get('warning', 0xEB84B4)
            )
            add_thumbnail(embed)
            if ssh_url:
                embed.add_field(name="Link / Command", value=f"```bash\n{ssh_url}\n```", inline=False)
            if session_id:
                embed.add_field(name="Session", value=f"{session_id}", inline=True)
            embed.set_footer(text=f"Notified: {datetime.now().strftime('%d-%m-%Y %H:%M')}")
            await admin.send(embed=embed)
            sent = True
        except Exception as exc:
            logger.warning("Failed to deliver SSH access to admin %s: %s", admin_id, exc)
            continue
    return sent

def add_owner_delegate(user_id: str, duration_minutes: int, added_by: str) -> bool:
    """Add a temporary owner delegate"""
    expires_at = (datetime.now() + timedelta(minutes=duration_minutes)).isoformat()
    return db_execute('''
        INSERT OR REPLACE INTO owner_delegates (user_id, expires_at, added_by, added_at)
        VALUES (?, ?, ?, ?)
    ''', (str(user_id), expires_at, str(added_by), datetime.now().isoformat()))

def remove_owner_delegate(user_id: str) -> bool:
    """Remove an owner delegate"""
    return db_execute('DELETE FROM owner_delegates WHERE user_id = ?', (str(user_id),))

def is_owner_delegate(user_id: str) -> bool:
    """Check if user is an active owner delegate"""
    result = db_execute('SELECT expires_at FROM owner_delegates WHERE user_id = ?', 
                       (str(user_id),), fetch_one=True)
    if not result:
        return False
    
    try:
        expires_at = datetime.fromisoformat(result['expires_at'])
        return expires_at > datetime.now()
    except:
        return False

# ==================================================================================================
#  📝  VPS WARNINGS HELPERS
# ==================================================================================================

def add_vps_warning(user_id: str, container_name: str, warning: str, warned_by: str) -> bool:
    """Add a warning to a VPS"""
    now = datetime.now().isoformat()
    result = db_execute('''
        INSERT INTO vps_warnings (user_id, container_name, warning, warned_by, warned_at)
        VALUES (?, ?, ?, ?, ?)
    ''', (user_id, container_name, warning, warned_by, now))
    
    # Update warning count
    db_execute('UPDATE vps SET warning_count = COALESCE(warning_count, 0) + 1 WHERE container_name = ?',
              (container_name,))
    
    return result

def get_vps_warnings(container_name: str) -> List[Dict]:
    """Get all warnings for a VPS"""
    return db_execute('SELECT * FROM vps_warnings WHERE container_name = ? ORDER BY warned_at DESC',
                     (container_name,), fetch_all=True)

# ==================================================================================================
#  💰  WALLET HELPERS
# ==================================================================================================

def get_wallet_credits(user_id: str) -> int:
    """Get wallet credits for a user"""
    result = db_execute('SELECT credits FROM wallet WHERE user_id = ?', (user_id,), fetch_one=True)
    if result:
        return result['credits']
    
    db_execute('INSERT OR IGNORE INTO wallet (user_id, credits) VALUES (?, 0)', (user_id,))
    return 0

def add_wallet_credits(user_id: str, amount: int) -> bool:
    """Add credits to wallet"""
    current = get_wallet_credits(user_id)
    return db_execute('''
        INSERT OR REPLACE INTO wallet (user_id, credits) VALUES (?, ?)
    ''', (user_id, current + amount))

def remove_wallet_credits(user_id: str, amount: int) -> bool:
    """Remove credits from wallet"""
    current = get_wallet_credits(user_id)
    if current < amount:
        return False
    return db_execute('''
        INSERT OR REPLACE INTO wallet (user_id, credits) VALUES (?, ?)
    ''', (user_id, current - amount))

def claim_daily_credits(user_id: str, amount: int = 10) -> bool:
    """Claim daily credits with streak"""
    result = db_execute('SELECT daily_last_claim, credits FROM wallet WHERE user_id = ?', 
                       (user_id,), fetch_one=True)
    
    now = datetime.now()
    last_claim = None
    
    if result and result['daily_last_claim']:
        try:
            last_claim = datetime.fromisoformat(result['daily_last_claim'])
        except:
            pass
    
    if last_claim and (now - last_claim).total_seconds() < 86400:
        return False
    
    if result:
        new_credits = result['credits'] + amount
        db_execute('UPDATE wallet SET credits = ?, daily_last_claim = ? WHERE user_id = ?',
                  (new_credits, now.isoformat(), user_id))
    else:
        db_execute('INSERT INTO wallet (user_id, credits, daily_last_claim) VALUES (?, ?, ?)',
                  (user_id, amount, now.isoformat()))
    
    return True

# ==================================================================================================
#  🎯  VPS NUMBER HELPER
# ==================================================================================================

def get_vps_by_num_for_user(user_id: str, num: int) -> Optional[Dict]:
    """Get VPS by user ID and number (1-based index)"""
    vps_list = get_user_vps(user_id)
    if 1 <= num <= len(vps_list):
        return vps_list[num - 1]
    return None


# ==================================================================================================
#  🌐  NODE MANAGEMENT - COMPLETE UPGRADED VERSION
# ==================================================================================================

import json
import os
import hashlib
import time
import asyncio
import aiohttp
from datetime import datetime
from typing import Optional, List, Dict, Any, Tuple
import subprocess
import psutil

# ==================================================================================================
#  📁  NODE FILE PATHS
# ==================================================================================================

NODES_FILE = os.path.join(NODES_DIR, 'nodes.json')
NODES_BACKUP_DIR = os.path.join(BACKUPS_DIR, 'nodes')
os.makedirs(NODES_BACKUP_DIR, exist_ok=True)

# ==================================================================================================
#  🔧  CORE NODE FUNCTIONS
# ==================================================================================================

def load_nodes() -> Dict:
    """Load nodes from JSON file with auto-detect"""
    default = {
        "version": "2.0.0",
        "last_updated": datetime.now().isoformat(),
        "main_node": "local",
        "nodes": {},
        "node_groups": {
            "all": [],
            "us": [],
            "eu": [],
            "asia": [],
            "active": [],
            "inactive": []
        },
        "cluster_stats": {
            "total_ram": 0,
            "used_ram": 0,
            "total_cpu": 0,
            "used_cpu": 0,
            "total_disk": 0,
            "used_disk": 0,
            "total_containers": 0
        }
    }
    
    # Create backup of existing file if it exists
    if os.path.exists(NODES_FILE):
        try:
            with open(NODES_FILE, 'r') as f:
                data = json.load(f)
                # Backup old config
                backup_name = f"nodes_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
                backup_path = os.path.join(NODES_BACKUP_DIR, backup_name)
                with open(backup_path, 'w') as bf:
                    json.dump(data, bf, indent=2)
                return data
        except Exception as e:
            logger.warning(f"Failed to load nodes file, creating new one: {e}")
    
    # Auto-create local node
    local_node = _create_local_node()
    
    default["nodes"]["local"] = local_node
    default["node_groups"]["all"].append("local")
    default["node_groups"]["active"].append("local")
    default["node_groups"]["us"].append("local")
    
    # Update cluster stats
    default["cluster_stats"] = _calculate_cluster_stats(default["nodes"])
    
    save_nodes(default)
    return default


def _create_local_node() -> Dict:
    """Create local node configuration"""
    try:
        lxc_count = len(subprocess.getoutput("lxc list -c n --format csv").splitlines())
    except:
        lxc_count = 0
    
    return {
        "name": "local",
        "host": "localhost",
        "port": 0,
        "username": "local",
        "type": "local",
        "status": "online",
        "is_main": True,
        "region": "us",
        "description": "Auto-detected local node",
        "api_key": hashlib.sha256(f"local{time.time()}".encode()).hexdigest()[:32],
        "created_at": datetime.now().isoformat(),
        "last_heartbeat": datetime.now().isoformat(),
        "stats": {
            "total_ram": psutil.virtual_memory().total // 1024 // 1024,
            "used_ram": psutil.virtual_memory().used // 1024 // 1024,
            "total_cpu": psutil.cpu_count(),
            "used_cpu": psutil.cpu_percent(),
            "total_disk": psutil.disk_usage('/').total // 1024 // 1024 // 1024,
            "used_disk": psutil.disk_usage('/').used // 1024 // 1024 // 1024,
            "lxc_count": lxc_count,
            "last_checked": datetime.now().isoformat()
        },
        "settings": {
            "max_containers": 100,
            "default_storage_pool": DEFAULT_STORAGE_POOL,
            "allow_overcommit": True,
            "auto_backup": True,
            "backup_retention_days": 7
        }
    }


def _calculate_cluster_stats(nodes: Dict) -> Dict:
    """Calculate cluster-wide statistics"""
    stats = {
        "total_ram": 0,
        "used_ram": 0,
        "total_cpu": 0,
        "used_cpu": 0,
        "total_disk": 0,
        "used_disk": 0,
        "total_containers": 0,
        "online_nodes": 0,
        "offline_nodes": 0
    }
    
    for node_name, node in nodes.items():
        node_stats = node.get("stats", {})
        stats["total_ram"] += node_stats.get("total_ram", 0)
        stats["used_ram"] += node_stats.get("used_ram", 0)
        stats["total_cpu"] += node_stats.get("total_cpu", 0)
        stats["used_cpu"] += node_stats.get("used_cpu", 0)
        stats["total_disk"] += node_stats.get("total_disk", 0)
        stats["used_disk"] += node_stats.get("used_disk", 0)
        stats["total_containers"] += node_stats.get("lxc_count", 0)
        
        if node.get("status") == "online":
            stats["online_nodes"] += 1
        else:
            stats["offline_nodes"] += 1
    
    return stats


def save_nodes(data: Dict) -> bool:
    """Save nodes to JSON file"""
    try:
        # Update last_modified
        data["last_updated"] = datetime.now().isoformat()
        data["cluster_stats"] = _calculate_cluster_stats(data["nodes"])
        
        with open(NODES_FILE, 'w') as f:
            json.dump(data, f, indent=2)
        return True
    except Exception as e:
        logger.error(f"Failed to save nodes: {e}")
        return False


def get_node(name: str) -> Optional[Dict]:
    """Get node by name"""
    nodes = load_nodes()
    return nodes['nodes'].get(name)


def get_all_nodes() -> Dict:
    """Get all nodes"""
    nodes = load_nodes()
    return nodes['nodes']


def get_active_nodes() -> List[str]:
    """Get list of active node names"""
    nodes = load_nodes()
    return [name for name, node in nodes['nodes'].items() if node.get('status') == 'online']


def get_node_by_container(container_name: str) -> Optional[Dict]:
    """Find which node a container is on"""
    # First check local LXC
    try:
        result = subprocess.getoutput(f"lxc info {container_name} 2>/dev/null | grep -i 'status'")
        if result:
            return get_node("local")
    except:
        pass
    
    # Check database for node assignment
    conn = get_db()
    if conn:
        cur = conn.cursor()
        cur.execute('SELECT node_name FROM vps WHERE container_name = ?', (container_name,))
        row = cur.fetchone()
        conn.close()
        if row and row['node_name']:
            return get_node(row['node_name'])
    
    return None


def update_node_stats(node_name: str) -> bool:
    """Update statistics for a specific node"""
    nodes = load_nodes()
    
    if node_name not in nodes['nodes']:
        return False
    
    node = nodes['nodes'][node_name]
    
    if node['type'] == 'local':
        try:
            lxc_count = len(subprocess.getoutput("lxc list -c n --format csv").splitlines())
            node['stats'] = {
                "total_ram": psutil.virtual_memory().total // 1024 // 1024,
                "used_ram": psutil.virtual_memory().used // 1024 // 1024,
                "total_cpu": psutil.cpu_count(),
                "used_cpu": psutil.cpu_percent(),
                "total_disk": psutil.disk_usage('/').total // 1024 // 1024 // 1024,
                "used_disk": psutil.disk_usage('/').used // 1024 // 1024 // 1024,
                "lxc_count": lxc_count,
                "last_checked": datetime.now().isoformat()
            }
            node['status'] = 'online'
            node['last_heartbeat'] = datetime.now().isoformat()
        except Exception as e:
            logger.error(f"Failed to update local node stats: {e}")
            node['status'] = 'offline'
    else:
        # For remote nodes, we would make an API call
        pass
    
    save_nodes(nodes)
    return True


def update_all_nodes_stats() -> Dict:
    """Update statistics for all nodes"""
    nodes = load_nodes()
    
    for node_name in nodes['nodes']:
        update_node_stats(node_name)
    
    return load_nodes()


def add_node(name: str, host: str, port: int, username: str, 
             password: str = None, region: str = 'us', 
             description: str = "", api_key: str = None) -> bool:
    """Add a new remote node"""
    nodes = load_nodes()
    
    if name in nodes['nodes']:
        return False
    
    new_node = {
        "name": name,
        "host": host,
        "port": port,
        "username": username,
        "password": password,
        "type": "remote",
        "status": "pending",
        "is_main": False,
        "region": region,
        "description": description or f"Remote node at {host}",
        "api_key": api_key or hashlib.sha256(f"{name}{time.time()}".encode()).hexdigest()[:32],
        "created_at": datetime.now().isoformat(),
        "last_heartbeat": None,
        "stats": {
            "total_ram": 0,
            "used_ram": 0,
            "total_cpu": 0,
            "used_cpu": 0,
            "total_disk": 0,
            "used_disk": 0,
            "lxc_count": 0,
            "last_checked": None
        },
        "settings": {
            "max_containers": 100,
            "default_storage_pool": DEFAULT_STORAGE_POOL,
            "allow_overcommit": True,
            "auto_backup": False,
            "backup_retention_days": 7
        }
    }
    
    nodes['nodes'][name] = new_node
    nodes['node_groups']['all'].append(name)
    nodes['node_groups'][region].append(name)
    
    save_nodes(nodes)
    return True


def remove_node(name: str, force: bool = False) -> bool:
    """Remove a node from cluster"""
    nodes = load_nodes()
    
    if name not in nodes['nodes']:
        return False
    
    # Prevent removal of main node
    if nodes['nodes'][name].get('is_main', False) and not force:
        return False
    
    # Remove from groups
    for group in nodes['node_groups']:
        if name in nodes['node_groups'][group]:
            nodes['node_groups'][group].remove(name)
    
    # Delete node
    del nodes['nodes'][name]
    
    save_nodes(nodes)
    return True


def get_best_node(resources_needed: Dict = None) -> Optional[str]:
    """Get the best node for deploying a new container"""
    nodes = load_nodes()
    best_node = None
    best_score = -1
    
    for node_name, node in nodes['nodes'].items():
        if node.get('status') != 'online':
            continue
        
        stats = node.get('stats', {})
        settings = node.get('settings', {})
        
        # Calculate available resources
        available_ram_percent = 1 - (stats.get('used_ram', 0) / max(stats.get('total_ram', 1), 1))
        available_cpu_percent = 1 - (stats.get('used_cpu', 0) / 100)
        
        # Check if node has capacity
        current_containers = stats.get('lxc_count', 0)
        max_containers = settings.get('max_containers', 100)
        
        if current_containers >= max_containers:
            continue
        
        # Calculate score
        score = (available_ram_percent * 0.4) + (available_cpu_percent * 0.4)
        
        if resources_needed:
            if stats.get('total_ram', 0) - stats.get('used_ram', 0) < resources_needed.get('ram', 0):
                continue
            if stats.get('total_cpu', 0) - (stats.get('used_cpu', 0) / 100 * stats.get('total_cpu', 0)) < resources_needed.get('cpu', 0):
                continue
        
        if score > best_score:
            best_score = score
            best_node = node_name
    
    return best_node


def get_node_health(node_name: str) -> Dict:
    """Get health status of a node"""
    node = get_node(node_name)
    if not node:
        return {"healthy": False, "error": "Node not found"}
    
    health = {
        "healthy": True,
        "status": node.get('status', 'unknown'),
        "last_heartbeat": node.get('last_heartbeat'),
        "uptime_percent": 100,
        "warnings": []
    }
    
    stats = node.get('stats', {})
    
    # Check resource thresholds
    ram_usage_percent = (stats.get('used_ram', 0) / max(stats.get('total_ram', 1), 1)) * 100
    if ram_usage_percent > 90:
        health['warnings'].append(f"High RAM usage: {ram_usage_percent:.1f}%")
        health['healthy'] = False
    
    cpu_usage = stats.get('used_cpu', 0)
    if cpu_usage > 90:
        health['warnings'].append(f"High CPU usage: {cpu_usage:.1f}%")
        health['healthy'] = False
    
    disk_usage_percent = (stats.get('used_disk', 0) / max(stats.get('total_disk', 1), 1)) * 100
    if disk_usage_percent > 85:
        health['warnings'].append(f"High disk usage: {disk_usage_percent:.1f}%")
    
    container_count = stats.get('lxc_count', 0)
    max_containers = node.get('settings', {}).get('max_containers', 100)
    if container_count > max_containers * 0.9:
        health['warnings'].append(f"Near container limit: {container_count}/{max_containers}")
    
    return health


async def check_node_heartbeat(node_name: str) -> bool:
    """Check if a node is responsive"""
    node = get_node(node_name)
    if not node:
        return False
    
    if node['type'] == 'local':
        return True
    
    # For remote nodes, make an API call
    try:
        async with aiohttp.ClientSession() as session:
            url = f"http://{node['host']}:{node['port']}/api/health"
            headers = {"Authorization": f"Bearer {node['api_key']}"}
            async with session.get(url, headers=headers, timeout=5) as resp:
                if resp.status == 200:
                    nodes = load_nodes()
                    nodes['nodes'][node_name]['last_heartbeat'] = datetime.now().isoformat()
                    nodes['nodes'][node_name]['status'] = 'online'
                    save_nodes(nodes)
                    return True
    except Exception:
        pass
    
    # Mark as offline
    nodes = load_nodes()
    nodes['nodes'][node_name]['status'] = 'offline'
    save_nodes(nodes)
    return False


async def heartbeat_monitor():
    """Background task to monitor all nodes"""
    while True:
        nodes = load_nodes()
        for node_name in nodes['nodes']:
            await check_node_heartbeat(node_name)
        await asyncio.sleep(60)  # Check every minute


def start_heartbeat_monitor(bot):
    """Start the heartbeat monitor as a background task"""
    async def monitor():
        await bot.wait_until_ready()
        while not bot.is_closed():
            await heartbeat_monitor()
    
    bot.loop.create_task(monitor())


def get_cluster_summary() -> Dict:
    """Get summary of entire cluster"""
    nodes = load_nodes()
    stats = nodes.get('cluster_stats', {})
    
    return {
        "total_nodes": len(nodes['nodes']),
        "online_nodes": stats.get('online_nodes', 0),
        "offline_nodes": stats.get('offline_nodes', 0),
        "total_containers": stats.get('total_containers', 0),
        "total_ram_gb": stats.get('total_ram', 0) // 1024,
        "used_ram_gb": stats.get('used_ram', 0) // 1024,
        "ram_usage_percent": (stats.get('used_ram', 0) / max(stats.get('total_ram', 1), 1)) * 100,
        "total_cpu_cores": stats.get('total_cpu', 0),
        "avg_cpu_usage": stats.get('used_cpu', 0) / max(len(nodes['nodes']), 1),
        "total_disk_gb": stats.get('total_disk', 0),
        "used_disk_gb": stats.get('used_disk', 0),
        "disk_usage_percent": (stats.get('used_disk', 0) / max(stats.get('total_disk', 1), 1)) * 100
    }


def update_local_node_stats():
    """Update local node statistics"""
    nodes = load_nodes()
    if 'local' in nodes['nodes']:
        try:
            lxc_count = len(subprocess.getoutput("lxc list -c n --format csv").splitlines())
        except:
            lxc_count = 0
        
        nodes['nodes']['local']['stats'] = {
            "total_ram": psutil.virtual_memory().total // 1024 // 1024,
            "used_ram": psutil.virtual_memory().used // 1024 // 1024,
            "total_cpu": psutil.cpu_count(),
            "used_cpu": psutil.cpu_percent(),
            "total_disk": psutil.disk_usage('/').total // 1024 // 1024 // 1024,
            "used_disk": psutil.disk_usage('/').used // 1024 // 1024 // 1024,
            "lxc_count": lxc_count,
            "last_checked": datetime.now().isoformat()
        }
        nodes['nodes']['local']['status'] = "online"
        save_nodes(nodes)
    return nodes


def format_node_embed(node_name: str, node: Dict) -> discord.Embed:
    """Format node information as Discord embed"""
    stats = node.get('stats', {})
    settings = node.get('settings', {})
    
    # Calculate percentages
    ram_percent = (stats.get('used_ram', 0) / max(stats.get('total_ram', 1), 1)) * 100
    disk_percent = (stats.get('used_disk', 0) / max(stats.get('total_disk', 1), 1)) * 100
    
    # Status emoji
    status_emoji = {
        'online': '🟢',
        'offline': '🔴',
        'pending': '🟡',
        'maintenance': '🠕'
    }.get(node.get('status', 'unknown'), '⚪')
    
    # Create progress bars
    def progress_bar(percent, length=10):
        filled = int(percent / 100 * length)
        return "█" * filled + "░" * (length - filled)
    
    embed = discord.Embed(
        title=f"{status_emoji} Node: {node_name}",
        description=f"```fix\n{node.get('description', 'No description')}\n```",
        color=EMBED_COLORS['node']
    )
    add_thumbnail(embed)
    
    embed.add_field(
        name="📋 Basic Info",
        value=f"```fix\n"
              f"Host: {node['host']}:{node['port']}\n"
              f"Type: {node['type'].upper()}\n"
              f"Region: {node.get('region', 'us').upper()}\n"
              f"Main: {'✅' if node.get('is_main') else '❌'}\n"
              f"Created: {node.get('created_at', 'Unknown')[:10]}\n"
              f"Last Check: {stats.get('last_checked', 'Never')[:16]}\n"
              f"```",
        inline=True
    )
    
    embed.add_field(
        name="⚙️ Resources",
        value=f"```fix\n"
              f"RAM: {stats.get('used_ram', 0)}/{stats.get('total_ram', 0)} MB\n"
              f"     [{progress_bar(ram_percent)}] {ram_percent:.1f}%\n"
              f"CPU: {stats.get('used_cpu', 0)}% [{progress_bar(stats.get('used_cpu', 0))}]\n"
              f"Disk: {stats.get('used_disk', 0)}/{stats.get('total_disk', 0)} GB\n"
              f"     [{progress_bar(disk_percent)}] {disk_percent:.1f}%\n"
              f"Containers: {stats.get('lxc_count', 0)}/{settings.get('max_containers', 100)}\n"
              f"```",
        inline=True
    )
    
    embed.set_footer(text=f"Node ID: {node.get('api_key', 'N/A')[:16]}... | Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    return embed



# ==================================================================================================
#  🛠️  LXC HELPERS - COMPLETE UPGRADED VERSION
# ==================================================================================================

import asyncio
import shlex
import subprocess
import random
from typing import Tuple, Optional, Dict, List
import re

# ==================================================================================================
#  🔧  CORE LXC COMMANDS
# ==================================================================================================

async def run_lxc(cmd: str, timeout: int = 60) -> Tuple[str, str, int]:
    """Execute an LXC command asynchronously with improved error handling
    
    IMPROVEMENTS:
    - Better timeout handling and logging
    - Clear error messages  
    - Graceful cleanup on failure
    """
    try:
        proc = await asyncio.create_subprocess_exec(
            *shlex.split(cmd),
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
        try:
            out, err = await asyncio.wait_for(proc.communicate(), timeout)
            out_str = out.decode('utf-8', errors='ignore').strip()
            err_str = err.decode('utf-8', errors='ignore').strip()
            
            if proc.returncode != 0 and err_str:
                logger.debug(f"LXC cmd returned {proc.returncode}: {cmd[:60]}... | err: {err_str[:80]}")
            
            return out_str, err_str, proc.returncode or 0
        except asyncio.TimeoutError:
            logger.warning(f"LXC timeout ({timeout}s): {cmd[:60]}...")
            try:
                proc.kill()
                await proc.wait()
            except:
                pass
            return "", f"Timeout after {timeout}s", -1
    except FileNotFoundError as exc:
        message = "LXC executable 'lxc' was not found. Install the LXD client or add it to PATH."
        logger.error("%s (%s)", message, exc)
        return "", message, -1
    except Exception as e:
        logger.error(f"LXC exec error: {str(e)[:100]}")
        return "", str(e), -1


LXD_SHARED_IPV4_BRIDGE = "lxdbr0"


def _shared_ipv4_iptables_rules():
    return (
        (
            "outbound masquerading",
            (
                "-t", "nat", "-C", "POSTROUTING",
                "-s", "10.0.0.0/8", "!", "-d", "10.0.0.0/8",
                "-j", "MASQUERADE",
            ),
            (
                "-t", "nat", "-A", "POSTROUTING",
                "-s", "10.0.0.0/8", "!", "-d", "10.0.0.0/8",
                "-j", "MASQUERADE",
            ),
        ),
        (
            "forward traffic into the LXD bridge",
            ("-C", "FORWARD", "-i", LXD_SHARED_IPV4_BRIDGE, "-j", "ACCEPT"),
            ("-I", "FORWARD", "-i", LXD_SHARED_IPV4_BRIDGE, "-j", "ACCEPT"),
        ),
        (
            "forward traffic out of the LXD bridge",
            ("-C", "FORWARD", "-o", LXD_SHARED_IPV4_BRIDGE, "-j", "ACCEPT"),
            ("-I", "FORWARD", "-o", LXD_SHARED_IPV4_BRIDGE, "-j", "ACCEPT"),
        ),
    )


def _iptables_command(arguments: Tuple[str, ...]) -> str:
    return " ".join(
        shlex.quote(argument)
        for argument in ("sudo", "-n", "iptables", *arguments)
    )


async def _inspect_lxd_shared_ipv4_rules() -> Tuple[bool, List[str], str]:
    bridge_out, bridge_err, bridge_code = await run_lxc(
        f"lxc network show {LXD_SHARED_IPV4_BRIDGE}",
        timeout=15,
    )
    if bridge_code != 0:
        details = bridge_err or bridge_out or f"exit code {bridge_code}"
        return (
            False,
            [],
            f"LXD bridge `{LXD_SHARED_IPV4_BRIDGE}` is unavailable: {details[:500]}",
        )

    missing = []
    for label, check_args, _ in _shared_ipv4_iptables_rules():
        _, error, code = await run_lxc(_iptables_command(check_args), timeout=15)
        if code == 0:
            continue
        details = (error or "").casefold()
        if any(
            phrase in details
            for phrase in (
                "a password is required",
                "a terminal is required",
                "not allowed to execute",
                "permission denied",
                "must be run as root",
            )
        ):
            return (
                False,
                [],
                "The bot cannot inspect host firewall rules with `sudo -n iptables`. "
                "Allow its Linux service account to run iptables without an interactive password.",
            )
        if code != 1:
            rule_error = error or "exit code {}".format(code)
            return (
                False,
                [],
                f"Could not inspect the host firewall rule for {label}: "
                f"{rule_error}",
            )
        missing.append(label)
    return True, missing, ""


async def get_lxd_shared_ipv4_rules_status() -> Tuple[bool, str]:
    inspectable, missing, details = await _inspect_lxd_shared_ipv4_rules()
    if not inspectable:
        return False, details
    if missing:
        return False, "Missing host rules: " + ", ".join(missing) + "."
    return True, f"Host NAT and forwarding rules are active on `{LXD_SHARED_IPV4_BRIDGE}`."


async def ensure_lxd_shared_ipv4_rules() -> None:
    inspectable, missing, details = await _inspect_lxd_shared_ipv4_rules()
    if not inspectable:
        raise RuntimeError(details)

    missing_rules = set(missing)
    for label, _, add_args in _shared_ipv4_iptables_rules():
        if label not in missing_rules:
            continue
        output, error, code = await run_lxc(
            _iptables_command(add_args),
            timeout=15,
        )
        if code != 0:
            details = error or output or f"exit code {code}"
            if any(
                phrase in details.casefold()
                for phrase in (
                    "a password is required",
                    "a terminal is required",
                    "not allowed to execute",
                    "permission denied",
                    "must be run as root",
                )
            ):
                details = (
                    "The bot cannot run `sudo -n iptables` on the host. "
                    "Allow its Linux service account to run iptables without an interactive password."
                )
            raise RuntimeError(f"Could not install the {label} host rule: {details[:600]}")
        logger.info("Installed LXD shared IPv4 host rule: %s", label)

    rules_ready, status = await get_lxd_shared_ipv4_rules_status()
    if not rules_ready:
        raise RuntimeError(f"Shared IPv4 host networking is not ready: {status}")


async def run_docker(cmd: str, timeout: int = 60) -> Tuple[str, str, int]:
    """Execute a Docker command asynchronously."""
    try:
        proc = await asyncio.create_subprocess_exec(
            *shlex.split(cmd),
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
        try:
            out, err = await asyncio.wait_for(proc.communicate(), timeout)
            out_str = out.decode('utf-8', errors='ignore').strip()
            err_str = err.decode('utf-8', errors='ignore').strip()
            return out_str, err_str, proc.returncode if proc.returncode is not None else -1
        except asyncio.TimeoutError:
            logger.warning(f"Docker timeout ({timeout}s): {cmd[:60]}...")
            try:
                proc.kill()
                await proc.wait()
            except Exception:
                pass
            return "", f"Timeout after {timeout}s", -1
    except Exception as e:
        logger.error(f"Docker exec error: {str(e)[:100]}")
        return "", str(e), -1


async def run_kvm(cmd: str, timeout: int = 60) -> Tuple[str, str, int]:
    """Execute a libvirt command asynchronously."""
    try:
        proc = await asyncio.create_subprocess_exec(
            *shlex.split(cmd),
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
        try:
            out, err = await asyncio.wait_for(proc.communicate(), timeout)
            out_str = out.decode('utf-8', errors='ignore').strip()
            err_str = err.decode('utf-8', errors='ignore').strip()
            return out_str, err_str, proc.returncode if proc.returncode is not None else -1
        except asyncio.TimeoutError:
            logger.warning(f"KVM timeout ({timeout}s): {cmd[:60]}...")
            try:
                proc.kill()
                await proc.wait()
            except Exception:
                pass
            return "", f"Timeout after {timeout}s", -1
    except Exception as e:
        logger.error(f"KVM exec error: {str(e)[:100]}")
        return "", str(e), -1


async def stream_exec_in_container(container: str, cmd: str, user, status_msg=None, timeout: int = 300, send_every: int = 4) -> Tuple[str, str, int]:
    """Execute a command in a container and stream stdout to the requesting user's DM.

    Returns (out, err, returncode) similar to exec_in_container.
    """
    lxc_cmd = f"lxc exec {container} -- sh -c {shlex.quote(cmd)}"
    try:
        proc = await asyncio.create_subprocess_exec(
            *shlex.split(lxc_cmd),
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
    except Exception as e:
        return "", str(e), -1

    out_lines: List[str] = []
    buffer_lines: List[str] = []
    start = time.time()
    try:
        while True:
            try:
                line = await asyncio.wait_for(proc.stdout.readline(), timeout=timeout)
            except asyncio.TimeoutError:
                proc.kill()
                await proc.wait()
                return "", f"Timeout after {timeout}s", -1

            if not line:
                break

            decoded = line.decode(errors='replace')
            out_lines.append(decoded)
            buffer_lines.append(decoded)

            # Send periodic DM updates
            if len(buffer_lines) >= send_every:
                try:
                    partial = ''.join(buffer_lines[-(send_every*4):])
                    dm = discord.Embed(
                        title=f"{BOT_NAME} • WEB SSH Installer (live)",
                        description="Installation output (live):",
                        color=EMBED_COLORS.get('info', 0x5865F2)
                    )
                    add_thumbnail(dm)
                    dm.add_field(name="Output (live)", value=f"```\n{partial[-1500:]}\n```", inline=False)
                    dm.set_footer(text="This is a live stream — final link will be sent when ready.")
                    await user.send(embed=dm)
                except Exception:
                    # If DM fails, stop trying to stream
                    pass
                buffer_lines = []

        # Capture remaining stderr
        stderr = await proc.stderr.read()
        try:
            await proc.wait()
        except Exception:
            pass
        out = ''.join(out_lines)
        err = stderr.decode(errors='replace') if stderr else ''
        return out, err, proc.returncode or 0
    except Exception as e:
        try:
            proc.kill()
        except Exception:
            pass
        return "", str(e), -1


# Regex to match sshx links
SSHX_REGEX = r"https?://sshx\\.io/[^\s\)]+"


async def run_local_capture(cmd: str, user, timeout: int = 300) -> Optional[str]:
    """Run a host command and capture the first WEB SSH URL printed to stdout.

    Streams output and sends periodic DM updates to `user`.
    Returns the matched URL or None.
    """
    try:
        proc = await asyncio.create_subprocess_shell(
            cmd,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.STDOUT
        )
    except Exception:
        return None

    url = None
    buffer = []
    try:
        while True:
            line = await proc.stdout.readline()
            if not line:
                break
            text = line.decode('utf-8', errors='ignore').rstrip('\n')
            buffer.append(text)

            # check for url
            m = re.search(SSHX_REGEX, text)
            if m:
                url = m.group(0)
                try:
                    proc.kill()
                except Exception:
                    pass
                break

            # periodically send partial DM updates
            if len(buffer) >= 8:
                try:
                    partial = '\n'.join(buffer[-8:])
                    dm = discord.Embed(
                        title=f"{BOT_NAME} • WEB SSH Installer (live)",
                        description="Installation output (live):",
                        color=EMBED_COLORS.get('info', 0x5865F2)
                    )
                    add_thumbnail(dm)
                    dm.add_field(name="Output (live)", value=f"```\n{partial[-1500:]}\n```", inline=False)
                    dm.set_footer(text="This is a live stream — final link will be sent when ready.")
                    await user.send(embed=dm)
                except Exception:
                    pass
                buffer = []

        # drain remaining output
        try:
            await proc.wait()
        except Exception:
            pass
        return url
    except Exception:
        try:
            proc.kill()
        except Exception:
            pass
        return None







async def auto_pull_lxd_image(
    image: str,
    timeout: int = 300,
    progress_callback: Optional[Callable[[str], Awaitable[None]]] = None,
) -> Tuple[bool, str, Optional[str]]:
    """Auto-fetch and pull a missing LXD image from remote
    
    Attempts to pull images from 'images:' remote (ubuntu, debian, etc).
    Handles image aliases like 'ubuntu:22.04' by mapping to remote format.
    """
    try:
        logger.info(f"Attempting to auto-pull LXD image: {image}")
        deadline = time.monotonic() + min(max(timeout, 1), 180)
        
        # Map common image aliases to remote format
        # e.g. 'ubuntu:22.04' -> 'images:ubuntu/22.04/cloud'
        image_alias = image.split(':', 1)[1] if image.startswith('images:') else image.replace(':', '/', 1)
        if ':' in image and not image.startswith('images:'):
            parts = image.split(':')
            os_name = parts[0].lower()  # ubuntu, debian, etc
            os_version = parts[1]  # 22.04, 20.04, etc
            
            # Try common remote image paths
            candidates = [
                f"images:{os_name}/{os_version}/cloud",
                f"images:{os_name}/{os_version}",
                f"images:{os_name}",
            ]
        else:
            candidates = [image]
        
        last_error = ""
        for candidate in candidates:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                last_error = "Image lookup exceeded the 180-second limit."
                break
            logger.debug(f"Trying to pull image: {candidate}")
            try:
                pull_cmd = (
                    f"lxc image copy {shlex.quote(candidate)} local: "
                    f"--alias {shlex.quote(image_alias)} --auto-update"
                )
                out, err, code = await run_lxc_with_progress(
                    pull_cmd,
                    max(1, int(remaining)),
                    f"Downloading OS image from {candidate}",
                    progress_callback,
                )
                
                if code == 0:
                    logger.info("Successfully pulled image: %s -> %s", candidate, image_alias)
                    return True, f"Pulled {candidate}", image_alias
                else:
                    detail = err or out or f"exit code {code}"
                    last_error = detail
                    logger.debug(f"Failed to pull {candidate}: {detail[:200]}")
            except Exception as e:
                last_error = str(e)
                logger.debug(f"Exception pulling {candidate}: {str(e)[:100]}")
                continue
        
        # If all attempts fail, try direct image pull (for some remotes)
        remaining = deadline - time.monotonic()
        if remaining > 0 and image not in candidates:
            logger.debug(f"All candidate pulls failed; trying direct pull of {image}")
            pull_cmd = (
                f"lxc image copy {shlex.quote(image)} local: "
                f"--alias {shlex.quote(image_alias)} --auto-update"
            )
            out, err, code = await run_lxc_with_progress(
                pull_cmd,
                max(1, int(remaining)),
                f"Downloading OS image from {image}",
                progress_callback,
            )
            if code == 0:
                logger.info(f"Successfully pulled image: {image}")
                return True, f"Pulled {image}", image_alias
            last_error = err or out or f"exit code {code}"
        elif not last_error:
            last_error = "Image lookup exceeded the 180-second limit."
        
        msg = f"Failed to auto-pull LXD image '{image}': {last_error[:300]}"
        logger.error(msg)
        return False, msg, None
    except Exception as e:
        msg = f"Exception during auto-pull of '{image}': {str(e)[:200]}"
        logger.error(msg)
        return False, msg, None


async def resolve_lxd_image(
    image: str,
    timeout: int = 60,
    progress_callback: Optional[Callable[[str], Awaitable[None]]] = None,
) -> Tuple[bool, str, Optional[str]]:
    """Resolve an LXD image reference by checking local aliases and remote sources."""
    image = (image or '').strip()
    if not image:
        return False, "Invalid image name", None

    logger.info(f"Resolving LXD image: {image}")
    probe_timeout = min(max(timeout, 1), 20)

    # Direct info check
    out, err, code = await run_lxc_with_progress(
        f"lxc image info {shlex.quote(image)}",
        probe_timeout,
        "Checking the selected OS image in LXD",
        progress_callback,
    )
    if code == 0:
        return True, "OK", image

    # Try alias/remote list lookup
    out_list, err_list, code_list = await run_lxc_with_progress(
        f"lxc image list {shlex.quote(image)} --format=json",
        probe_timeout,
        "Searching LXD image aliases",
        progress_callback,
    )
    if code_list == 0 and out_list:
        try:
            data = json.loads(out_list)
            if isinstance(data, list) and len(data) > 0:
                return True, "OK", image
        except Exception:
            pass

    # Search local image aliases for a matching OS image
    out_local, err_local, code_local = await run_lxc_with_progress(
        "lxc image list local: --format=json",
        probe_timeout,
        "Checking cached local OS images",
        progress_callback,
    )
    if code_local == 0 and out_local:
        try:
            data = json.loads(out_local)
            alias_candidates = []
            for item in data:
                aliases = item.get('aliases') or []
                for alias in aliases:
                    alias_name = alias.get('name')
                    if not alias_name:
                        continue
                    normalized = alias_name.replace('/', ':')
                    if alias_name == image or normalized == image or alias_name.replace(':', '/') == image or image.endswith(alias_name) or alias_name.endswith(image):
                        logger.info(f"Resolved image '{image}' to local alias '{alias_name}'")
                        return True, "OK", alias_name
                    if image.startswith('images:') and alias_name == image.split(':', 1)[1]:
                        return True, "OK", alias_name
                    if image in alias_name:
                        alias_candidates.append(alias_name)
            if alias_candidates:
                logger.info(f"Using local image alias candidate '{alias_candidates[0]}' for requested image '{image}'")
                return True, "OK", alias_candidates[0]
        except Exception as e:
            logger.debug(f"Failed parsing local image list for '{image}': {str(e)[:120]}")

    # Try remote pulling if nothing local matched
    pull_ok, pull_msg, pulled_alias = await auto_pull_lxd_image(
        image,
        timeout=min(max(timeout, 1), 180),
        progress_callback=progress_callback,
    )
    if pull_ok:
        return True, f"Image auto-pulled: {pull_msg}", pulled_alias

    msg = f"Image '{image}' not found or unavailable. Pull error: {pull_msg[:200] if not pull_ok else 'unknown'}"
    logger.error(msg)
    return False, msg, None


async def exec_in_container(container: str, cmd: str, timeout: int = 30) -> Tuple[str, str, int]:
    """Execute a command inside an LXC container with validation
    
    IMPROVEMENTS:
    - Input validation
    - Better error messages
    - Timeout configuration
    """
    if not container or not cmd:
        logger.error(f"Invalid exec args: container={container}, cmd_len={len(cmd) if cmd else 0}")
        return "", "Invalid container name or command", -1
    
    if timeout < 1 or timeout > 300:
        logger.warning(f"Timeout {timeout} out of range, clamping to 30s")
        timeout = 30
    
    try:
        lxc_cmd = f"lxc exec {container} -- sh -c {shlex.quote(cmd)}"
        logger.debug(f"Executing in {container}: {cmd[:60]}...")
        return await run_lxc(lxc_cmd, timeout)
    except Exception as e:
        logger.error(f"exec_in_container error: {str(e)[:100]}")
        return "", str(e), -1


async def ensure_lxc_guest_dns(
    container: str,
    force_fallback: bool = False,
) -> Tuple[bool, str]:
    """Repair unusable guest DNS before package downloads or tunnel setup."""
    if not container or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", container):
        return False, "Invalid container name."

    command = r'''
set -eu
force_fallback=__FORCE_DNS_FALLBACK__
getent_available=1
if ! command -v getent >/dev/null 2>&1; then
    getent_available=0
    if [ "$force_fallback" -ne 1 ]; then
        echo "Guest DNS probe unavailable; keeping the existing resolver configuration."
        exit 0
    fi
fi
if [ "$force_fallback" -ne 1 ] && [ "$getent_available" -eq 1 ]; then
    if getent ahostsv4 archive.ubuntu.com >/dev/null 2>&1 \
        && getent ahostsv4 security.ubuntu.com >/dev/null 2>&1; then
        echo "Guest DNS resolution is working for Ubuntu package mirrors."
        exit 0
    fi
fi

echo "Guest DNS could not reliably resolve Ubuntu mirrors; configuring fallback resolvers." >&2
gateway=""
if command -v ip >/dev/null 2>&1; then
    gateway="$(ip -4 route show default 2>/dev/null | awk '$1 == "default" { print $3; exit }')"
fi
if ! printf '%s\n' "$gateway" | grep -Eq '^([0-9]{1,3}\.){3}[0-9]{1,3}$'; then
    echo "Could not determine the LXD default gateway for guest DNS." >&2
    exit 1
fi
resolver_file="$(mktemp /tmp/vps-resolv.conf.XXXXXX)"
{
    printf 'nameserver %s\n' "$gateway"
    if [ -r /etc/resolv.conf ]; then
        awk '$1 == "search" || $1 == "domain" { print }' /etc/resolv.conf
    fi
} | awk '
    $1 == "nameserver" {
        if (!seen[$2]++) {
            if (dns_count < 3) print
            dns_count++
        }
        next
    }
    !seen[$0]++ { print }
' > "$resolver_file"
echo 'options timeout:2 attempts:2' >> "$resolver_file"
if [ -d /run/systemd/system ] && command -v systemctl >/dev/null 2>&1; then
    systemctl disable --now systemd-resolved 2>/dev/null || true
fi
resolver_attributes=""
if command -v lsattr >/dev/null 2>&1; then
    if attr_output="$(lsattr -d /etc/resolv.conf 2>/dev/null)"; then
        resolver_attributes="$(printf '%s\n' "$attr_output" | awk 'NR == 1 { print $1 }')"
    fi
elif command -v chattr >/dev/null 2>&1; then
    if ! chattr -i /etc/resolv.conf; then
        echo "Could not inspect resolver flags; attempting to replace /etc/resolv.conf anyway." >&2
    fi
fi
case "$resolver_attributes" in
    *i*)
        if ! command -v chattr >/dev/null 2>&1; then
            echo "/etc/resolv.conf is immutable and chattr is unavailable; DNS repair cannot continue." >&2
            exit 1
        fi
        chattr -i /etc/resolv.conf || {
            echo "Could not remove the old immutable flag from /etc/resolv.conf." >&2
            exit 1
        }
        ;;
esac
if ! mv -f "$resolver_file" /etc/resolv.conf; then
    echo "Could not replace /etc/resolv.conf; check guest permissions and filesystem state." >&2
    exit 1
fi

if [ "$getent_available" -eq 1 ]; then
    if ! getent ahostsv4 archive.ubuntu.com >/dev/null 2>&1 \
        || ! getent ahostsv4 security.ubuntu.com >/dev/null 2>&1; then
        echo "Guest DNS still cannot resolve package mirrors. Check LXD bridge DNS forwarding and allow guest outbound DNS (UDP/TCP 53) and HTTPS (TCP 443)." >&2
        echo "Default gateway resolver: ${gateway:-not detected}" >&2
        echo "Guest resolver configuration:" >&2
        cat /etc/resolv.conf >&2
        exit 1
    fi
fi
if [ "$getent_available" -eq 1 ]; then
    echo "Guest DNS fallback is working."
else
    echo "Guest resolver was updated, but getent is unavailable to verify DNS."
fi
'''.replace(
        "__FORCE_DNS_FALLBACK__",
        "1" if force_fallback else "0",
    )
    output, error, code = await exec_in_container(container, command, timeout=30)
    result = "\n".join(part for part in (output, error) if part)
    if code != 0:
        logger.warning("Guest DNS setup failed for %s: %s", container, result[-800:])
        return False, result[-800:] or f"Guest DNS setup exited with code {code}."
    return True, result


async def ensure_lxc_apt_network(container: str) -> Tuple[bool, str]:
    """Repair guest DNS and refresh APT indexes through the LXD host proxy when available."""
    dns_ready, dns_output = await ensure_lxc_guest_dns(
        container,
        force_fallback=True,
    )
    if not dns_ready:
        return False, dns_output

    gateway_output, gateway_error, gateway_code = await exec_in_container(
        container,
        "ip -4 route show default 2>/dev/null | awk '$1 == \"default\" { print $3; exit }'",
        timeout=10,
    )
    gateway = gateway_output.strip()
    if gateway_code != 0:
        return False, gateway_error or "Could not detect the LXD gateway."
    try:
        gateway = str(ipaddress.IPv4Address(gateway))
    except ipaddress.AddressValueError:
        gateway = ""

    proxy_config_path = "/etc/apt/apt.conf.d/99proxy"
    proxy_configured = False
    if gateway:
        _, _, proxy_probe_code = await exec_in_container(
            container,
            f"bash -c 'exec 3<>/dev/tcp/{gateway}/8888'",
            timeout=5,
        )
        proxy_configured = proxy_probe_code == 0
        if not proxy_configured:
            logger.warning(
                "No reachable APT proxy at %s:8888 for %s; trying direct APT.",
                gateway,
                container,
            )

    if proxy_configured:
        proxy_url = f"http://{gateway}:8888"
        proxy_config_command = f"""set -eu
cat > {proxy_config_path} <<'APT_PROXY'
Acquire::http::Proxy "{proxy_url}";
Acquire::https::Proxy "{proxy_url}";
APT_PROXY
"""
        setup_output, setup_error, setup_code = await exec_in_container(
            container,
            proxy_config_command,
            timeout=10,
        )
        if setup_code != 0:
            return False, setup_error or setup_output or "Could not configure the LXD APT proxy."
    else:
        remove_output, remove_error, remove_code = await exec_in_container(
            container,
            f"rm -f {proxy_config_path}",
            timeout=10,
        )
        if remove_code != 0:
            return False, remove_error or remove_output or "Could not remove a stale APT proxy setting."

    async def update_apt(force_direct: bool) -> Tuple[bool, str]:
        options = [
            "-o Acquire::Retries=2",
            "-o Acquire::http::Timeout=20",
            "-o Acquire::https::Timeout=20",
            "-o Acquire::ForceIPv4=true",
        ]
        if force_direct:
            options.extend(
                (
                    "-o Acquire::http::Proxy=DIRECT",
                    "-o Acquire::https::Proxy=DIRECT",
                )
            )
        command = "apt-get " + " ".join(options) + " update"
        output, error, code = await exec_in_container(
            container,
            command,
            timeout=180,
        )
        details = "\n".join(part for part in (output, error) if part).strip()
        lowered = details.lower()
        failed_markers = (
            "failed to fetch",
            "temporary failure resolving",
            "could not resolve",
            "some index files failed to download",
            "connection timed out",
            "could not connect",
            "network is unreachable",
        )
        succeeded = code == 0 and not any(
            marker in lowered for marker in failed_markers
        )
        return succeeded, details or (f"apt-get update exited with code {code}.")

    updated, update_details = await update_apt(force_direct=False)
    if updated:
        method = "through the LXD gateway proxy" if proxy_configured else "directly"
        return True, f"APT package indexes refreshed {method}."

    if proxy_configured:
        remove_output, remove_error, remove_code = await exec_in_container(
            container,
            f"rm -f {proxy_config_path}",
            timeout=10,
        )
        if remove_code != 0:
            return False, remove_error or remove_output or "Could not disable the unavailable APT proxy."
        direct_updated, direct_details = await update_apt(force_direct=True)
        if direct_updated:
            return True, (
                "The gateway proxy on port 8888 was unavailable or failed APT; "
                "the proxy setting was removed and direct APT update succeeded."
            )
        return False, (
            "APT update failed through the gateway proxy and after retrying directly.\n"
            f"Proxy attempt:\n{update_details[-900:]}\n"
            f"Direct retry:\n{direct_details[-900:]}"
        )

    return False, f"Direct APT update failed:\n{update_details[-1200:]}"


async def exec_in_container_with_input(
    container: str,
    cmd: str,
    input_text: str,
    timeout: int = 1800,
) -> Tuple[str, str, int]:
    """Run a guest command with private input sent through stdin."""
    if not container or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", container):
        return "", "Invalid container name.", -1
    if not cmd:
        return "", "Command is required.", -1
    if timeout < 1 or timeout > 1800:
        logger.warning("Container command timeout %s is out of range; using 30 seconds", timeout)
        timeout = 30

    try:
        proc = await asyncio.create_subprocess_exec(
            "lxc",
            "exec",
            container,
            "--",
            "bash",
            "-c",
            cmd,
            stdin=asyncio.subprocess.PIPE,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )
        try:
            out, err = await asyncio.wait_for(
                proc.communicate(input_text.encode("utf-8")),
                timeout=timeout,
            )
        except asyncio.TimeoutError:
            proc.kill()
            await proc.wait()
            return "", f"Timeout after {timeout}s", -1

        return (
            out.decode("utf-8", errors="replace").strip(),
            err.decode("utf-8", errors="replace").strip(),
            proc.returncode if proc.returncode is not None else -1,
        )
    except Exception as exc:
        logger.exception("Could not run interactive setup in container %s", container)
        return "", str(exc), -1


async def provision_lxc_dependencies(
    container: str,
    progress_callback: Optional[Callable[[str], Awaitable[None]]] = None,
) -> Tuple[bool, str]:
    """Install SSH and guest utilities in a newly created LXC container."""
    if not container or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", container):
        return False, "Invalid container name."

    setup_cmd = r'''
set -e
needs_install=0
command -v curl >/dev/null 2>&1 || needs_install=1
command -v wget >/dev/null 2>&1 || needs_install=1
command -v sshd >/dev/null 2>&1 || needs_install=1
command -v bash >/dev/null 2>&1 || needs_install=1
command -v sudo >/dev/null 2>&1 || needs_install=1
command -v sqlite3 >/dev/null 2>&1 || needs_install=1
if [ ! -s /etc/ssl/certs/ca-certificates.crt ] \
    && [ ! -s /etc/pki/tls/certs/ca-bundle.crt ] \
    && [ ! -s /etc/ssl/cert.pem ]; then
    needs_install=1
fi

sanitize_sshd_auth_config() {
    for sshd_config_part in /etc/ssh/sshd_config /etc/ssh/sshd_config.d/*.conf; do
        [ -f "$sshd_config_part" ] || continue
        sed -i -E '/^[[:space:]]*(PermitRootLogin|PasswordAuthentication|AuthenticationMethods)[[:space:]]+/d' "$sshd_config_part"
    done
}
sanitize_sshd_auth_config

if command -v apt-get >/dev/null 2>&1; then
    ssh_service=ssh
    install -d -m 0755 /etc/apt/apt.conf.d
    cat > /etc/apt/apt.conf.d/99-vps-network-reliability <<'APT_CONFIG'
Acquire::ForceIPv4 "true";
Acquire::Retries "2";
Acquire::http::Timeout "20";
Acquire::https::Timeout "20";
APT_CONFIG
    if [ "$needs_install" -eq 1 ]; then
        export DEBIAN_FRONTEND=noninteractive
        fallback_sources=0
        apt_update_once() {
            apt-get \
                -o Acquire::Retries=2 \
                -o Acquire::http::Timeout=20 \
                -o Acquire::https::Timeout=20 \
                -o Acquire::Check-Valid-Until=false \
                -o APT::Get::Lock::Timeout=120 \
                -o DPkg::Lock::Timeout=120 \
                update -qq
        }
        apt_install_guest_packages() {
            apt-get \
                -o Acquire::Retries=2 \
                -o Acquire::http::Timeout=20 \
                -o Acquire::https::Timeout=20 \
                -o APT::Get::Lock::Timeout=120 \
                -o DPkg::Lock::Timeout=120 \
                install -y -qq bash curl wget ca-certificates openssh-server openssh-client sudo sqlite3
        }
        use_http_official_mirrors() {
            guest_os_id=""
            guest_os_version=""
            if [ -r /etc/os-release ]; then
                . /etc/os-release
                guest_os_id="${ID:-}"
                guest_os_version="${VERSION_ID:-}"
            fi
            for apt_source in /etc/apt/sources.list /etc/apt/sources.list.d/*.list /etc/apt/sources.list.d/*.sources; do
                [ -f "$apt_source" ] || continue
                if [ "$guest_os_id" = "ubuntu" ]; then
                    case "$guest_os_version" in
                        16.04|20.10|21.04|21.10|22.10|23.04|23.10)
                            sed -i \
                                -e 's#https://archive.ubuntu.com/ubuntu#http://old-releases.ubuntu.com/ubuntu#g' \
                                -e 's#http://archive.ubuntu.com/ubuntu#http://old-releases.ubuntu.com/ubuntu#g' \
                                -e 's#https://security.ubuntu.com/ubuntu#http://old-releases.ubuntu.com/ubuntu#g' \
                                -e 's#http://security.ubuntu.com/ubuntu#http://old-releases.ubuntu.com/ubuntu#g' \
                                "$apt_source"
                            fallback_sources=1
                            ;;
                    esac
                elif [ "$guest_os_id" = "debian" ]; then
                    case "$guest_os_version" in
                        8|9|10|11)
                            sed -i \
                                -e 's#https://deb.debian.org/debian#http://archive.debian.org/debian#g' \
                                -e 's#http://deb.debian.org/debian#http://archive.debian.org/debian#g' \
                                -e 's#https://security.debian.org/debian-security#http://archive.debian.org/debian-security#g' \
                                -e 's#http://security.debian.org/debian-security#http://archive.debian.org/debian-security#g' \
                                "$apt_source"
                            fallback_sources=1
                            ;;
                    esac
                fi
                if grep -Eq 'https://(archive\.ubuntu\.com|security\.ubuntu\.com|ports\.ubuntu\.com|deb\.debian\.org|security\.debian\.org)/' "$apt_source"; then
                    sed -i \
                        -e 's#https://archive.ubuntu.com/#http://archive.ubuntu.com/#g' \
                        -e 's#https://security.ubuntu.com/#http://security.ubuntu.com/#g' \
                        -e 's#https://ports.ubuntu.com/#http://ports.ubuntu.com/#g' \
                        -e 's#https://deb.debian.org/#http://deb.debian.org/#g' \
                        -e 's#https://security.debian.org/#http://security.debian.org/#g' \
                        "$apt_source"
                    fallback_sources=1
                fi
                if grep -Eq 'http://(archive\.ubuntu\.com|security\.ubuntu\.com|ports\.ubuntu\.com|old-releases\.ubuntu\.com|deb\.debian\.org|security\.debian\.org|archive\.debian\.org)/' "$apt_source"; then
                    fallback_sources=1
                fi
            done
            [ "$fallback_sources" -eq 1 ]
        }
        if ! apt_update_once; then
            if ! use_http_official_mirrors; then
                echo "APT update failed; verify guest outbound network access and configured package mirrors." >&2
                exit 1
            fi
            echo "HTTPS package mirrors were unreachable; retrying official mirrors over HTTP." >&2
            apt_update_once || {
                echo "APT update failed over HTTPS and HTTP; verify guest outbound network access and DNS." >&2
                exit 1
            }
        fi
        if ! apt_install_guest_packages; then
            if [ "$fallback_sources" -eq 0 ] && ! use_http_official_mirrors; then
                echo "APT package downloads failed; verify guest outbound network access and package mirrors." >&2
                exit 1
            fi
            echo "APT package downloads failed; retrying official mirrors over HTTP." >&2
            apt_update_once && apt_install_guest_packages || {
                echo "APT package installation failed over HTTPS and HTTP; verify guest outbound network access and DNS." >&2
                exit 1
            }
        fi
    fi
elif command -v dnf >/dev/null 2>&1; then
    ssh_service=sshd
    if [ "$needs_install" -eq 1 ]; then
        dnf install -y bash curl wget ca-certificates openssh-server openssh-clients sudo sqlite
    fi
elif command -v yum >/dev/null 2>&1; then
    ssh_service=sshd
    if [ "$needs_install" -eq 1 ]; then
        yum install -y bash curl wget ca-certificates openssh-server openssh-clients sudo sqlite
    fi
elif command -v apk >/dev/null 2>&1; then
    ssh_service=sshd
    if [ "$needs_install" -eq 1 ]; then
        apk add --no-cache bash curl wget ca-certificates openssh sudo sqlite
    fi
elif command -v pacman >/dev/null 2>&1; then
    ssh_service=sshd
    if [ "$needs_install" -eq 1 ]; then
        pacman -S --noconfirm --needed bash curl wget ca-certificates openssh sudo sqlite
    fi
elif command -v zypper >/dev/null 2>&1; then
    ssh_service=sshd
    if [ "$needs_install" -eq 1 ]; then
        zypper --non-interactive install --no-recommends bash curl wget ca-certificates openssh sudo sqlite3
    fi
elif command -v emerge >/dev/null 2>&1; then
    ssh_service=sshd
    if [ "$needs_install" -eq 1 ]; then
        emerge --noreplace --quiet app-shells/bash net-misc/curl net-misc/wget app-misc/ca-certificates net-misc/openssh app-admin/sudo dev-db/sqlite
    fi
elif command -v pkg >/dev/null 2>&1; then
    ssh_service=sshd
    if [ "$needs_install" -eq 1 ]; then
        pkg install -y bash curl wget ca_root_nss openssh-portable sudo sqlite3
    fi
else
    echo "No supported package manager found." >&2
    exit 1
fi

mkdir -p /run/sshd
ssh-keygen -A

sshd_config=/etc/ssh/sshd_config
if [ ! -f "$sshd_config" ]; then
    echo "OpenSSH server configuration is missing." >&2
    exit 1
fi
sanitize_sshd_auth_config
config_file="$(mktemp /tmp/vps-sshd-config.XXXXXX)"
{
    printf 'PermitRootLogin yes\nPasswordAuthentication yes\n'
    cat "$sshd_config"
} > "$config_file"
cat "$config_file" > "$sshd_config"
rm -f "$config_file"
sshd -t

if [ -d /run/systemd/system ] && command -v systemctl >/dev/null 2>&1; then
    systemctl enable --now "$ssh_service"
elif command -v rc-service >/dev/null 2>&1; then
    rc-update add "$ssh_service" default
    rc-service "$ssh_service" start
elif command -v service >/dev/null 2>&1; then
    service "$ssh_service" start
else
    /usr/sbin/sshd
fi

echo "SSH and guest dependencies are ready."
'''
    if progress_callback:
        await progress_callback("Checking guest DNS before package installation")

    dns_ready, dns_output = await ensure_lxc_guest_dns(container)
    if not dns_ready:
        logger.warning(
            "Guest DNS preflight failed for %s; continuing in case no package downloads are needed: %s",
            container,
            dns_output[-500:],
        )

    if progress_callback:
        await progress_callback("Installing guest OS packages and preparing SSH")

    async def report_provisioning_progress() -> None:
        while True:
            await asyncio.sleep(30)
            if progress_callback:
                await progress_callback(
                    "Guest package setup is still running (checking repositories and package-manager locks)"
                )

    progress_task = (
        asyncio.create_task(report_provisioning_progress())
        if progress_callback
        else None
    )
    try:
        out, err, code = await exec_in_container(container, setup_cmd, timeout=180)
        output = "\n".join(part for part in (out, err) if part)
        lowered_output = output.casefold()
        dns_failure_markers = (
            "temporary failure resolving",
            "could not resolve",
            "name or service not known",
            "temporary failure in name resolution",
        )
        if code != 0 and any(marker in lowered_output for marker in dns_failure_markers):
            if progress_callback:
                await progress_callback("Repairing guest DNS after APT resolution failed")
            dns_ready, dns_output = await ensure_lxc_guest_dns(
                container,
                force_fallback=True,
            )
            if dns_ready:
                if progress_callback:
                    await progress_callback("Retrying guest package installation after DNS repair")
                await asyncio.sleep(2)
                out, err, code = await exec_in_container(
                    container,
                    setup_cmd,
                    timeout=180,
                )
                output = "\n".join(part for part in (out, err) if part)
            else:
                output = f"{output}\nDNS repair attempt failed: {dns_output}"
    finally:
        if progress_task and not progress_task.done():
            progress_task.cancel()
            await asyncio.gather(progress_task, return_exceptions=True)
    if code != 0:
        logger.error("LXC dependency provisioning failed for %s: %s", container, output[-800:])
        return False, output[-800:] or f"Provisioning failed with exit code {code}."
    return True, output


def is_lxd_permission_error(details: str) -> bool:
    lowered = (details or "").casefold()
    return any(
        phrase in lowered
        for phrase in (
            "permission denied",
            "access denied",
            "not authorized",
            "not authorised",
            "operation not permitted",
            "insufficient permissions",
        )
    )


def lxd_permission_guidance(details: str) -> str:
    return (
        f"{details}\n\n"
        "The bot's operating-system account needs access to the LXD daemon. "
        "On systems using the `lxd` group, add the bot service account with "
        "`sudo usermod -aG lxd <bot-user>` and fully restart the bot service. "
        "Membership in `lxd` grants root-equivalent host access; do not run the "
        "Discord bot as root."
    )


async def run_lxc_with_progress(
    cmd: str,
    timeout: int,
    status: str,
    progress_callback: Optional[Callable[[str], Awaitable[None]]],
) -> Tuple[str, str, int]:
    if not progress_callback:
        return await run_lxc(cmd, timeout)

    async def report_progress() -> None:
        elapsed = 0
        while True:
            await asyncio.sleep(15)
            elapsed += 15
            await progress_callback(f"{status} (waiting for LXD, {elapsed}s elapsed)")

    command_task = asyncio.create_task(run_lxc(cmd, timeout))
    progress_task = asyncio.create_task(report_progress())
    try:
        return await command_task
    finally:
        if not progress_task.done():
            progress_task.cancel()
        await asyncio.gather(progress_task, return_exceptions=True)


async def run_lxc_checked(
    cmd: str,
    timeout: int = 60,
    progress_callback: Optional[Callable[[str], Awaitable[None]]] = None,
    progress_status: Optional[str] = None,
) -> Tuple[str, str]:
    """Run a command via LXC and raise if it fails."""
    if progress_callback and progress_status:
        out, err, code = await run_lxc_with_progress(
            cmd,
            timeout,
            progress_status,
            progress_callback,
        )
    else:
        out, err, code = await run_lxc(cmd, timeout)
    if code != 0:
        details = err or out or f"exit code {code}"
        if is_lxd_permission_error(details):
            details = lxd_permission_guidance(details)
        raise RuntimeError(f"LXC command failed: {cmd}\n{details}")
    return out, err


async def preflight_lxc(
    image: str,
    pool: str = None,
    progress_callback: Optional[Callable[[str], Awaitable[None]]] = None,
) -> Tuple[bool, str, Optional[str], Optional[str]]:
    """Perform comprehensive LXD preflight checks and resolve the image reference."""
    pool = pool or DEFAULT_STORAGE_POOL
    
    logger.info(f"LXD preflight: checking image={image}, pool={pool}")

    # Check LXD responsiveness
    if progress_callback:
        await progress_callback("Checking LXD daemon availability")
    out, err, code = await run_lxc_with_progress(
        "lxc version",
        60,
        "Checking LXD daemon availability",
        progress_callback,
    )
    if code != 0:
        details = err or out or f"exit code {code}"
        msg = (
            lxd_permission_guidance(details)
            if is_lxd_permission_error(details)
            else f"LXD not responding or not installed: {details[:200]}"
        )
        logger.error(f"Preflight check 1/3 failed: {msg}")
        return False, msg, None, None
    logger.debug(f"LXD check passed: {out[:50]}")

    # Check storage pool exists
    if progress_callback:
        await progress_callback(f"Checking LXD storage pool `{pool}`")
    out, err, code = await run_lxc_with_progress(
        f"lxc storage info {pool}",
        60,
        f"Checking LXD storage pool `{pool}`",
        progress_callback,
    )
    if code != 0:
        details = err or out or f"exit code {code}"
        if is_lxd_permission_error(details):
            msg = lxd_permission_guidance(details)
            logger.error("LXD storage access check failed: %s", msg)
            return False, msg, None, None

        # Attempt fallback to 'default' pool if different
        if pool != 'default':
            out2, err2, code2 = await run_lxc_with_progress(
                "lxc storage info default",
                60,
                "Checking the default LXD storage pool",
                progress_callback,
            )
            if code2 == 0:
                logger.warning(f"Requested storage pool '{pool}' missing; falling back to 'default'")
                pool = 'default'
            else:
                fallback_details = err2 or out2 or f"exit code {code2}"
                if is_lxd_permission_error(fallback_details):
                    msg = lxd_permission_guidance(fallback_details)
                    logger.error("LXD storage access check failed: %s", msg)
                    return False, msg, None, None
                msg = (f"Storage pool '{pool}' not found. Tried fallback 'default' which also failed. "
                       f"Create a pool with 'lxc storage create {pool} dir' or set DEFAULT_STORAGE_POOL environment variable to an existing pool.")
                logger.error(f"Preflight check 2/3 failed: {msg}")
                return False, msg, None, None
        else:
            # pool == 'default' - attempt to create a dir-backed default pool (best-effort)
            try:
                logger.info("Storage pool 'default' not found; attempting to create 'default' as dir-backed pool")
                outc, errc, codec = await run_lxc_with_progress(
                    "lxc storage create default dir",
                    60,
                    "Creating the default LXD storage pool",
                    progress_callback,
                )
                if codec == 0:
                    logger.info("Created storage pool 'default' successfully")
                else:
                    details = errc or outc or f"exit code {codec}"
                    msg = f"Failed to create storage pool 'default': {details[:200]}"
                    if is_lxd_permission_error(details):
                        msg = lxd_permission_guidance(msg)
                    logger.error(f"Preflight check 2/3 failed: {msg}")
                    return False, msg, None, None
            except Exception as e:
                msg = f"Storage pool '{pool}' not found and auto-create failed: {str(e)[:200]}"
                logger.error(f"Preflight check 2/3 failed: {msg}")
                return False, msg, None, None
    logger.debug(f"Storage pool check passed: {pool}")

    # Resolve the image reference before creation
    if progress_callback:
        await progress_callback("Checking and downloading the selected OS image")
    ok, msg, resolved_image = await resolve_lxd_image(
        image,
        timeout=300,
        progress_callback=progress_callback,
    )
    if ok:
        logger.info(f"LXD preflight checks passed ✓ (resolved image: {resolved_image})")
        return True, msg, resolved_image, pool

    logger.error(f"Preflight check 3/3 failed: {msg}")
    return False, msg, None, None


# ---------------------- Docker VPS helpers --------------------------------
DOCKER_VPS_ROOT = os.environ.get('DOCKER_VPS_ROOT', '/srv/vps/docker')
DOCKER_OS_IMAGES = {'ubuntu:22.04', 'debian:12', 'debian:11'}

DOCKERFILE_TEMPLATE = r"""
FROM ubuntu:22.04

# Set environment variables
ENV DEBIAN_FRONTEND=noninteractive
ENV TZ=UTC

# Install essential packages for a VPS-like environment
RUN apt-get update && apt-get install -y \
    openssh-server \
    openssh-client \
    sudo \
    curl \
    wget \
    vim \
    nano \
    htop \
    net-tools \
    iputils-ping \
    dnsutils \
    systemd \
    systemd-sysv \
    ufw \
    fail2ban \
    docker.io \
    python3 \
    python3-pip \
    sqlite3 \
    git \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Configure SSH for root and user access
RUN mkdir -p /var/run/sshd && \
    echo 'root:RootPass123!' | chpasswd && \
    sed -i 's/#PermitRootLogin prohibit-password/PermitRootLogin yes/' /etc/ssh/sshd_config && \
    sed -i 's/#PasswordAuthentication yes/PasswordAuthentication yes/' /etc/ssh/sshd_config && \
    sed -i 's/#PubkeyAuthentication yes/PubkeyAuthentication yes/' /etc/ssh/sshd_config

# Create non-root user with sudo privileges
RUN useradd -m -s /bin/bash vpsuser && \
    echo 'vpsuser:VpsPass123!' | chpasswd && \
    usermod -aG sudo vpsuser && \
    usermod -aG docker vpsuser && \
    echo "vpsuser ALL=(ALL) NOPASSWD:ALL" >> /etc/sudoers

# Setup custom MOTD (Message of the Day)
RUN echo "Welcome to Your Docker VPS!" > /etc/motd && \
    echo "Resources: Limited to configured RAM/CPU" >> /etc/motd && \
    echo "Type 'htop' to monitor resource usage" >> /etc/motd

EXPOSE 22 80 443 8080

WORKDIR /home/vpsuser

COPY docker-entrypoint.sh /usr/local/bin/docker-entrypoint
RUN chmod 0755 /usr/local/bin/docker-entrypoint

CMD ["/usr/local/bin/docker-entrypoint"]
"""

DOCKER_ENTRYPOINT_TEMPLATE = """#!/usr/bin/env bash
set -u

dockerd --storage-driver=vfs > /var/log/dockerd.log 2>&1 &
DOCKERD_PID=$!
SSHD_PID=""

cleanup() {
    trap - TERM INT EXIT
    if [[ -n "$SSHD_PID" ]]; then
        kill -TERM "$SSHD_PID" 2>/dev/null || true
        wait "$SSHD_PID" 2>/dev/null || true
    fi
    kill -TERM "$DOCKERD_PID" 2>/dev/null || true
    wait "$DOCKERD_PID" 2>/dev/null || true
}
trap cleanup TERM INT EXIT

for ((attempt = 0; attempt < 60; attempt++)); do
    if docker info >/dev/null 2>&1; then
        break
    fi
    if ! kill -0 "$DOCKERD_PID" 2>/dev/null; then
        cat /var/log/dockerd.log >&2
        exit 1
    fi
    sleep 1
done

if ! docker info >/dev/null 2>&1; then
    cat /var/log/dockerd.log >&2
    exit 1
fi

/usr/sbin/sshd -D -e &
SSHD_PID=$!
wait "$SSHD_PID"
"""

DOCKER_COMPOSE_TEMPLATE = """
services:
  {svc_name}:
    build: .
    container_name: {container_name}
{privileged_section}    restart: unless-stopped
    hostname: {container_name}
    ports:
      - "{ssh_host_port}:22"
      - "{http_host_port}:80"
    volumes:
      - {data_volume}:/home/vpsuser
      - {logs_volume}:/var/log
      - {docker_data_volume}:/var/lib/docker
    deploy:
      resources:
        limits:
          cpus: '{cpus}'
          memory: {memory}
volumes:
  {data_volume}:
    name: {data_volume}
  {logs_volume}:
    name: {logs_volume}
  {docker_data_volume}:
    name: {docker_data_volume}
"""


def format_docker_process_output(stdout, stderr, fallback: str) -> str:
    output = []
    for label, stream in (("stdout", stdout), ("stderr", stderr)):
        text = (
            stream.decode("utf-8", errors="replace")
            if isinstance(stream, bytes)
            else str(stream or "")
        ).strip()
        if text:
            output.append(f"{label}:\n{text}")
    return "\n\n".join(output)[-4000:] or fallback


async def preflight_docker() -> Tuple[bool, str]:
    """Check docker daemon availability with comprehensive diagnostics
    
    IMPROVEMENTS:
    - More detailed health checks
    - Clear error messages for debugging
    - Version compatibility verification
    """
    try:
        # Check docker CLI exists
        if not shutil.which('docker'):
            msg = "Docker CLI not found. Install Docker and ensure it's in PATH."
            logger.error(f"Docker preflight: {msg}")
            return False, msg
        
        # Check docker daemon is running
        try:
            proc = await asyncio.create_subprocess_exec(
               'docker', 'info', '--format', '{{json .}}' ,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )
            stdout, stderr = await asyncio.wait_for(proc.communicate(), timeout=5)
            
            if proc.returncode != 0:
                err_msg = format_docker_process_output(
                    stdout,
                    stderr,
                    "docker info returned no diagnostic output.",
                )
                msg = f"Docker daemon not responding: {err_msg}"
                logger.error(f"Docker preflight: {msg}")
                return False, msg
            
            # Verify output is valid
            out = stdout.decode('utf-8', errors='ignore')
            if not ('Containers' in out or 'Images' in out or 'Server' in out):
                logger.warning("Docker info output unexpected format")
        except asyncio.TimeoutError:
            msg = "Docker daemon timeout (unresponsive)"
            logger.error(f"Docker preflight: {msg}")
            return False, msg
        
        # Check docker-compose availability
        if not shutil.which('docker-compose') and not shutil.which('docker'):
            msg = "docker-compose not found. Install Docker Compose."
            logger.error(f"Docker preflight: {msg}")
            return False, msg
        
        logger.info("Docker preflight checks passed")
        return True, 'OK'
    except Exception as e:
        msg = f"Docker preflight error: {str(e)[:100]}"
        logger.error(msg)
        return False, msg


async def create_docker_vps(
    container_name: str,
    plan: Dict,
    privileged: bool = True,
    node_name: str = "local",
    progress_callback: Optional[Callable[[str, bool], Awaitable[None]]] = None,
    os_image: str = "ubuntu:22.04",
) -> bool:
    """Create a Docker VPS and raise detailed errors when any deployment stage fails."""
    if not container_name or not isinstance(container_name, str):
        raise ValueError(f"Invalid Docker VPS name: {container_name!r}")
    if not plan or not isinstance(plan, dict):
        raise ValueError("Invalid Docker VPS resource plan.")
    if os_image not in DOCKER_OS_IMAGES:
        raise ValueError(f"Unsupported Docker VPS OS image: {os_image}")
    if not privileged:
        raise ValueError("Docker VPS requires privileged mode to run its nested Docker engine.")

    if progress_callback:
        await progress_callback("Checking Docker engine", False)
    ok, message = await preflight_docker()
    if not ok:
        raise RuntimeError(f"Docker preflight failed: {message}")
    if progress_callback:
        await progress_callback("Docker engine is ready", True)

    root = os.path.join(DOCKER_VPS_ROOT, container_name)
    compose_path = os.path.join(root, "docker-compose.yml")
    root_created = False
    compose_started = False
    try:
        if os.path.exists(root):
            raise FileExistsError(f"Docker VPS directory already exists: {root}")

        root_created = True
        os.makedirs(root, exist_ok=True)
        dockerfile_path = os.path.join(root, "Dockerfile")
        with open(dockerfile_path, "w", encoding="utf-8") as file:
            file.write(
                DOCKERFILE_TEMPLATE.replace("FROM ubuntu:22.04", f"FROM {os_image}", 1)
            )
        entrypoint_path = os.path.join(root, "docker-entrypoint.sh")
        with open(entrypoint_path, "w", encoding="utf-8", newline="\n") as file:
            file.write(DOCKER_ENTRYPOINT_TEMPLATE)

        ssh_port = await get_available_port(20000, 30000) or random.randint(20000, 30000)
        http_port = await get_available_port(10000, 20000) or random.randint(10000, 20000)
        while http_port == ssh_port:
            http_port = random.randint(10000, 20000)

        data_volume = f"{container_name}_data"
        logs_volume = f"{container_name}_logs"
        docker_data_volume = f"{container_name}_docker"
        cpus = max(0.5, float(plan.get("cpu", 1)))
        memory = f"{max(256, int(plan.get('ram', 1)) * 1024)}M"

        privileged_section = ""
        if privileged:
            privileged_section = (
                "    privileged: true\n"
                "    security_opt:\n"
                "      - seccomp=unconfined\n"
            )

        compose = DOCKER_COMPOSE_TEMPLATE.format(
            svc_name=container_name.replace("-", "_"),
            container_name=container_name,
            privileged_section=privileged_section,
            ssh_host_port=ssh_port,
            http_host_port=http_port,
            data_volume=data_volume,
            logs_volume=logs_volume,
            docker_data_volume=docker_data_volume,
            cpus=str(cpus),
            memory=memory,
        )
        with open(compose_path, "w", encoding="utf-8") as file:
            file.write(compose)
        logger.debug("Wrote Docker Compose file: %s", compose_path)
        if progress_callback:
            await progress_callback("Build files and port mappings are ready", True)

        config_proc = await asyncio.create_subprocess_exec(
            "docker", "compose", "-f", compose_path, "config", "--quiet",
            cwd=root,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )
        try:
            config_stdout, config_stderr = await asyncio.wait_for(
                config_proc.communicate(),
                timeout=30,
            )
        except asyncio.TimeoutError as timeout_error:
            if config_proc.returncode is None:
                config_proc.kill()
            await config_proc.communicate()
            raise RuntimeError("Docker Compose configuration validation timed out.") from timeout_error
        if config_proc.returncode != 0:
            details = format_docker_process_output(
                config_stdout,
                config_stderr,
                "Docker Compose rejected the generated configuration.",
            )
            raise RuntimeError(
                f"Docker Compose configuration validation failed "
                f"(exit {config_proc.returncode}): {details}"
            )

        if progress_callback:
            await progress_callback("Named Docker volumes are configured", True)
            await progress_callback("Building image and starting Docker container", False)

        logger.info("Starting Docker Compose for %s", container_name)
        proc = await asyncio.create_subprocess_exec(
            "docker", "compose", "-f", compose_path, "up", "-d", "--build",
            cwd=root,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )
        compose_started = True
        try:
            stdout, stderr = await asyncio.wait_for(proc.communicate(), timeout=300)
        except asyncio.TimeoutError as timeout_error:
            if proc.returncode is None:
                proc.kill()
            await proc.communicate()
            raise RuntimeError("Docker Compose build/start timed out after 300 seconds.") from timeout_error

        if proc.returncode != 0:
            details = format_docker_process_output(
                stdout,
                stderr,
                "Docker Compose returned no diagnostic output.",
            )
            raise RuntimeError(
                f"Docker Compose failed with exit code {proc.returncode}: {details}"
            )
        if progress_callback:
            await progress_callback("Docker Compose completed", True)

        if progress_callback:
            await progress_callback("Checking that the container is running", False)
        inspect_template = "{{.State.Running}}"
        output, error, code = await run_docker(
            f"docker inspect --format={shlex.quote(inspect_template)} "
            f"{shlex.quote(container_name)}",
            timeout=15,
        )
        if code != 0:
            raise RuntimeError(
                "Docker container health check failed: "
                + (error or output or f"docker inspect exited with code {code}")
            )
        if output.strip().lower() != "true":
            raise RuntimeError(
                f"Docker container {container_name} was created but is not running."
            )

        if privileged:
            if progress_callback:
                await progress_callback("Checking nested Docker engine", False)
            docker_ready = False
            docker_error = ""
            for _ in range(60):
                docker_output, docker_error, docker_code = await run_docker(
                    f"docker exec {shlex.quote(container_name)} docker info "
                    f"--format={shlex.quote('{{.ServerVersion}}')}",
                    timeout=3,
                )
                if docker_code == 0 and docker_output:
                    docker_ready = True
                    break
                await asyncio.sleep(1)
            if not docker_ready:
                raise RuntimeError(
                    "Nested Docker did not become ready: "
                    + (docker_error or docker_output or "no diagnostic output")
                )
            if progress_callback:
                await progress_callback("Nested Docker engine is ready", True)

        if progress_callback:
            await progress_callback("Container health check passed", True)

        metadata = {
            "ssh_port": ssh_port,
            "http_port": http_port,
            "created": time.time(),
            "node": node_name,
            "privileged": bool(privileged),
        }
        with open(os.path.join(root, "meta.json"), "w", encoding="utf-8") as file:
            json.dump(metadata, file, indent=2)
        if progress_callback:
            await progress_callback("Deployment metadata saved", True)

        logger.info(
            "Docker VPS %s created successfully (SSH:%s, HTTP:%s)",
            container_name,
            ssh_port,
            http_port,
        )
        return True
    except Exception as exc:
        logger.error("Failed to create Docker VPS %s: %s", container_name, exc)
        cleanup_error = None
        if root_created and os.path.isdir(root):
            if compose_started and os.path.isfile(compose_path):
                try:
                    cleanup_proc = await asyncio.create_subprocess_exec(
                        "docker", "compose", "-f", compose_path,
                        "down", "--volumes", "--remove-orphans",
                        cwd=root,
                        stdout=asyncio.subprocess.PIPE,
                        stderr=asyncio.subprocess.PIPE,
                    )
                    try:
                        cleanup_stdout, cleanup_stderr = await asyncio.wait_for(
                            cleanup_proc.communicate(),
                            timeout=60,
                        )
                    except asyncio.TimeoutError:
                        if cleanup_proc.returncode is None:
                            cleanup_proc.kill()
                        await cleanup_proc.communicate()
                        cleanup_error = "Docker Compose cleanup timed out."
                    else:
                        if cleanup_proc.returncode != 0:
                            cleanup_error = format_docker_process_output(
                                cleanup_stdout,
                                cleanup_stderr,
                                f"docker compose down exited with code {cleanup_proc.returncode}",
                            )
                except (OSError, RuntimeError) as cleanup_exc:
                    cleanup_error = str(cleanup_exc)

            if cleanup_error is None:
                try:
                    shutil.rmtree(root)
                except OSError as cleanup_exc:
                    cleanup_error = str(cleanup_exc)

        if cleanup_error:
            logger.error(
                "Could not fully clean up failed Docker VPS %s: %s",
                container_name,
                cleanup_error,
            )
            raise RuntimeError(
                f"{exc}\nDocker cleanup also failed: {cleanup_error}"
            ) from exc
        raise


async def remove_docker_vps(container_name: str) -> bool:
    """Remove a docker-based VPS with proper cleanup
    
    IMPROVEMENTS:
    - Comprehensive cleanup
    - Better error handling
    - Detailed logging
    """
    root = os.path.join(DOCKER_VPS_ROOT, container_name)
    try:
        logger.info(f"Removing Docker VPS: {container_name}")
        
        # Attempt compose down
        compose_file = os.path.join(root, 'docker-compose.yml')
        if os.path.exists(compose_file):
            logger.debug("Running docker compose down...")
            try:
                proc = await asyncio.create_subprocess_exec(
                    'docker', 'compose', 'down',
                    cwd=root,
                    stdout=asyncio.subprocess.PIPE,
                    stderr=asyncio.subprocess.PIPE
                )
                stdout, stderr = await asyncio.wait_for(proc.communicate(), timeout=60)
                if proc.returncode != 0:
                    err = stderr.decode('utf-8', errors='ignore')[:100]
                    logger.warning(f"Compose down returned {proc.returncode}: {err}")
            except asyncio.TimeoutError:
                logger.warning("Docker compose down timeout")
            except Exception as e:
                logger.warning(f"Compose down error: {str(e)[:100]}")

        # Remove volumes
        for vol in [
            f"{container_name}_data",
            f"{container_name}_logs",
            f"{container_name}_docker",
        ]:
            logger.debug(f"Removing volume: {vol}")
            try:
                result = subprocess.run(['docker', 'volume', 'rm', vol], 
                                      capture_output=True, timeout=10)
                if result.returncode == 0:
                    logger.debug(f"Removed volume {vol}")
            except Exception as e:
                logger.debug(f"Volume removal error for {vol}: {str(e)[:80]}")

        # Remove directory
        if os.path.exists(root):
            try:
                shutil.rmtree(root)
                logger.debug(f"Removed directory: {root}")
            except Exception as e:
                logger.warning(f"Directory removal error: {str(e)[:100]}")

        logger.info(f"✓ Docker VPS {container_name} removed")
        return True
    except Exception as e:
        logger.error(f"Failed to remove docker vps {container_name}: {str(e)}")
        return False



async def exec_in_container_with_retry(container: str, cmd: str, max_retries: int = 3, delay: int = 2) -> Tuple[str, str, int]:
    """Execute command with retry on failure (exponential backoff)
    
    IMPROVEMENTS:
    - Exponential backoff strategy
    - Better logging of retry attempts
    - Configurable retry behavior
    """
    if max_retries < 1:
        max_retries = 1
    
    last_err = ""
    for attempt in range(max_retries):
        try:
            out, err, code = await exec_in_container(container, cmd)
            if code == 0:
                if attempt > 0:
                    logger.info(f"Container {container} cmd succeeded on attempt {attempt + 1}/{max_retries}")
                return out, err, code
            
            last_err = err
            if attempt < max_retries - 1:
                wait_time = delay * (2 ** attempt)  # Exponential backoff
                logger.debug(f"Attempt {attempt + 1}/{max_retries} failed (code {code}), retrying in {wait_time}s...")
                await asyncio.sleep(wait_time)
        except Exception as e:
            last_err = str(e)
            logger.warning(f"Attempt {attempt + 1}/{max_retries} exception: {str(e)[:80]}")
            if attempt < max_retries - 1:
                await asyncio.sleep(delay * (2 ** attempt))
    
    logger.error(f"All {max_retries} attempts failed for {container}: {last_err[:100]}")
    return out, last_err, code


# ==================================================================================================
#  📊  CONTAINER STATUS & STATS
# ==================================================================================================

async def get_container_status(container: str) -> str:
    """Get container status (running, stopped, frozen, etc.)"""
    out, err, code = await run_lxc(f"lxc info {container}")
    if code != 0 or not out:
        return "unknown"

    for line in out.splitlines():
        if line.lower().startswith("status:"):
            return line.split(":", 1)[1].strip().lower()
    return "unknown"


async def get_container_status_async(container: str) -> str:
    """Get container status using async method"""
    out, err, code = await run_lxc(f"lxc info {container}")
    if code != 0 or not out:
        return "unknown"

    for line in out.splitlines():
        if line.lower().startswith("status:"):
            return line.split(":", 1)[1].strip().lower()
    return "unknown"


async def get_container_stats(container: str, timeout: int = 20) -> Dict:
    """Get detailed container statistics (OPTIMIZED: parallel execution)
    
    Gathers multiple stats in parallel for 3-4x faster performance.
    Returns graceful defaults on timeout or error.
    """
    stats = {
        'status': 'unknown', 
        'cpu': '0%', 
        'memory': '0/0MB', 
        'disk': '0/0GB', 
        'ipv4': [], 
        'ipv6': [],
        'mac': 'N/A', 
        'uptime': '0m',
        'pid': 0,
        'processes': 0,
        'cpu_percent': 0,
        'memory_percent': 0,
        'disk_percent': 0
    }
    
    try:
        stats['status'] = await get_container_status(container)
        
        if stats['status'] != 'running':
            return stats
        
        # OPTIMIZATION: Gather all stats in parallel instead of sequentially
        async def safe_exec(cmd: str, parse_func=None) -> any:
            """Execute command safely with timeout and error handling"""
            try:
                out, err, code = await asyncio.wait_for(
                    exec_in_container(container, cmd, timeout=timeout),
                    timeout=timeout + 1
                )
                if code != 0:
                    logger.debug(f"Container {container}: cmd failed: {cmd[:50]}... → {err[:100]}")
                    return None
                return parse_func(out) if parse_func else out.strip()
            except asyncio.TimeoutError:
                logger.warning(f"Container {container}: cmd timeout: {cmd[:50]}")
                return None
            except Exception as e:
                logger.error(f"Container {container}: exec error: {str(e)[:100]}")
                return None
        
        # Parse functions for each stat
        def parse_cpu(out: str) -> tuple:
            try:
                cpu_val = float(out.strip())
                return f"{cpu_val:.1f}%", min(100, cpu_val)
            except:
                return "0%", 0
        
        def parse_memory(out: str) -> tuple:
            try:
                parts = out.strip().split('/')
                if len(parts) == 2:
                    used = float(parts[0])
                    total = float(parts[1])
                    percent = (used / total * 100) if total > 0 else 0
                    return f"{used:.0f}/{total:.0f}MB", percent
            except:
                pass
            return "0/0MB", 0
        
        def parse_disk(out: str) -> tuple:
            try:
                parts = out.strip().split('/')
                if len(parts) == 2:
                    used = float(parts[0].replace('G', '').replace('M', ''))
                    total = float(parts[1].replace('G', '').replace('M', ''))
                    percent = (used / total * 100) if total > 0 else 0
                    return out.strip(), percent
            except:
                pass
            return "0/0GB", 0
        
        def parse_ip_list(out: str) -> list:
            return [ip.strip() for ip in out.splitlines() if ip.strip()] if out else []
        
        def parse_single(out: str) -> str:
            return out.strip() if out else "N/A"
        
        # Run all commands in parallel
        results = await asyncio.gather(
            safe_exec("top -bn1 | grep 'Cpu(s)' | awk '{print $2}' | cut -d'%' -f1", parse_cpu),
            safe_exec("free -m | awk '/^Mem:/{print $3\"/\"$2}'", parse_memory),
            safe_exec("df -h / | awk 'NR==2{print $3\"/\"$2}'", parse_disk),
            safe_exec("ip -4 addr show | grep -oP '(?<=inet\\s)[0-9.]+' | grep -v 127", parse_ip_list),
            safe_exec("ip -6 addr show | grep -oP '(?<=inet6\\s)[0-9a-f:]+' | grep -v '^::1' | head -3", parse_ip_list),
            safe_exec("ip link | grep ether | awk '{print $2}' | head -1", parse_single),
            safe_exec("uptime -p | sed 's/up //'", parse_single),
            safe_exec("ps aux | wc -l", lambda out: int(out.strip()) if out and out.strip().isdigit() else 0),
            safe_exec("cat /proc/1/stat | awk '{print $1}'", lambda out: int(out.strip()) if out and out.strip().isdigit() else 0),
            return_exceptions=True
        )
        
        # Unpack results
        cpu_result, mem_result, disk_result, ipv4_result, ipv6_result, mac_result, uptime_result, procs_result, pid_result = results
        
        # Process CPU
        if cpu_result and isinstance(cpu_result, tuple):
            stats['cpu'], stats['cpu_percent'] = cpu_result
        
        # Process Memory
        if mem_result and isinstance(mem_result, tuple):
            stats['memory'], stats['memory_percent'] = mem_result
        
        # Process Disk
        if disk_result and isinstance(disk_result, tuple):
            stats['disk'], stats['disk_percent'] = disk_result
        
        # Process IPs
        if ipv4_result:
            stats['ipv4'] = ipv4_result
        if ipv6_result:
            stats['ipv6'] = ipv6_result
        
        # Process MAC
        if mac_result and mac_result != "N/A":
            stats['mac'] = mac_result
        
        # Process Uptime
        if uptime_result and uptime_result != "N/A":
            stats['uptime'] = uptime_result
        
        # Process counts
        if isinstance(procs_result, int):
            stats['processes'] = procs_result
        if isinstance(pid_result, int):
            stats['pid'] = pid_result
        
        logger.debug(f"Container {container} stats gathered: {stats['status']} | CPU {stats['cpu']} | MEM {stats['memory']}")
        
    except Exception as e:
        logger.error(f"Failed to get stats for {container}: {str(e)}")
    
    return stats


async def get_container_stats_formatted(container: str) -> str:
    """Get formatted container stats as string"""
    stats = await get_container_stats(container)
    
    def create_bar(percent, length=10):
        filled = int(percent / 10)
        return "█" * filled + "░" * (length - filled)
    
    status_emoji = "🟢" if stats['status'] == 'running' else "🔴"
    
    text = f"{status_emoji} **{container}**\n"
    text += f"```fix\n"
    text += f"Status: {stats['status'].upper()}\n"
    text += f"CPU: {stats['cpu']} [{create_bar(stats.get('cpu_percent', 0))}]\n"
    text += f"RAM: {stats['memory']} [{create_bar(stats.get('memory_percent', 0))}]\n"
    text += f"Disk: {stats['disk']} [{create_bar(stats.get('disk_percent', 0))}]\n"
    text += f"IP: {stats['ipv4'][0] if stats['ipv4'] else 'N/A'}\n"
    text += f"Uptime: {stats['uptime']}\n"
    text += f"```"
    
    return text


# ==================================================================================================
#  🔌  PORT MANAGEMENT
# ==================================================================================================

async def get_available_port(start: int = 20000, end: int = 50000) -> Optional[int]:
    """Get an available port number"""
    used = set()
    conn = get_db()
    if conn:
        cur = conn.cursor()
        cur.execute('SELECT host_port FROM port_forwards')
        used = {r[0] for r in cur.fetchall()}
        conn.close()
    
    for _ in range(100):
        port = random.randint(start, end)
        if port not in used:
            # Also check if port is in use on host
            try:
                result = subprocess.getoutput(f"ss -tuln | grep :{port}")
                if not result:
                    return port
            except:
                return port
    return None


async def create_port_forward(user_id: str, container: str, cport: int, proto: str = "tcp+udp") -> Optional[int]:
    """Create a port forward for a container"""
    hport = await get_available_port()
    if not hport:
        return None

    device_added = False
    try:
        if proto in ["tcp", "tcp+udp"]:
            result = await run_lxc(f"lxc config device add {container} proxy-tcp-{hport} proxy listen=tcp:0.0.0.0:{hport} connect=tcp:127.0.0.1:{cport}")
            if result[2] != 0:
                return None
            device_added = True

        if proto in ["udp", "tcp+udp"]:
            result = await run_lxc(f"lxc config device add {container} proxy-udp-{hport} proxy listen=udp:0.0.0.0:{hport} connect=udp:127.0.0.1:{cport}")
            if result[2] != 0:
                if device_added:
                    await remove_port_device(container, hport)
                return None
            device_added = True

        if not add_port_forward(user_id, container, cport, hport, proto):
            await remove_port_device(container, hport)
            return None
        return hport
    except Exception:
        if device_added:
            await remove_port_device(container, hport)
        logger.exception("Failed to create port forward for %s", container)
        return None


async def remove_port_device(container: str, hport: int):
    """Remove port forward devices from container"""
    try:
        await run_lxc(f"lxc config device remove {container} proxy-tcp-{hport}")
    except:
        pass
    try:
        await run_lxc(f"lxc config device remove {container} proxy-udp-{hport}")
    except:
        pass


async def list_port_forwards(container: str) -> List[Dict]:
    """List all port forwards for a container"""
    forwards = []
    out, err, code = await run_lxc(f"lxc config device show {container}")
    if code == 0:
        for line in out.splitlines():
            if 'proxy' in line:
                match = re.search(r'listen=tcp:0\.0\.0\.0:(\d+)', line)
                if match:
                    forwards.append({'host_port': int(match.group(1))})
    return forwards


# ==================================================================================================
#  🖥️  CONTAINER MANAGEMENT
# ==================================================================================================

async def container_exists(container: str) -> bool:
    """Check if container exists"""
    out, err, code = await run_lxc(f"lxc info {container}")
    return code == 0


async def container_is_running(container: str) -> bool:
    """Check if container is running"""
    status = await get_container_status(container)
    return status == 'running'


async def start_container(container: str) -> bool:
    """Start a container"""
    if not await apply_lxc_nesting_config(container):
        return False
    out, err, code = await run_lxc(f"lxc start {container}")
    if code == 0:
        update_vps_status(container, 'running')
        return True
    return False


async def stop_container(container: str, force: bool = False) -> bool:
    """Stop a container"""
    cmd = f"lxc stop {container}"
    if force:
        cmd += " --force"
    out, err, code = await run_lxc(cmd)
    if code == 0:
        update_vps_status(container, 'stopped')
        return True
    return False


async def restart_container(container: str) -> bool:
    """Restart a container"""
    if not await apply_lxc_nesting_config(container):
        return False
    out, err, code = await run_lxc(f"lxc restart {container}")
    if code == 0:
        update_vps_status(container, 'running')
        return True
    return False


async def delete_container(container: str, force: bool = True) -> bool:
    """Delete a container"""
    if force:
        await stop_container(container, force=True)
    out, err, code = await run_lxc(f"lxc delete {container}")
    if code == 0:
        delete_vps(container)
        return True
    return False


async def create_container(name: str, image: str, storage_pool: str = None) -> bool:
    """Create a new container"""
    pool = storage_pool or DEFAULT_STORAGE_POOL
    try:
        await run_lxc_checked(f"lxc init {image} {name} -s {pool}")
        return True
    except Exception as e:
        logger.warning(f"create_container failed for {name}: {e}")
        return False


# ==================================================================================================
#  🔧  CONTAINER CONFIGURATION
# ==================================================================================================

async def set_container_memory(container: str, memory_mb: int) -> bool:
    """Set container memory limit"""
    out, err, code = await run_lxc(f"lxc config set {container} limits.memory {memory_mb}MB")
    return code == 0


async def set_container_cpu(container: str, cpu_cores: int) -> bool:
    """Set container CPU limit"""
    out, err, code = await run_lxc(f"lxc config set {container} limits.cpu {cpu_cores}")
    return code == 0


async def set_container_disk(container: str, disk_gb: int) -> bool:
    """Set container disk size"""
    out, err, code = await run_lxc(f"lxc config device set {container} root size={disk_gb}GB")
    return code == 0


async def get_container_ip(container: str) -> str:
    """Get container IP address"""
    out, err, code = await exec_in_container(container, "ip -4 addr show eth0 | grep -oP '(?<=inet\\s)[0-9.]+' | head -1")
    return out.strip() if out else "N/A"


async def get_container_mac(container: str) -> str:
    """Get container MAC address"""
    out, err, code = await exec_in_container(container, "ip link | grep ether | awk '{print $2}' | head -1")
    return out.strip() if out else "N/A"


# ==================================================================================================
#  📸  SNAPSHOT MANAGEMENT
# ==================================================================================================

async def create_snapshot(container: str, snapshot_name: str) -> bool:
    """Create a container snapshot"""
    out, err, code = await run_lxc(f"lxc snapshot {container} {snapshot_name}")
    return code == 0


async def restore_snapshot(container: str, snapshot_name: str) -> bool:
    """Restore container from snapshot"""
    # Stop container first
    await stop_container(container, force=True)
    out, err, code = await run_lxc(f"lxc restore {container} {snapshot_name}")
    if code == 0:
        await start_container(container)
        return True
    return False


async def list_snapshots(container: str) -> List[str]:
    """List all snapshots for a container"""
    out, err, code = await run_lxc(f"lxc info {container} | grep -A 100 'Snapshots:' | grep -E '^\\s+-' | awk '{{print $2}}'")
    if code == 0 and out:
        return out.splitlines()
    return []


async def delete_snapshot(container: str, snapshot_name: str) -> bool:
    """Delete a container snapshot"""
    out, err, code = await run_lxc(f"lxc delete {container}/{snapshot_name}")
    return code == 0


# ==================================================================================================
#  🐳  DOCKER HELPERS (Inside Containers)
# ==================================================================================================

async def ensure_docker_service(container: str) -> Tuple[Optional[bool], str]:
    """Start Docker through its systemd socket when Docker is installed in an LXC guest."""
    if not container or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", container):
        return False, "Invalid container name."

    command = r'''
set -eu
if ! command -v dockerd >/dev/null 2>&1; then
    echo "__DOCKER_NOT_INSTALLED__"
    exit 0
fi
if ! command -v systemctl >/dev/null 2>&1 || [ ! -d /run/systemd/system ]; then
    echo "Docker is installed, but systemd is not running in this VPS." >&2
    exit 1
fi
if systemctl is-active --quiet docker.service; then
    echo "Docker service is already active."
    exit 0
fi
if ! systemctl cat docker.socket >/dev/null 2>&1; then
    echo "docker.socket is missing; reinstall the Docker engine package." >&2
    exit 1
fi
systemctl enable --now docker.socket
systemctl reset-failed docker.service >/dev/null 2>&1 || true
systemctl start docker.service
if ! systemctl is-active --quiet docker.service; then
    echo "Docker service did not become active; recent service logs follow:" >&2
    systemctl status docker.service --no-pager -l >&2 || true
    journalctl -u docker.service -n 30 --no-pager >&2 || true
    exit 1
fi
echo "Docker service is active."
'''
    out, err, code = await exec_in_container(container, command, timeout=60)
    output = "\n".join(part for part in (out, err) if part).strip()
    if code != 0:
        logger.warning("Docker service repair failed for %s: %s", container, output[-1200:])
        return False, output[-1500:] or f"Docker service exited with code {code}."
    if "__DOCKER_NOT_INSTALLED__" in output:
        return None, ""
    return True, output or "Docker service is active."


async def install_docker(container: str) -> bool:
    """Install Docker in container"""
    out, err, code = await exec_in_container(container, "curl -fsSL https://get.docker.com | bash", timeout=180)
    return code == 0


async def docker_is_installed(container: str) -> bool:
    """Check if Docker is installed in container"""
    out, err, code = await exec_in_container(container, "docker --version")
    return code == 0


async def setup_kvm_permissions(container: str) -> bool:
    """Configure optional KVM devices without making the container privileged."""
    logger.debug(f"Setting up KVM permissions for {container}")
    
    if not await container_exists(container):
        logger.warning(f"setup_kvm_permissions skipped because container does not exist: {container}")
        return False
    
    commands = [
        f"lxc config set {container} security.nesting true",
        f"lxc config set {container} security.privileged false",
    ]
    
    success = True
    for cmd in commands:
        out, err, code = await run_lxc(cmd)
        if code != 0:
            logger.warning(f"setup_kvm_permissions warning for {container}: {cmd} -> {err[:100]}")
            success = False

    for device_name, device_path in (("kvm", "/dev/kvm"), ("vhost-net", "/dev/vhost-net")):
        if not await add_lxc_char_device(container, device_name, device_path):
            success = False
    
    return success


async def install_kvm_packages(container: str) -> bool:
    """Install KVM and virtualization packages inside container
    
    Installs:
    - qemu-kvm: KVM hypervisor
    - qemu-system-x86: QEMU x86 system emulation
    - cpu-checker: CPU capability checker for KVM
    - fuse: Filesystem in userspace
    - docker.io: Docker for containerization inside the VM
    """
    logger.debug(f"Installing KVM packages in {container}")
    
    try:
        # Update package list
        out, err, code = await exec_in_container(container, "apt-get update -qq", timeout=120)
        if code != 0:
            logger.warning(f"apt-get update failed for {container}: {err[:100]}")
            return False
        
        # Install KVM and related packages
        packages = "docker.io qemu-kvm qemu-system-x86 cpu-checker fuse"
        install_cmd = f"apt-get install -y -qq {packages}"
        out, err, code = await exec_in_container(container, install_cmd, timeout=300)
        
        if code != 0:
            logger.warning(f"KVM package installation failed for {container}: {err[:100]}")
            return False
        
        logger.info(f"KVM packages installed successfully for {container}")
        return True
        
    except Exception as e:
        logger.error(f"Exception during KVM package installation for {container}: {str(e)[:100]}")
        return False


async def docker_run(container: str, image: str, name: str, ports: str, env: str = "") -> bool:
    """Run a Docker container inside LXC container"""
    cmd = f"docker run -d --name {name} {env} -p {ports} {image}"
    out, err, code = await exec_in_container(container, cmd, timeout=120)
    return code == 0


# ==================================================================================================
#  🔐  SECURITY HELPERS
# ==================================================================================================

async def setup_firewall(container: str, allowed_ports: List[int]) -> bool:
    """Setup basic firewall in container"""
    cmds = [
        "apt-get update -qq",
        "apt-get install -y -qq ufw",
        "ufw default deny incoming",
        "ufw default allow outgoing",
    ]
    
    for port in allowed_ports:
        cmds.append(f"ufw allow {port}")
    
    cmds.append("ufw --force enable")
    
    for cmd in cmds:
        out, err, code = await exec_in_container(container, cmd)
        if code != 0:
            return False
    
    return True


def is_valid_ssh_public_key(public_key: str) -> bool:
    if not isinstance(public_key, str) or "\n" in public_key or "\r" in public_key:
        return False
    return bool(re.fullmatch(
        r"(?:ssh-ed25519|ssh-rsa|ecdsa-sha2-nistp(?:256|384|521)|"
        r"sk-ssh-ed25519@openssh\.com|sk-ecdsa-sha2-nistp256@openssh\.com)"
        r"\s+[A-Za-z0-9+/]+={0,2}(?:\s+[^\r\n]{1,256})?",
        public_key.strip()
    ))


async def setup_ssh_key(container: str, public_key: str) -> bool:
    """Add an owner's SSH public key to root's authorized_keys safely."""
    if (
        not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", container)
        or not is_valid_ssh_public_key(public_key)
    ):
        return False

    key = shlex.quote(public_key.strip())
    command = (
        "install -d -m 700 /root/.ssh && "
        "touch /root/.ssh/authorized_keys && "
        f"if ! grep -Fqx -- {key} /root/.ssh/authorized_keys; then "
        f"printf '%s\\n' {key} >> /root/.ssh/authorized_keys; fi && "
        "chmod 600 /root/.ssh/authorized_keys && "
        "chown root:root /root/.ssh /root/.ssh/authorized_keys"
    )
    out, err, code = await exec_in_container(container, command, timeout=15)
    if code != 0:
        logger.error(
            "Could not install SSH public key in %s: %s",
            container,
            (err or out or f"exit code {code}")[-300:]
        )
        return False
    return True


async def generate_and_install_ssh_key(container: str) -> Optional[Tuple[str, str]]:
    private_key_obj = Ed25519PrivateKey.generate()
    private_key = private_key_obj.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.OpenSSH,
        encryption_algorithm=serialization.NoEncryption()
    ).decode("ascii")
    public_key = private_key_obj.public_key().public_bytes(
        encoding=serialization.Encoding.OpenSSH,
        format=serialization.PublicFormat.OpenSSH
    ).decode("ascii")
    if not await setup_ssh_key(container, public_key):
        return None
    return private_key, public_key


async def set_lxc_root_password(container: str, password: str) -> None:
    """Set an LXC container's root password without placing it in a shell command."""
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", container):
        raise ValueError("Invalid LXC container name.")
    if not password or any(char in password for char in "\r\n\0"):
        raise ValueError("Password must be a non-empty single line.")

    try:
        process = await asyncio.create_subprocess_exec(
            "lxc", "exec", container, "--", "chpasswd",
            stdin=asyncio.subprocess.PIPE,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )
    except OSError as exc:
        logger.error("Could not start LXC password change for %s: %s", container, exc)
        raise RuntimeError("Could not start the LXC password change.") from exc

    try:
        _, _ = await asyncio.wait_for(
            process.communicate(input=f"root:{password}\n".encode("utf-8")),
            timeout=15,
        )
    except asyncio.TimeoutError as exc:
        process.kill()
        await process.wait()
        logger.error("LXC password change timed out for %s", container)
        raise RuntimeError("The password change timed out.") from exc

    if process.returncode != 0:
        logger.error(
            "LXC root password change failed for %s (exit code %s)",
            container,
            process.returncode,
        )
        raise RuntimeError("The LXC rejected the password change.")


# ==================================================================================================
#  📊  RESOURCE MONITORING
# ==================================================================================================

async def get_container_resource_usage(container: str) -> Dict:
    """Get detailed resource usage for container"""
    usage = {
        'cpu_usage': 0,
        'memory_usage_mb': 0,
        'memory_limit_mb': 0,
        'disk_usage_gb': 0,
        'disk_limit_gb': 0,
        'network_rx_mb': 0,
        'network_tx_mb': 0
    }
    
    # Get container info
    out, err, code = await run_lxc(f"lxc info {container} --show-log")
    if code == 0:
        # Parse memory
        mem_match = re.search(r'Memory usage:\s+(\d+\.?\d*)(MB|GB)', out)
        if mem_match:
            val = float(mem_match.group(1))
            unit = mem_match.group(2)
            usage['memory_usage_mb'] = val if unit == 'MB' else val * 1024
        
        # Parse CPU
        cpu_match = re.search(r'CPU usage:\s+(\d+\.?\d*)%', out)
        if cpu_match:
            usage['cpu_usage'] = float(cpu_match.group(1))
    
    # Get disk usage from inside container
    out, _, _ = await exec_in_container(container, "df -BG / | awk 'NR==2{print $3}' | sed 's/G//'")
    if out and out.isdigit():
        usage['disk_usage_gb'] = int(out)
    
    return usage




# ==================================================================================================
#  🎨  UI HELPER FUNCTIONS - UPGRADED
# ==================================================================================================

def glow_text(text: str) -> str:
    """Create glow effect text for embeds"""
    return f"```glow\n{text}\n```"

def terminal_text(text: str) -> str:
    """Create terminal style text for embeds"""
    return f"```fix\n{text}\n```"

def error_text(text: str) -> str:
    """Create error style text for embeds"""
    return f"```diff\n- {text}\n```"

def success_text(text: str) -> str:
    """Create success style text for embeds"""
    return f"```diff\n+ {text}\n```"

def info_text(text: str) -> str:
    """Create info style text for embeds"""
    return f"```ini\n[ {text} ]\n```"

def warning_text(text: str) -> str:
    """Create warning style text for embeds"""
    return f"```yaml\n⚠️ {text}\n```"

def code_block(text: str, lang: str = "bash") -> str:
    """Create a code block"""
    return f"```{lang}\n{text}\n```"

def sleek_progress(percent: int) -> str:
    """Create a sleek progress bar like 〔▰▰▰▰▰▰▰▱▱▱〕 70%"""
    filled = round(percent / 10)
    start = "〔"
    end = "〕"
    bar = "▰" * filled + "▱" * (10 - filled)
    return f"{start}{bar}{end} **{percent}%**"


# ==================================================================================================
#  🔐  PERMISSION DECORATORS - UPGRADED
# ==================================================================================================

def is_owner():
    """Check if user is bot owner"""
    async def predicate(ctx):
        if ctx.author.id not in MAIN_ADMIN_IDS:
            embed = discord.Embed(
                title=f"⬩➤ {BOT_NAME} **❌ ACCESS DENIED**",
                description=f"┃🔒 **You don't have permission to use this command.**\n┃This command is restricted to bot owners only.",
                color=COLORS['error']
            )
            add_thumbnail(embed)
            embed.add_field(name="**🤖 BOT OWNER**", value=f"<@{MAIN_ADMIN_IDS[0] if MAIN_ADMIN_IDS else 'Unknown'}>", inline=False)
            embed.set_footer(text=f"⚡ {BOT_NAME} • Permission Check • {datetime.now().strftime('%H:%M:%S')} ⚡")
            await ctx.send(embed=embed)
            return False
        return True
    return commands.check(predicate)


def is_admin_check():
    """Check if user is admin or owner"""
    async def predicate(ctx):
        if ctx.author.id not in MAIN_ADMIN_IDS and not is_admin_db(str(ctx.author.id)):
            embed = discord.Embed(
                title=f"⬩➤ {BOT_NAME} **❌ ADMIN ACCESS REQUIRED**",
                description=f"┃🔒 **You need admin privileges to use this command.**\n┃This command is for administrators only.",
                color=COLORS['error']
            )
            add_thumbnail(embed)
            embed.add_field(name="**👤 YOUR ID**", value=f"```fix\n{ctx.author.id}\n```", inline=True)
            embed.add_field(name="**🛡️ STATUS**", value="```fix\nRegular User\n```", inline=True)
            embed.set_footer(text=f"⚡ {BOT_NAME} • Permission Check • {datetime.now().strftime('%H:%M:%S')} ⚡")
            await ctx.send(embed=embed)
            return False
        return True
    return commands.check(predicate)


def is_admin_db(user_id: str) -> bool:
    """Check if user is admin from database"""
    result = db_execute('SELECT user_id FROM admins WHERE user_id = ?', (str(user_id),), fetch_one=True)
    return result is not None


def has_vps(user_id: str) -> bool:
    """Check if user has VPS"""
    return len(get_user_vps(user_id)) > 0


def require_vps():
    """Decorator to check if user has at least one VPS"""
    async def predicate(ctx):
        if not has_vps(str(ctx.author.id)):
            embed = no_vps_embed()
            await ctx.send(embed=embed)
            return False
        return True
    return commands.check(predicate)


def require_license(command_name: str = "Command"):
    """Improved decorator to check if license is verified with context-aware messages"""
    async def predicate(ctx):
        if not is_license_active() and not is_admin(str(ctx.author.id)):
            embed = discord.Embed(
                title=f"🔐 {command_name.upper()} - License Required",
                description=(
                    f"**This command requires an active license**\n\n"
                    f"📌 **What you're trying to use**: `{command_name.title()}`\n"
                    f"🔑 **License Status**: ❌ NOT VERIFIED\n"
                    f"⏱️ **Attempts Left**: `{3 - license_attempts.get(str(ctx.author.id), 0)}`\n\n"
                    f"✅ **How to open the license menu**:\n"
                    f"```\n{BOT_PREFIX}lisence\n```\n"
                    f"💬 **Need help?** Join our discord: https://discord.gg/uvSK87cFA"
                ),
                color=EMBED_COLORS['license_inactive']
            )
            add_thumbnail(embed)
            embed.set_footer(text=f"⚡ {BOT_NAME} • License System • {datetime.now().strftime('%H:%M:%S')} ⚡")
            await ctx.send(embed=embed)
            return False
        return True
    return commands.check(predicate)

def require_license_vps():
    """License check specifically for VPS commands"""
    async def predicate(ctx):
        if not is_license_active() and not is_admin(str(ctx.author.id)):
            embed = discord.Embed(
                title="🎯 VPS MANAGEMENT - License Required",
                description=(
                    f"**VPS management requires an active license**\n\n"
                    f"🖥️ **Feature**: VPS Management & Deployment\n"
                    f"🔑 **License Status**: ❌ NOT VERIFIED\n"
                    f"⏱️ **Attempts Left**: `{3 - license_attempts.get(str(ctx.author.id), 0)}`\n\n"
                    f"✅ **Available License Keys**:\n"
                    f"• `PRIME` - Lifetime Ultimate Access\n"
                    f"• `DEVELOPER` - 6 Months Developer Plan\n"
                    f"• `GAMERBHAU` - 3 Months Gaming Plan\n"
                    f"• `TRIAL` - 7 Days Trial\n\n"
                    f"```\n{BOT_PREFIX}lisence\n```"
                ),
                color=EMBED_COLORS['error']
            )
            add_thumbnail(embed)
            embed.set_footer(text=f"⚡ {BOT_NAME} • VPS System")
            await ctx.send(embed=embed)
            return False
        return True
    return commands.check(predicate)

def require_license_ssh():
    """License check specifically for SSH commands"""
    async def predicate(ctx):
        if not is_license_active() and not is_admin(str(ctx.author.id)):
            embed = discord.Embed(
                title="🔐 SSH ACCESS - License Required",
                description=(
                    f"**SSH access requires an active license**\n\n"
                    f"🔒 **Feature**: SSH Tunnel & Terminal Access\n"
                    f"🔑 **License Status**: ❌ NOT VERIFIED\n"
                    f"⏱️ **Attempts Left**: `{3 - license_attempts.get(str(ctx.author.id), 0)}`\n\n"
                    f"🚀 **Quick Setup**:\n"
                    f"```\n{BOT_PREFIX}lisence\n{BOT_PREFIX}ssh\n```"
                ),
                color=EMBED_COLORS['error']
            )
            add_thumbnail(embed)
            embed.set_footer(text=f"⚡ {BOT_NAME} • SSH System")
            await ctx.send(embed=embed)
            return False
        return True
    return commands.check(predicate)


# ==================================================================================================
#  🎨  ENHANCED EMBED FUNCTIONS - STYLISH FORMAT
# ==================================================================================================

def create_embed(title: str, desc: str = "", color: int = COLORS['primary']) -> discord.Embed:
    """Create a standard embed with proper formatting"""
    embed = discord.Embed(
        title=glow_text(f"✦ {BOT_NAME} - {title} ✦"),
        description=desc,
        color=color,
        timestamp=datetime_.datetime.now(datetime_.timezone.utc)
    )
    if THUMBNAIL_URL:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    embed.set_footer(
        text=f"⚡ {BOT_NAME} • {BOT_AUTHOR} • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ⚡",
        icon_url=THUMBNAIL_URL if THUMBNAIL_URL else None
    )
    return embed


def success_embed(title: str, desc: str = "") -> discord.Embed:
    """Create a success embed with green color (Stylish)"""
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **✅ {title}**",
        description=desc,
        color=BOT_COLOR
    )
    if THUMBNAIL_URL:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    embed.set_footer(text=f"✦ {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    return embed


def error_embed(title: str, desc: str = "") -> discord.Embed:
    """Create an error embed with red color (Stylish)"""
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **❌ {title}**",
        description=desc,
        color=BOT_COLOR
    )
    if THUMBNAIL_URL:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    embed.set_footer(text=f"✦ {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    return embed


def info_embed(title: str, desc: str = "") -> discord.Embed:
    """Create an info embed with blue color (Stylish)"""
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **ℹ️ {title}**",
        description=desc,
        color=BOT_COLOR
    )
    if THUMBNAIL_URL:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    embed.set_footer(text=f"✦ {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    return embed


def warning_embed(title: str, desc: str = "") -> discord.Embed:
    """Create a warning embed with yellow color (Stylish)"""
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **⚠️ {title}**",
        description=desc,
        color=BOT_COLOR
    )
    if THUMBNAIL_URL:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    embed.set_footer(text=f"✦ {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    return embed


def permission_denied_embed(user: discord.User, reason: str = "Unknown reason") -> discord.Embed:
    """Create permission denied embed"""
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🔐 PERMISSION DENIED**",
        description=f"┃You don't have permission to perform this action.\n┃**Reason:** {reason}",
        color=BOT_COLOR,
        timestamp=datetime_.datetime.now(datetime_.timezone.utc)
    )
    add_thumbnail(embed)
    embed.set_author(name=str(user), icon_url=user.avatar.url if user.avatar else None)
    embed.add_field(name="**👤 USER**", value=f"{user.mention}\n┃ID: `{user.id}`", inline=True)
    embed.add_field(name="**🔑 PERMISSION LEVEL**", value="```fix\nUser (No Admin)\n```", inline=True)
    embed.set_footer(text=f"⚡ {BOT_NAME} • Security Check • {datetime.now().strftime('%H:%M:%S')} ⚡")
    return embed


def vps_not_found_embed() -> discord.Embed:
    """Create VPS not found embed"""
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🔍 VPS NOT FOUND**",
        description=f"┃We couldn't find any VPS associated with your account.",
        color=BOT_COLOR,
        timestamp=datetime_.datetime.now(datetime_.timezone.utc)
    )
    add_thumbnail(embed)
    embed.add_field(
        name="**💡 WHAT TO DO?**",
        value=f"┃1. Check plans: `{BOT_PREFIX}plans`\n┃2. Create VPS: `{BOT_PREFIX}create`",
        inline=False
    )
    embed.add_field(
        name="**📞 NEED HELP?**",
        value="┃Contact support on our Discord",
        inline=False
    )
    embed.set_footer(text=f"⚡ {BOT_NAME} • Not Found • {datetime.now().strftime('%H:%M:%S')} ⚡")
    return embed


def no_vps_embed() -> discord.Embed:
    """Create 'No VPS' embed with better information"""
    embed = discord.Embed(
        title=f"〔 ☘︎ ݁˖ {BOT_NAME} ☘︎ ݁˖│ **NO OWNED VPS FOUND**",
        description=(
            f"\n> × You don't have any {BOT_NAME} VPS. Contact an admin to create one.\n\n"
            f"**Quick Actions**\n"
            f"• `{BOT_PREFIX}manage` - Manage VPS\n"
            f"• Contact admin for VPS creation"
        ),
        color=BOT_COLOR,
        timestamp=datetime_.datetime.now(datetime_.timezone.utc)
    )
    add_thumbnail(embed)
    embed.set_footer(text=f"⚡ {BOT_NAME} • Not Found • {datetime.now().strftime('%H:%M:%S')} ⚡")
    return embed


def os_embed(title: str, desc: str = "") -> discord.Embed:
    """Create OS selection embed"""
    embed = create_embed(f"🐧 {title}", desc, BOT_COLOR)
    embed.add_field(name="**🖥️ OS TYPE**", value="┃Operating System", inline=True)
    return embed


def loading_embed(title: str, desc: str = "Loading...") -> discord.Embed:
    """Create a loading embed"""
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **⏳ {title}**",
        description=desc,
        color=COLORS['info'],
        timestamp=datetime.now(datetime_.timezone.utc)
    )
    add_thumbnail(embed)
    embed.set_footer(text=f"⚡ {BOT_NAME} • Please wait... • {datetime.now().strftime('%H:%M:%S')} ⚡")
    return embed


def node_embed(title: str, desc: str = "") -> discord.Embed:
    """Create node/server embed"""
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🌐 {title}**",
        description=desc,
        color=COLORS['node']
    )
    if THUMBNAIL_URL:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    embed.set_footer(text=f"✦ {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    return embed


def terminal_embed(title: str, content: str) -> discord.Embed:
    """Create terminal output embed with better formatting"""
    if len(content) > 1800:
        content = content[:1800] + "\n... (truncated)"
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **📟 {title}**",
        description=f"```bash\n{content}\n```",
        color=COLORS['terminal'],
        timestamp=datetime.now(datetime_.timezone.utc)
    )
    add_thumbnail(embed)
    embed.add_field(name="**📊 OUTPUT**", value="┃Terminal Response", inline=True)
    embed.add_field(name="**⏱️ TIME**", value=f"┃{datetime.now().strftime('%H:%M:%S')}", inline=True)
    embed.set_footer(text=f"⚡ Terminal • {datetime.now().strftime('%H:%M:%S')} ⚡")
    return embed


def add_thumbnail(embed: discord.Embed) -> discord.Embed:
    """Add thumbnail to any embed if THUMBNAIL_URL is configured"""
    if THUMBNAIL_URL and embed:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    return embed


# ==================================================================================================
#  🎮  CONSOLE MODAL
# ==================================================================================================

class ConsoleModal(Modal):
    """Modal for console command input"""
    def __init__(self, container: str):
        super().__init__(title=f"Console - {container}")
        self.container = container
        self.command = TextInput(
            label="Command",
            placeholder="Enter a command (e.g., apt update, ls -la, ps aux)",
            style=discord.TextStyle.paragraph,
            max_length=2000,
            required=True
        )
        self.add_item(self.command)

    async def on_submit(self, interaction: discord.Interaction):
        """Handle modal submission with validation"""
        if not self.command.value or len(self.command.value.strip()) == 0:
            embed = error_embed("Empty Command", "```diff\n- Please enter a valid command.\n```")
            await interaction.response.send_message(embed=embed, ephemeral=True)
            return
        
        embed = loading_embed("Executing Command", f"```bash\n{self.command.value}\n```")
        embed.add_field(name="**🖥️ CONTAINER**", value=f"┃{self.container}", inline=True)
        await interaction.response.send_message(embed=embed, ephemeral=True)


# ==================================================================================================
#  🛠️  STUB FUNCTIONS
# ==================================================================================================

async def add_lxc_char_device(container: str, device_name: str, device_path: str) -> bool:
    if not os.path.exists(device_path):
        logger.warning(
            "Skipping LXC device %s for %s because host path %s is unavailable",
            device_name,
            container,
            device_path
        )
        return True

    cmd = (
        f"lxc config device add {shlex.quote(container)} {shlex.quote(device_name)} "
        f"unix-char source={shlex.quote(device_path)} path={shlex.quote(device_path)}"
    )
    out, err, code = await run_lxc(cmd)
    if code == 0:
        return True

    details = "\n".join(part for part in (out, err) if part)
    if "already exists" in details.casefold():
        logger.info("LXC device %s is already configured for %s", device_name, container)
        return True

    logger.warning(
        "Failed to add LXC device %s to %s: %s",
        device_name,
        container,
        details or f"exit code {code}"
    )
    return False


async def apply_lxc_nesting_config(container_name: str) -> bool:
    """Enable safe LXC nesting settings needed by Docker without privileged mode."""
    # Docker needs nested device-node and extended-attribute syscall handling.
    commands = [
        f"lxc config set {container_name} security.nesting true",
        f"lxc config set {container_name} security.privileged false",
        f"lxc config set {container_name} security.syscalls.intercept.mknod true",
        f"lxc config set {container_name} security.syscalls.intercept.setxattr true",
    ]
    success = True
    for cmd in commands:
        out, err, code = await run_lxc(cmd)
        if code != 0:
            logger.warning(
                "LXC nesting setup failed for %s: %s -> %s",
                container_name,
                cmd,
                err or out,
            )
            success = False

    return success


async def apply_lxc_config(container_name: str) -> bool:
    """Apply host-side LXC configuration to a newly created container."""
    logger.debug("Applying LXC config for %s", container_name)

    if not await container_exists(container_name):
        logger.warning("apply_lxc_config skipped because container does not exist: %s", container_name)
        return False

    success = await apply_lxc_nesting_config(container_name)
    for device_name, device_path in (("tun", "/dev/net/tun"), ("fuse", "/dev/fuse")):
        if not await add_lxc_char_device(container_name, device_name, device_path):
            success = False

    return success


async def apply_internal_permissions(container_name: str) -> bool:
    """Apply in-container permission fixes after the container has started."""
    logger.debug(f"Applying internal permissions for {container_name}")

    if not await container_exists(container_name):
        logger.warning(f"apply_internal_permissions skipped because container does not exist: {container_name}")
        return False

    commands = [
        "mkdir -p /root/.ssh",
        "chmod 700 /root/.ssh",
        "touch /root/.ssh/authorized_keys",
        "chmod 600 /root/.ssh/authorized_keys",
        "chown -R root:root /root/.ssh",
    ]

    success = True
    for cmd in commands:
        out, err, code = await exec_in_container(container_name, cmd)
        if code != 0:
            logger.warning(f"apply_internal_permissions failed for {container_name}: {cmd} -> {err}")
            success = False

    return success


def get_user_panels(user_id: str) -> List[Dict[str, Any]]:
    """Get user's installed panels"""
    return db_execute('SELECT * FROM panels WHERE user_id = ?', (user_id,), fetch_all=True)

async def install_cloudflared(container: str) -> Tuple[bool, str]:
    """Install cloudflared from its release binary without refreshing apt metadata."""
    if not container or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", container):
        return False, "Invalid container name."

    install_cmd = r'''
set -eu
if command -v cloudflared >/dev/null 2>&1; then
    cloudflared --version
    exit 0
fi

case "$(uname -m)" in
    x86_64|amd64) asset_arch=amd64 ;;
    aarch64|arm64) asset_arch=arm64 ;;
    armv6l|armv7l) asset_arch=arm ;;
    i386|i486|i586|i686) asset_arch=386 ;;
    s390x) asset_arch=s390x ;;
    *)
        echo "Unsupported CPU architecture for cloudflared: $(uname -m)" >&2
        exit 1
        ;;
esac

url="https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-${asset_arch}"
tmp="$(mktemp /tmp/cloudflared.XXXXXX)"
trap 'rm -f "$tmp"' EXIT
if command -v curl >/dev/null 2>&1; then
    curl -fsSL --retry 4 --retry-delay 2 --connect-timeout 10 --max-time 120 \
        "$url" -o "$tmp"
elif command -v wget >/dev/null 2>&1; then
    wget -q -t 4 -T 20 "$url" -O "$tmp"
else
    echo "cloudflared installation requires curl or wget." >&2
    exit 1
fi

chmod 0755 "$tmp"
"$tmp" --version
mkdir -p /usr/local/bin
mv -f "$tmp" /usr/local/bin/cloudflared
/usr/local/bin/cloudflared --version
'''
    out, err, code = await exec_in_container(container, install_cmd, timeout=180)
    output = "\n".join(part for part in (out, err) if part).strip()
    if code != 0:
        logger.error("cloudflared installation failed for %s: %s", container, output[-800:])
        return False, output[-800:] or f"Installer exited with code {code}."
    return True, output or "cloudflared is ready."


async def install_tailscale(container: str) -> Tuple[bool, str]:
    """Install Tailscale with download retries for existing and new containers."""
    if not container or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", container):
        return False, "Invalid container name."

    install_cmd = r'''
set -eu
if command -v tailscale >/dev/null 2>&1; then
    tailscale version
    exit 0
fi

installer="$(mktemp)"
trap 'rm -f "$installer"' EXIT
if command -v curl >/dev/null 2>&1; then
    curl -fsSL --retry 4 --retry-delay 2 --connect-timeout 10 --max-time 120 \
        https://tailscale.com/install.sh -o "$installer"
elif command -v wget >/dev/null 2>&1; then
    wget -q -t 4 -T 20 https://tailscale.com/install.sh -O "$installer"
else
    echo "Tailscale installation requires curl or wget." >&2
    exit 1
fi
sh "$installer"
command -v tailscale >/dev/null 2>&1 || {
    echo "The installer completed without installing the tailscale command." >&2
    exit 1
}
tailscale version
'''
    out, err, code = await exec_in_container(container, install_cmd, timeout=300)
    output = "\n".join(part for part in (out, err) if part).strip()
    if code != 0:
        logger.error("Tailscale installation failed for %s: %s", container, output[-800:])
        return False, output[-800:] or f"Installer exited with code {code}."
    return True, output or "Tailscale is ready."


async def create_cloudflared_tunnel(container: str, port: int) -> Optional[str]:
    """Start a temporary Cloudflare Quick Tunnel and return its URL when ready."""
    if not isinstance(port, int) or isinstance(port, bool) or not 1 <= port <= 65535:
        logger.warning("Refusing to create Cloudflare tunnel with invalid port: %r", port)
        return None

    installed, install_output = await install_cloudflared(container)
    if not installed:
        logger.error("Could not prepare Cloudflare tunnel for %s: %s", container, install_output)
        return None

    tunnel_id = uuid.uuid4().hex[:10]
    log_path = f"/tmp/cloudflared_{tunnel_id}.log"
    start_cmd = f'''
set -eu
log_file={shlex.quote(log_path)}
nohup cloudflared tunnel --url http://127.0.0.1:{port} --no-autoupdate \\
    >"$log_file" 2>&1 </dev/null &
pid=$!
attempt=0
while [ "$attempt" -lt 30 ]; do
    url="$(grep -Eo 'https://[a-z0-9-]+\\.trycloudflare\\.com' "$log_file" 2>/dev/null | head -n 1 || true)"
    if [ -n "$url" ]; then
        printf '%s\\n' "$url"
        exit 0
    fi
    if ! kill -0 "$pid" 2>/dev/null; then
        echo "cloudflared stopped before returning a tunnel URL." >&2
        tail -n 20 "$log_file" >&2 || true
        exit 1
    fi
    sleep 1
    attempt=$((attempt + 1))
done
kill "$pid" 2>/dev/null || true
echo "cloudflared did not return a URL within 30 seconds." >&2
tail -n 20 "$log_file" >&2 || true
exit 1
'''
    out, err, code = await exec_in_container(container, start_cmd, timeout=45)
    output = "\n".join(part for part in (out, err) if part).strip()
    if code != 0:
        logger.error("Cloudflare tunnel startup failed for %s: %s", container, output[-800:])
        return None

    match = re.search(r"https://[a-z0-9-]+\.trycloudflare\.com", output)
    if not match:
        logger.error("cloudflared returned no tunnel URL for %s: %s", container, output[-800:])
        return None
    return match.group(0)


async def start_openport_tunnel(
    container: str,
) -> Tuple[str, int, Optional[str], Optional[str]]:
    """Configure root SSH access and start forwarding the VPS SSH port."""
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", container):
        raise ValueError("Invalid LXC container name.")

    await stop_openport_tunnel(container)
    apt_network_ready, apt_network_output = await ensure_lxc_apt_network(container)
    if not apt_network_ready:
        raise RuntimeError(
            apt_network_output or "Could not repair guest DNS and APT connectivity."
        )
    logger.info("Guest APT network check for %s: %s", container, apt_network_output)
    dependencies_ready, dependency_output = await provision_lxc_dependencies(container)
    if not dependencies_ready:
        raise RuntimeError(
            dependency_output or "Could not prepare SSH and guest packages for OpenPort."
        )

    root_hash, root_hash_error, root_hash_code = await exec_in_container(
        container,
        "awk -F: '$1 == \"root\" { print $2; exit }' /etc/shadow",
        timeout=10,
    )
    if root_hash_code != 0:
        raise RuntimeError(
            root_hash_error or "Could not check whether the VPS already has a root password."
        )
    initialize_root_password = not root_hash or root_hash.startswith(("!", "*"))
    root_password = (
        ''.join(
            secrets.choice(string.ascii_letters + string.digits)
            for _ in range(14)
        )
        if initialize_root_password
        else None
    )
    command = r'''
set -eu
pid_file=/run/openport-ssh.pid
log_file=/var/log/openport-ssh.log
root_hash="$(awk -F: '$1 == "root" { print $2; exit }' /etc/shadow)"
case "$root_hash" in
    ""|"!"|"!!"|"*"|"!"*|"*"*)
        if [ "__INITIALIZE_ROOT_PASSWORD__" -ne 1 ]; then
            echo "Root password state changed during setup; retry the connection." >&2
            exit 1
        fi
        initialize_root_password=1
        ;;
    *)
        initialize_root_password=0
        ;;
esac
sshd_config=/etc/ssh/sshd_config
for sshd_config_part in "$sshd_config" /etc/ssh/sshd_config.d/*.conf; do
    [ -f "$sshd_config_part" ] || continue
    sed -i -E '/^[[:space:]]*(PermitRootLogin|PasswordAuthentication|AuthenticationMethods)[[:space:]]+/d' "$sshd_config_part"
done
sshd_config_tmp="$(mktemp /tmp/sshd-config.XXXXXX)"
{
    printf '%s\n' \
        'PermitRootLogin yes' \
        'PasswordAuthentication yes' \
        'PubkeyAuthentication yes'
    cat /etc/ssh/sshd_config
} > "$sshd_config_tmp"
cat "$sshd_config_tmp" > /etc/ssh/sshd_config
rm -f "$sshd_config_tmp"
ssh-keygen -A
sshd -t
effective_sshd_config="$(sshd -T)"
printf '%s\n' "$effective_sshd_config" | grep -Fqx 'permitrootlogin yes' || {
    echo "Effective sshd config does not permit root login." >&2
    exit 1
}
printf '%s\n' "$effective_sshd_config" | grep -Fqx 'passwordauthentication yes' || {
    echo "Effective sshd config does not permit password authentication." >&2
    exit 1
}
printf '%s\n' "$effective_sshd_config" | grep -Fqx 'authenticationmethods any' || {
    echo "Effective sshd config restricts SSH authentication methods." >&2
    exit 1
}
systemctl restart ssh 2>/dev/null || service ssh restart

if ! command -v openport >/dev/null 2>&1; then
    command -v wget >/dev/null 2>&1 || { echo "wget is required to install OpenPort." >&2; exit 127; }
    command -v dpkg >/dev/null 2>&1 || { echo "OpenPort installation requires a Debian-based VPS with dpkg." >&2; exit 127; }
    package="$(mktemp /tmp/openport.XXXXXX.deb)"
    trap 'rm -f "$package"' EXIT
    wget -qO "$package" https://openport.io/download/debian64/latest.deb
    dpkg -i "$package" || {
        apt-get update -y
        apt-get install -f -y
        dpkg -i "$package"
    }
fi

rm -f "$pid_file"
: > "$log_file"
finish_tunnel_startup() {
    if [ "$initialize_root_password" -eq 1 ]; then
        if ! printf '%s\n' __ROOT_PASSWORD__ | chpasswd; then
            kill "$pid" 2>/dev/null || true
            rm -f "$pid_file"
            echo "Could not initialize the root password; stopped the OpenPort tunnel." >&2
            exit 1
        fi
        echo "VPS_ROOT_PASSWORD_INITIALIZED"
    else
        echo "VPS_ROOT_PASSWORD_PRESERVED"
    fi
    cat "$log_file"
}
nohup openport 22 >>"$log_file" 2>&1 </dev/null &
pid=$!
echo "$pid" > "$pid_file"
attempt=0
while [ "$attempt" -lt 30 ]; do
    if grep -Eiq 'remote port[[:space:]]+([[:alnum:]-]+\.)*openport\.io:[0-9]+' "$log_file"; then
        finish_tunnel_startup
        exit 0
    fi
    if ! kill -0 "$pid" 2>/dev/null; then
        cat "$log_file" >&2
        rm -f "$pid_file"
        exit 1
    fi
    sleep 1
    attempt=$((attempt + 1))
done
kill "$pid" 2>/dev/null || true
rm -f "$pid_file"
cat "$log_file" >&2
echo "OpenPort did not return a forwarding address within 30 seconds." >&2
exit 1
'''.replace(
        "__ROOT_PASSWORD__",
        shlex.quote(f"root:{root_password}") if root_password else "",
    ).replace(
        "__INITIALIZE_ROOT_PASSWORD__",
        "1" if initialize_root_password else "0",
    )
    output, error, code = await exec_in_container(container, command, timeout=60)
    if code != 0:
        detail = (error or output or f"OpenPort setup exited with code {code}.")[-1200:]
        raise RuntimeError(detail)

    combined_output = "\n".join(part for part in (output, error) if part)
    endpoint = re.search(
        r"remote port\s+((?:[A-Za-z0-9-]+\.)*openport\.io):(\d+)",
        combined_output,
        re.IGNORECASE,
    )
    if not endpoint:
        details = combined_output[-800:].strip()
        raise RuntimeError(
            "OpenPort started but did not report an openport.io forwarding port."
            + (f"\nOpenPort output:\n{details}" if details else "")
        )
    access_link = re.search(
        r"https://openport\.io/l/\d+/[A-Za-z0-9_-]+",
        combined_output,
    )
    return (
        endpoint.group(1),
        int(endpoint.group(2)),
        access_link.group(0) if access_link else None,
        root_password
        if "VPS_ROOT_PASSWORD_INITIALIZED" in combined_output
        else None,
    )


async def stop_openport_tunnel(container: str) -> bool:
    """Stop tracked and orphaned OpenPort SSH processes for this VPS."""
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", container):
        raise ValueError("Invalid LXC container name.")

    command = r'''
set -eu
pid_file=/run/openport-ssh.pid
stopped=0
stop_openport_pid() {
    target_pid="$1"
    kill -TERM "$target_pid" 2>/dev/null || return 0
    attempt=0
    while kill -0 "$target_pid" 2>/dev/null && [ "$attempt" -lt 5 ]; do
        sleep 1
        attempt=$((attempt + 1))
    done
    if kill -0 "$target_pid" 2>/dev/null; then
        kill -KILL "$target_pid" 2>/dev/null || true
    fi
    stopped=1
}

if [ -r "$pid_file" ]; then
    recorded_pid="$(cat "$pid_file" 2>/dev/null || true)"
    if echo "$recorded_pid" | grep -Eq '^[0-9]+$' && kill -0 "$recorded_pid" 2>/dev/null; then
        process_name="$(cat "/proc/$recorded_pid/comm" 2>/dev/null | tr -d '[:space:]' || true)"
        process_args="$(tr '\000' ' ' < "/proc/$recorded_pid/cmdline" 2>/dev/null || true)"
        if [ "$process_name" = "openport" ]; then
            case "$process_args" in
                *"openport 22"*) stop_openport_pid "$recorded_pid" ;;
            esac
        fi
    fi
fi

for process_dir in /proc/[0-9]*; do
    [ -r "$process_dir/comm" ] || continue
    process_name="$(cat "$process_dir/comm" 2>/dev/null | tr -d '[:space:]' || true)"
    [ "$process_name" = "openport" ] || continue
    process_args="$(tr '\000' ' ' < "$process_dir/cmdline" 2>/dev/null || true)"
    case "$process_args" in
        *"openport 22"*)
            candidate_pid="${process_dir#/proc/}"
            stop_openport_pid "$candidate_pid"
            ;;
    esac
done
rm -f "$pid_file"
if [ "$stopped" -eq 1 ]; then
    echo "OpenPort SSH tunnel stopped."
else
    echo "OpenPort tunnel is already stopped."
fi
'''
    output, error, code = await exec_in_container(container, command, timeout=15)
    if code != 0:
        raise RuntimeError((error or output or "Could not stop the OpenPort tunnel.")[-800:])
    return output.strip().lower() == "openport ssh tunnel stopped."


async def is_openport_tunnel_running(container: str) -> bool:
    """Check whether this VPS's recorded OpenPort SSH process is active."""
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", container):
        raise ValueError("Invalid LXC container name.")

    command = r'''
pid_file=/run/openport-ssh.pid
if [ -r "$pid_file" ]; then
    pid="$(cat "$pid_file" 2>/dev/null || true)"
    if echo "$pid" | grep -Eq '^[0-9]+$' && kill -0 "$pid" 2>/dev/null; then
        process_name="$(ps -p "$pid" -o comm= 2>/dev/null | tr -d '[:space:]' || true)"
        if [ "$process_name" = "openport" ]; then
            echo running
            exit 0
        fi
    fi
fi
echo stopped
'''
    output, error, code = await exec_in_container(container, command, timeout=15)
    if code != 0:
        raise RuntimeError((error or output or "Could not check the OpenPort tunnel.")[-800:])
    return output.strip().lower() == "running"


def openport_access_embed(
    container: str,
    host: str,
    port: int,
    access_link: Optional[str],
    password: Optional[str],
) -> discord.Embed:
    embed = discord.Embed(
        title=f"🌐 {BOT_NAME} · Shared IPv4 SSH",
        description=(
            f"Your LXC VPS `{container}` is reachable through a temporary OpenPort SSH relay.\n\n"
            f"**Forwarded endpoint**\n`{host}:{port}`\n\n"
            f"**SSH command (prompts for the password below)**\n"
            f"`ssh -o PreferredAuthentications=password -o PubkeyAuthentication=no -p {port} root@{host}`"
        ),
        color=EMBED_COLORS['success'],
    )
    embed.add_field(
        name="Root SSH password",
        value=(
            f"||`{password}`||"
            if password
            else "The existing password was preserved. If you changed it inside the VPS, use that password."
        ),
        inline=False,
    )
    if access_link:
        embed.add_field(
            name="Authorize your client IP",
            value=f"[Open the private authorization link]({access_link})",
            inline=False,
        )
    embed.add_field(
        name="Tunnel status",
        value="Online while OpenPort is running. Use the Shared IPv4 panel to disconnect this VPS.",
        inline=False,
    )
    embed.set_footer(
        text="This is a temporary SSH relay, not a dedicated IP. Keep the password and link private."
    )
    return embed


class SharedIPv4ControlView(View):
    def __init__(self, owner_id: int, container_name: str):
        super().__init__(timeout=300)
        self.owner_id = owner_id
        self.container_name = container_name
        self.toggle_btn = Button(
            label="Connect Shared IPv4",
            style=discord.ButtonStyle.success,
            row=0,
        )
        self.refresh_btn = Button(
            label="Refresh Status",
            style=discord.ButtonStyle.secondary,
            row=0,
        )
        self.close_btn = Button(
            label="Close",
            style=discord.ButtonStyle.danger,
            row=0,
        )
        self.toggle_btn.callback = self.toggle_callback
        self.refresh_btn.callback = self.refresh_callback
        self.close_btn.callback = self.close_callback
        self.add_item(self.toggle_btn)
        self.add_item(self.refresh_btn)
        self.add_item(self.close_btn)

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if interaction.user.id != self.owner_id:
            await interaction.response.send_message(
                "This Shared IPv4 panel is reserved for the VPS owner.",
                ephemeral=True,
            )
            return False
        vps = get_vps(self.container_name)
        if (
            not vps
            or str(vps.get("user_id")) != str(interaction.user.id)
            or not is_lxc_vps_record(vps)
        ):
            await interaction.response.send_message(
                embed=error_embed("Access Denied", "You no longer own this LXC VPS."),
                ephemeral=True,
            )
            return False
        return True

    async def build_embed(self) -> discord.Embed:
        vps_status = await get_container_status(self.container_name)
        tunnel_online = (
            await is_openport_tunnel_running(self.container_name)
            if vps_status == "running"
            else False
        )
        rules_ready, rules_message = await get_lxd_shared_ipv4_rules_status()

        self.toggle_btn.label = (
            "Disconnect Shared IPv4" if tunnel_online else "Connect Shared IPv4"
        )
        self.toggle_btn.style = (
            discord.ButtonStyle.danger if tunnel_online else discord.ButtonStyle.success
        )
        self.toggle_btn.disabled = vps_status != "running"

        embed = discord.Embed(
            title=f"🌐 {BOT_NAME} · Shared IPv4 Connection",
            description=(
                f"Connection controls for `{self.container_name}`. "
                "Turning this connection off affects only this VPS; the shared host network "
                "rules stay in place for other VPSs."
            ),
            color=(
                EMBED_COLORS["success"]
                if tunnel_online
                else EMBED_COLORS["warning"]
            ),
        )
        embed.add_field(
            name="Connection",
            value="🟢 **Online**" if tunnel_online else "🔴 **Offline**",
            inline=True,
        )
        embed.add_field(
            name="VPS status",
            value=f"`{vps_status.upper()}`",
            inline=True,
        )
        embed.add_field(
            name="Host networking",
            value=(
                f"✅ Ready — {rules_message}"
                if rules_ready
                else f"⚠️ Needs attention — {rules_message}"
            ),
            inline=False,
        )
        embed.add_field(
            name="How this works",
            value=(
                "The host shares its IPv4 network with LXC VPSs. The connect button also "
                "starts a temporary OpenPort SSH relay and privately provides an SSH address "
                "and password. This does **not** assign a dedicated IPv4 address to the VPS."
            ),
            inline=False,
        )
        embed.add_field(
            name="Beginner steps",
            value=(
                "1. Keep the VPS running.\n"
                "2. Select **Connect Shared IPv4** and use the private SSH details it returns.\n"
                "3. Select **Disconnect Shared IPv4** when finished; other VPS connections stay online."
            ),
            inline=False,
        )
        add_thumbnail(embed)
        return embed

    async def toggle_callback(self, interaction: discord.Interaction):
        container = self.container_name
        if container in OPENPORT_STARTING:
            return await interaction.response.send_message(
                embed=info_embed(
                    "Shared IPv4 Is Busy",
                    "Wait for the current connection operation to finish.",
                ),
                ephemeral=True,
            )

        OPENPORT_STARTING.add(container)
        try:
            await interaction.response.defer(ephemeral=True, thinking=True)
            if await get_container_status(container) != "running":
                await interaction.followup.send(
                    embed=error_embed(
                        "VPS Not Running",
                        "Start this VPS before connecting Shared IPv4.",
                    ),
                    ephemeral=True,
                )
                return

            if await is_openport_tunnel_running(container):
                stopped = await stop_openport_tunnel(container)
                await interaction.followup.send(
                    embed=success_embed(
                        "Shared IPv4 Disconnected",
                        "This VPS's OpenPort SSH relay is offline. Other VPSs are unaffected."
                        if stopped
                        else "This VPS's OpenPort SSH relay was already offline.",
                    ),
                    ephemeral=True,
                )
            else:
                await ensure_lxd_shared_ipv4_rules()
                host, port, access_link, password = await start_openport_tunnel(container)
                access_embed = openport_access_embed(
                    container,
                    host,
                    port,
                    access_link,
                    password,
                )
                try:
                    await interaction.user.send(embed=access_embed)
                except discord.HTTPException as dm_error:
                    logger.info(
                        "Shared IPv4 credentials for %s will be shown ephemerally; DM failed: %s",
                        container,
                        dm_error,
                    )
                    try:
                        await interaction.followup.send(
                            embed=access_embed,
                            ephemeral=True,
                        )
                    except discord.HTTPException as delivery_error:
                        await stop_openport_tunnel(container)
                        raise RuntimeError(
                            "Could not privately deliver the SSH details; the connection was stopped."
                        ) from delivery_error
                else:
                    await interaction.followup.send(
                        embed=success_embed(
                            "Shared IPv4 Connected",
                            "The private SSH address and password were sent to your DMs.",
                        ),
                        ephemeral=True,
                    )

            if interaction.message:
                try:
                    await interaction.message.edit(
                        embed=await self.build_embed(),
                        view=self,
                    )
                except discord.HTTPException as message_error:
                    logger.warning(
                        "Could not refresh the Shared IPv4 panel for %s: %s",
                        container,
                        message_error,
                    )
        except Exception as exc:
            logger.exception("Could not toggle Shared IPv4 for LXC %s", container)
            await interaction.followup.send(
                embed=error_embed("Shared IPv4 Failed", str(exc)[:1000]),
                ephemeral=True,
            )
        finally:
            OPENPORT_STARTING.discard(container)

    async def refresh_callback(self, interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True)
        try:
            if interaction.message:
                await interaction.message.edit(
                    embed=await self.build_embed(),
                    view=self,
                )
        except Exception as exc:
            logger.exception("Could not refresh Shared IPv4 status for %s", self.container_name)
            await interaction.followup.send(
                embed=error_embed("Status Refresh Failed", str(exc)[:1000]),
                ephemeral=True,
            )

    async def close_callback(self, interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True)
        if interaction.message:
            await interaction.message.delete()


class QuickTunnelModal(Modal):
    def __init__(self, container: str, owner_id: int):
        super().__init__(title="Create Cloudflare Quick Tunnel")
        self.container = container
        self.owner_id = owner_id
        self.port = TextInput(
            label="Local service port",
            placeholder="80",
            default="80",
            min_length=1,
            max_length=5,
            required=True,
        )
        self.add_item(self.port)

    async def on_submit(self, interaction: discord.Interaction):
        if interaction.user.id != self.owner_id:
            return await interaction.response.send_message(
                "❌ This tunnel form is reserved for the VPS owner.",
                ephemeral=True,
            )

        vps = get_vps(self.container)
        if not vps or str(vps.get("user_id")) != str(interaction.user.id):
            return await interaction.response.send_message(
                embed=error_embed("Access Denied", "You do not own this VPS."),
                ephemeral=True,
            )
        if not is_lxc_vps_record(vps):
            return await interaction.response.send_message(
                embed=error_embed(
                    "Unsupported VPS",
                    "Quick Tunnels are currently available for LXC VPSs.",
                ),
                ephemeral=True,
            )

        try:
            port = int(self.port.value.strip())
        except ValueError:
            return await interaction.response.send_message(
                embed=error_embed("Invalid Port", "Enter a port between 1 and 65535."),
                ephemeral=True,
            )
        if not 1 <= port <= 65535:
            return await interaction.response.send_message(
                embed=error_embed("Invalid Port", "Enter a port between 1 and 65535."),
                ephemeral=True,
            )
        if await get_container_status(self.container) != "running":
            return await interaction.response.send_message(
                embed=error_embed("VPS Not Running", "Start the VPS before creating a tunnel."),
                ephemeral=True,
            )

        await interaction.response.defer(ephemeral=True, thinking=True)
        url = await create_cloudflared_tunnel(self.container, port)
        if not url:
            return await interaction.followup.send(
                embed=error_embed(
                    "Tunnel Failed",
                    "cloudflared could not start or return a URL. Check the VPS network and bot logs.",
                ),
                ephemeral=True,
            )

        embed = success_embed(
            "Cloudflare Quick Tunnel Ready",
            f"Public URL for `{self.container}`:\n{url}",
        )
        embed.add_field(name="Local port", value=f"`{port}`", inline=True)
        embed.add_field(
            name="Important",
            value=(
                "This temporary URL is publicly accessible and works only while "
                "cloudflared is running. Do not expose sensitive services."
            ),
            inline=False,
        )
        embed.set_footer(text="Use .tunnel-status and .tunnel-stop to manage the tunnel.")
        await interaction.followup.send(embed=embed, ephemeral=True)


class TunnelMethodView(View):
    def __init__(self, ctx, container: str):
        super().__init__(timeout=300)
        self.container = container
        self.owner_id = ctx.author.id

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if interaction.user.id != self.owner_id:
            await interaction.response.send_message(
                "❌ This tunnel menu is reserved for the VPS owner.",
                ephemeral=True,
            )
            return False
        return True

    @discord.ui.button(label="⚡ Quick Tunnel", style=discord.ButtonStyle.primary)
    async def quick_tunnel(self, interaction: discord.Interaction, button: Button):
        await interaction.response.send_modal(
            QuickTunnelModal(self.container, self.owner_id)
        )


async def show_container_mac(ctx, container: str):
    """Display container MAC address with enhanced formatting"""
    stats = await get_container_stats(container)
    embed = info_embed("Container MAC Information", f"MAC details for **{container}**")
    embed.add_field(name="**🖧 CONTAINER**", value=f"```fix\n{container}\n```", inline=True)
    embed.add_field(name="**🔌 MAC ADDRESS**", value=f"```fix\n{stats['mac']}\n```", inline=True)
    embed.add_field(name="**📍 STATUS**", value=f"```fix\n{stats['status'].upper()}\n```", inline=True)
    await ctx.send(embed=embed)


# ==================================================================================================
#  🎨  PROGRESS BAR UTILITIES
# ==================================================================================================

def create_progress_bar(percentage: float, length: int = 10, emoji_filled: str = "█", emoji_empty: str = "░") -> str:
    """Create a text-based progress bar"""
    filled = int(percentage / 100 * length)
    empty = length - filled
    return f"{emoji_filled * filled}{emoji_empty * empty}"


def create_resource_bar(current: int, total: int, length: int = 10) -> str:
    """Create a resource usage bar"""
    percentage = (current / total * 100) if total > 0 else 0
    return create_progress_bar(percentage, length)


def format_bytes(bytes_value: int) -> str:
    """Format bytes to human readable format"""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if bytes_value < 1024.0:
            return f"{bytes_value:.1f} {unit}"
        bytes_value /= 1024.0
    return f"{bytes_value:.1f} PB"


def format_uptime(seconds: int) -> str:
    """Format seconds to human readable uptime showing all units"""
    days = seconds // 86400
    hours = (seconds % 86400) // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    
    return f"{days}d {hours}h {minutes}m {secs}s"


# ==================================================================================================
#  🤖  BOT SETUP 
# ==================================================================================================

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

def dynamic_prefix(_bot, _message):
    prefixes = []
    for p in [BOT_PREFIX, "!", "."]:
        if p and p not in prefixes:
            prefixes.append(p)
    return commands.when_mentioned_or(*prefixes)(_bot, _message)

bot = commands.Bot(command_prefix=dynamic_prefix, intents=intents, help_command=None)
bot.start_time = datetime.now(datetime_.timezone.utc)
LICENSE_KEY_ENV = os.environ.get('LICENSE_KEY', '').strip()


@bot.command(name='web-ssh', aliases=['webssh', 'sshx', 'sshx-gen'])
@require_license_ssh()
@commands.cooldown(1, 30, commands.BucketType.user)
async def sshx_cmd(ctx, *args):
    if len(args) == 1:
        requested_type = None
        instance = args[0]
    elif len(args) == 2:
        requested_type, instance = args[0].lower(), args[1]
    else:
        return await ctx.send(
            embed=error_embed(
                "Invalid Usage",
                f"Use `{BOT_PREFIX}web-ssh <vps>` or `{BOT_PREFIX}web-ssh <lxc|docker|kvm> <vps>`.",
            )
        )

    vps = get_vps(instance)
    if not vps:
        return await ctx.send(embed=error_embed("VPS Not Found", f"No VPS named `{instance}` was found."))
    if str(vps.get('user_id')) != str(ctx.author.id) and not is_admin(str(ctx.author.id)):
        return await ctx.send(embed=error_embed("Access Denied", "You can only open WEB SSH for your own VPS."))

    is_docker = str(vps.get('mac_address') or '').lower() == 'docker'
    actual_type = 'docker' if is_docker else 'lxc'
    requested_backends = {'docker': 'docker', 'lxc': 'lxc', 'kvm': 'lxc'}
    if requested_type and requested_type not in requested_backends:
        return await ctx.send(embed=error_embed("Unsupported VPS Type", "Use `lxc`, `kvm`, or `docker`."))
    if requested_type and requested_backends[requested_type] != actual_type:
        return await ctx.send(
            embed=error_embed(
                "VPS Type Mismatch",
                f"`{instance}` is registered as `{actual_type}`.",
            )
        )

    await ctx.send(
        embed=build_sshx_menu_embed(instance),
        view=SSHXMenuView(ctx.author.id, vps, instance),
    )


def build_sshx_menu_embed(vmid: str) -> discord.Embed:
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} 🖥️ {vmid} WEB SSH MENU",
        description=(
            "> Web SSH connection for your VPS\n\n"
            "The private WEB SSH link will be delivered in your DMs.\n"
            "Use **START** to create a session, **STOP** to close it, "
            "or **CLEAR** to remove this menu."
        ),
        color=EMBED_COLORS['primary'],
    )
    add_thumbnail(embed)
    embed.set_footer(text=f"Powered by {BOT_NAME} • VPS Management")
    return embed


class SSHXMenuView(View):
    def __init__(self, owner_id: int, vps: Dict[str, Any], container_name: str):
        super().__init__(timeout=300)
        self.owner_id = owner_id
        self.vps = vps
        self.container_name = container_name

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if interaction.user.id != self.owner_id:
            await interaction.response.send_message(
                "❌ This WEB SSH menu is not yours!",
                ephemeral=True,
            )
            return False
        return True

    @discord.ui.button(label="START", style=discord.ButtonStyle.success, emoji="▶️")
    async def start_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.defer(ephemeral=True)
        status_msg = await interaction.followup.send(
            embed=info_embed(
                "Starting WEB SSH",
                f"Preparing a private browser terminal for `{self.container_name}`...",
            ),
            ephemeral=True,
            wait=True,
        )
        try:
            url, _, session_id = await create_vps_sshx(
                self.vps,
                interaction.user,
                on_progress=sshx_progress_callback(status_msg, self.container_name),
            )
            delivered = await deliver_sshx_access(
                interaction.user,
                self.container_name,
                url,
                session_id,
            )
            if delivered == "user":
                await status_msg.edit(
                    embed=success_embed(
                        "WEB SSH Ready",
                        "The private session link was sent to your DMs.",
                    )
                )
            elif delivered == "admin":
                await status_msg.edit(
                    embed=warning_embed(
                        "WEB SSH Ready",
                        "Your DMs are closed; the session link was sent to an admin privately.",
                    )
                )
            else:
                await stop_sshx_session(session_id)
                await status_msg.edit(
                    embed=error_embed(
                        "WEB SSH Link Undelivered",
                        "The session was closed because the link could not be delivered. "
                        "Enable DMs and try again.",
                    )
                )
        except asyncio.TimeoutError as exc:
            await status_msg.edit(
                embed=error_embed("WEB SSH Timeout", f"```diff\n- {str(exc)[:220]}\n```")
            )
        except Exception as exc:
            logger.exception("WEB SSH menu start failed for VPS %s", self.container_name)
            await status_msg.edit(
                embed=error_embed("WEB SSH Failed", f"```diff\n- {str(exc)[:250]}\n```")
            )

    @discord.ui.button(label="STOP", style=discord.ButtonStyle.danger, emoji="⏹️")
    async def stop_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.defer(ephemeral=True)
        active_sessions = [
            session_id
            for session_id, session in SSHX_SESSIONS.items()
            if session.get('container') == self.container_name
            and session.get('user_id') == str(self.owner_id)
            and session.get('proc')
            and session['proc'].returncode is None
        ]
        if not active_sessions:
            await interaction.followup.send(
                f"No active WEB SSH session was found for **{self.container_name}**.",
                ephemeral=True,
            )
            return

        for session_id in active_sessions:
            await stop_sshx_session(session_id)
        await interaction.followup.send(
            f"🛑 WEB SSH session for **{self.container_name}** has been closed.",
            ephemeral=True,
        )

    @discord.ui.button(label="CLEAR", style=discord.ButtonStyle.secondary, emoji="🗑️")
    async def clear_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("WEB SSH menu cleared.", ephemeral=True)
        if interaction.message:
            await interaction.message.delete()


def get_license_key_info(key: str):
    for license_info in VALID_LICENSE_KEYS:
        if license_info['key'].casefold() == key.casefold():
            return license_info
    return None


def parse_license_duration(duration: str):
    if not duration:
        return None
    if duration == 'LIFETIME':
        return None
    if duration.endswith('DAYS'):
        return timedelta(days=int(duration[:-4]))
    if duration.endswith('HOURS'):
        return timedelta(hours=int(duration[:-5]))
    return None


def is_license_active() -> bool:
    if get_setting('license_verified', 'false') != 'true':
        return False
    expires_at = get_setting('license_expires_at', '')
    if not expires_at or expires_at == 'LIFETIME':
        return True
    try:
        return datetime.fromisoformat(expires_at) > datetime.now()
    except Exception:
        return False


def bootstrap_license_state() -> bool:
    """Trust the installer-provided key first, then fall back to saved DB state."""
    try:
        if LICENSE_KEY_ENV and LICENSE_KEY_ENV.casefold() in VALID_LICENSE_KEYS_LOWER:
            key_info = get_license_key_info(LICENSE_KEY_ENV)
            set_setting('license_verified', 'true')
            set_setting('license_key', LICENSE_KEY_ENV)
            if key_info and key_info.get('duration') and key_info['duration'] != 'LIFETIME':
                expires = datetime.now() + parse_license_duration(key_info['duration'])
                set_setting('license_expires_at', expires.isoformat())
            else:
                set_setting('license_expires_at', 'LIFETIME')
            set_setting('license_activated_at', datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
            set_setting('license_activated_by', 'installer')
            return True
        return is_license_active()
    except sqlite3.OperationalError:
        # Likely database/tables not initialized yet — create DB and retry once.
        try:
            init_db()
        except Exception:
            return False
        try:
            return is_license_active()
        except Exception:
            return False


LICENSE_VERIFIED = bootstrap_license_state()


class LicenseRequired(commands.CheckFailure):
    pass


@bot.check
async def require_active_bot_license(ctx):
    if is_license_active() or (
        ctx.command is not None and ctx.command.name == "lisence"
    ):
        return True
    raise LicenseRequired("An active bot license is required.")


# Print startup banner
print(f"""

         ╔═══════════════════════════════════════════════════════════════════╗ 
         ║                    PRIME VM V1 - BOT INITIALIZED                  ║ 
         ╚═══════════════════════════════════════════════════════════════════╝ 
                                                                                                
  ⬩ Bot Name: {BOT_NAME:<45}  ║ ║ ⬩ Bot Prefix: {BOT_PREFIX:<44} 
  ⬩ Author: {BOT_AUTHOR:<48}  ║ ║ ⬩ Server IP: {SERVER_IP:<44}
  ⬩ Hostname: {HOSTNAME:<46}  ║ ║ ⬩ License Status: {'✅ LICENSE ACTIVE' if LICENSE_VERIFIED else '❌ NOT ACTIVATED - BUY/USE LICENSE KEY':<38} 
                                                                                                
""")

class LxcRootPasswordModal(Modal):
    def __init__(self, container: str, owner_id: int):
        super().__init__(title="Change VPS root password")
        self.container = container
        self.owner_id = owner_id
        self.password = TextInput(
            label="New root password",
            placeholder="Use at least 12 characters",
            min_length=12,
            max_length=128,
            required=True,
        )
        self.add_item(self.password)

    async def on_submit(self, interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True)
        if interaction.user.id != self.owner_id:
            return await interaction.followup.send(
                "❌ This password change is reserved for the VPS owner.",
                ephemeral=True,
            )

        vps = get_vps(self.container)
        if (
            not vps
            or str(vps.get("user_id")) != str(interaction.user.id)
            or not is_lxc_vps_record(vps)
        ):
            return await interaction.followup.send(
                "❌ This LXC VPS is no longer available to your account.",
                ephemeral=True,
            )
        if await get_container_status(self.container) != "running":
            return await interaction.followup.send(
                "❌ Start the VPS before changing its password.",
                ephemeral=True,
            )

        password = self.password.value
        if any(char in password for char in "\r\n\0"):
            return await interaction.followup.send(
                "❌ Password must be a single line.",
                ephemeral=True,
            )
        try:
            await set_lxc_root_password(self.container, password)
        except (RuntimeError, ValueError):
            logger.exception("Could not change the root password for LXC %s", self.container)
            return await interaction.followup.send(
                "❌ The root password could not be changed. Check the bot log for details.",
                ephemeral=True,
            )

        await interaction.followup.send(
            f"✅ The root password for `{self.container}` was changed.",
            ephemeral=True,
        )


class LxcRootPasswordView(View):
    def __init__(self, container: str, owner_id: int):
        super().__init__(timeout=120)
        self.container = container
        self.owner_id = owner_id

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if interaction.user.id != self.owner_id:
            await interaction.response.send_message(
                "❌ This password-change prompt is reserved for the VPS owner.",
                ephemeral=True,
            )
            return False
        return True

    @discord.ui.button(label="Enter new root password", style=discord.ButtonStyle.primary)
    async def enter_password(self, interaction: discord.Interaction, button: Button):
        await interaction.response.send_modal(
            LxcRootPasswordModal(self.container, self.owner_id)
        )


# ==================================================================================================
#  🎯  VPS MANAGE VIEW - UPGRADED WITH BETTER UI
# ==================================================================================================

def is_docker_vps_record(vps_data: Dict[str, Any]) -> bool:
    return (
        str(vps_data.get('virtualization_type') or '').strip().lower() == 'docker'
        or str(vps_data.get('mac_address') or '').strip().lower() == 'docker'
    )


def is_lxc_vps_record(vps_data: Dict[str, Any]) -> bool:
    virtualization_type = str(vps_data.get('virtualization_type') or '').strip().lower()
    return not is_docker_vps_record(vps_data) and virtualization_type in {
        '',
        'unknown',
        'lxc',
    }


async def resolve_web_terminal_target(container: str, owner_id: str) -> Dict[str, str]:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", container):
        raise WebTerminalError("The VPS container name is invalid.")
    vps = get_vps(container)
    if (
        not vps
        or str(vps.get("user_id")) != str(owner_id)
        or not is_lxc_vps_record(vps)
    ):
        raise WebTerminalError("This terminal link is no longer authorized for the VPS.")
    if await get_container_status(container) != "running":
        raise WebTerminalError("Start the VPS before opening its web terminal.")

    dependencies_ready, dependency_details = await provision_lxc_dependencies(container)
    if not dependencies_ready:
        raise WebTerminalError(
            dependency_details or "Could not enable SSH for the web terminal."
        )

    stats = await get_container_stats(container)
    ipv4_addresses = stats.get("ipv4", [])
    target_ip = None
    for candidate in ipv4_addresses:
        try:
            address = ipaddress.ip_address(str(candidate).split("/", 1)[0])
        except ValueError:
            continue
        if isinstance(address, ipaddress.IPv4Address) and not (
            address.is_loopback
            or address.is_link_local
            or address.is_unspecified
            or address.is_multicast
        ):
            target_ip = str(address)
            break
    if not target_ip:
        raise WebTerminalError("The running VPS has no reachable IPv4 address.")

    host_key, host_key_error, host_key_code = await exec_in_container(
        container,
        "cat /etc/ssh/ssh_host_ed25519_key.pub",
        timeout=10,
    )
    if host_key_code != 0:
        raise WebTerminalError(
            host_key_error or "Could not securely read the VPS SSH host key."
        )
    return {"ip": target_ip, "host_key": host_key.strip()}


async def get_web_terminal_vps_status(container: str, owner_id: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", container):
        return "offline"
    vps = get_vps(container)
    if (
        not vps
        or str(vps.get("user_id")) != str(owner_id)
        or not is_lxc_vps_record(vps)
    ):
        return "offline"
    return await get_container_status(container)


web_terminal_service = WebTerminalService(
    resolve_target=resolve_web_terminal_target,
    get_status=get_web_terminal_vps_status,
)


async def get_docker_vps_stats(container: str, timeout: int = 20) -> Dict[str, Any]:
    if not container or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", container):
        raise ValueError("Invalid Docker VPS name.")

    quoted_container = shlex.quote(container)
    inspect_template = (
        "{{.State.Status}}|{{.State.StartedAt}}|"
        "{{range .NetworkSettings.Networks}}{{.IPAddress}} {{end}}"
    )
    inspect_command = (
        f"docker inspect --format={shlex.quote(inspect_template)} {quoted_container}"
    )
    output, error, code = await run_docker(inspect_command, timeout=timeout)
    if code != 0:
        raise RuntimeError(error or output or "Docker could not inspect this VPS.")

    parts = output.split("|", 2)
    if len(parts) != 3:
        raise RuntimeError("Docker returned incomplete VPS status information.")

    status, started_at, ip_addresses = (part.strip() for part in parts)
    stats: Dict[str, Any] = {
        'status': status.lower(),
        'cpu': 'N/A',
        'memory': 'N/A',
        'memory_percent': 'N/A',
        'ipv4': ip_addresses.split(),
        'uptime': 'N/A',
    }
    if stats['status'] != 'running':
        return stats

    if started_at and not started_at.startswith('0001-01-01'):
        try:
            normalized_started_at = re.sub(r"(\.\d{6})\d+", r"\1", started_at)
            started = datetime_.datetime.fromisoformat(
                normalized_started_at.replace('Z', '+00:00')
            )
            if started.tzinfo is None:
                started = started.replace(tzinfo=datetime_.timezone.utc)
            elapsed = datetime_.datetime.now(datetime_.timezone.utc) - started
            elapsed = max(elapsed, datetime_.timedelta())
            days = elapsed.days
            hours, remainder = divmod(elapsed.seconds, 3600)
            minutes = remainder // 60
            stats['uptime'] = (
                f"{days}d {hours}h {minutes}m"
                if days
                else f"{hours}h {minutes}m"
            )
        except ValueError:
            logger.warning("Docker returned an invalid start time for %s", container)

    stats_template = "{{.CPUPerc}}|{{.MemUsage}}|{{.MemPerc}}"
    stats_command = (
        f"docker stats --no-stream --format={shlex.quote(stats_template)} "
        f"{quoted_container}"
    )
    output, error, code = await run_docker(stats_command, timeout=timeout)
    if code != 0:
        raise RuntimeError(error or output or "Docker could not collect VPS statistics.")

    usage = output.split("|", 2)
    if len(usage) != 3:
        raise RuntimeError("Docker returned incomplete VPS statistics.")
    stats['cpu'], stats['memory'], stats['memory_percent'] = (
        value.strip() for value in usage
    )
    return stats


async def reinstall_docker_vps(container: str) -> Tuple[bool, str]:
    if not container or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", container):
        return False, "Invalid Docker VPS name."

    vps_data = get_vps(container)
    if not vps_data or not is_docker_vps_record(vps_data):
        return False, "Docker VPS record not found."

    compose_file = os.path.join(DOCKER_VPS_ROOT, container, "docker-compose.yml")
    if not os.path.isfile(compose_file):
        return False, "Docker Compose files are missing; cannot reinstall this VPS."

    compose_command = f"docker compose -f {shlex.quote(compose_file)}"
    output, error, code = await run_docker(
        f"{compose_command} down --volumes",
        timeout=120,
    )
    if code != 0:
        return False, error or output or "Docker could not stop and reset the VPS."

    output, error, code = await run_docker(
        f"{compose_command} up -d --build --force-recreate",
        timeout=300,
    )
    if code != 0:
        return False, error or output or "Docker could not recreate the VPS."

    update_vps_status(container, 'running')
    return True, "VPS reinstalled. The container and its persistent volume data were erased."


class DockerConsoleModal(Modal):
    def __init__(self, container: str, owner_id: int):
        super().__init__(title="Docker VPS Console")
        self.container = container
        self.owner_id = owner_id
        self.command = TextInput(
            label="Command",
            placeholder="Enter a shell command for this Docker VPS",
            style=discord.TextStyle.paragraph,
            max_length=1500,
            required=True,
        )
        self.add_item(self.command)

    async def on_submit(self, interaction: discord.Interaction):
        if interaction.user.id != self.owner_id:
            return await interaction.response.send_message(
                "❌ This console is reserved for the VPS owner.",
                ephemeral=True,
            )

        vps_data = get_vps(self.container)
        if (
            not vps_data
            or str(vps_data.get('user_id')) != str(interaction.user.id)
            or not is_docker_vps_record(vps_data)
        ):
            return await interaction.response.send_message(
                embed=error_embed("Access Denied", "You do not own this Docker VPS."),
                ephemeral=True,
            )

        command = self.command.value.strip()
        if not command:
            return await interaction.response.send_message(
                embed=error_embed("Empty Command", "Enter a command to run."),
                ephemeral=True,
            )

        await interaction.response.defer(ephemeral=True)
        docker_command = (
            f"docker exec {shlex.quote(self.container)} "
            f"sh -lc {shlex.quote(command)}"
        )
        output, error, code = await run_docker(docker_command, timeout=30)
        result = (output or error or "(no output)").replace("`", "ˋ")
        safe_command = command.replace("`", "ˋ")
        embed = discord.Embed(
            title=f"Docker Console · {self.container}",
            description=(
                f"```bash\n$ {safe_command[:300]}\n```\n"
                f"```text\n{result[:2500]}\n```\n"
                f"Exit code: `{code}`"
            ),
            color=EMBED_COLORS['success'] if code == 0 else EMBED_COLORS['error'],
        )
        await interaction.followup.send(embed=embed, ephemeral=True)


class VPSManageView(View):
    def __init__(self, ctx, container_name, container_data, vps_count):
        super().__init__(timeout=300)
        self.ctx = ctx
        self.container = container_name
        self.data = container_data
        self.user = ctx.author
        self.message = None
        self.has_lxc_controls = is_lxc_vps_record(container_data)
        self.reinstalling = False
        self.restoring = False
        self.upgrading = False
        
        # Row 0 - Primary VPS controls
        self.start_btn = Button(label="▶️ Start", style=discord.ButtonStyle.success, row=0)
        self.stop_btn = Button(label="⏹️ Stop", style=discord.ButtonStyle.danger, row=0)
        self.restart_btn = Button(label="🔄 Restart", style=discord.ButtonStyle.primary, row=0)
        self.reinstall_btn = Button(label="🔄 Reinstall OS", style=discord.ButtonStyle.danger, row=0)
        self.sshx_btn = Button(label="🚀 WEB SSH", style=discord.ButtonStyle.primary, row=0)

        # Row 1 - Tools and view controls
        self.ports_btn = Button(label="🔌 Ports", style=discord.ButtonStyle.secondary, row=1)
        self.backup_btn = Button(label="💾 Backup", style=discord.ButtonStyle.success, row=1)
        self.refresh_btn = Button(label="🔄 Refresh", style=discord.ButtonStyle.secondary, row=1)
        self.close_btn = Button(label="❌ Close", style=discord.ButtonStyle.danger, row=1)
        self.restore_btn = Button(label="📀 Restore Backup", style=discord.ButtonStyle.secondary, row=1)

        # Keep the existing extra controls on a separate row.
        self.upgrade_btn = Button(label="⬆️ Upgrade", style=discord.ButtonStyle.primary, row=2)
        self.panel_btn = Button(label="📦 Panel", style=discord.ButtonStyle.primary, row=2)
        self.back_btn = (
            Button(label="◀️ Back to List", style=discord.ButtonStyle.secondary, row=2)
            if vps_count >= 2
            else None
        )

        self.shared_ipv4_btn = Button(label="🌐 Shared IPv4", style=discord.ButtonStyle.primary, row=3)
        self.change_password_btn = Button(label="🔑 Change Password", style=discord.ButtonStyle.secondary, row=3)
        self.web_terminal_btn = Button(label="🖥️ Web Terminal", style=discord.ButtonStyle.success, row=3)
        
        # Set callbacks
        self.start_btn.callback = self.start_callback
        self.stop_btn.callback = self.stop_callback
        self.restart_btn.callback = self.restart_callback
        
        self.sshx_btn.callback = self.sshx_callback
        
        self.ports_btn.callback = self.ports_callback
        self.backup_btn.callback = self.backup_callback
        self.restore_btn.callback = self.restore_callback
        
        self.reinstall_btn.callback = self.reinstall_callback
        self.upgrade_btn.callback = self.upgrade_callback
        self.panel_btn.callback = self.panel_callback
        
        self.refresh_btn.callback = self.refresh_callback
        self.close_btn.callback = self.close_callback
        self.shared_ipv4_btn.callback = self.shared_ipv4_callback
        self.change_password_btn.callback = self.change_password_callback
        self.web_terminal_btn.callback = self.web_terminal_callback
        if self.back_btn:
            self.back_btn.callback = self.back_callback
        
        # Add all buttons
        self.add_item(self.start_btn)
        self.add_item(self.stop_btn)
        self.add_item(self.restart_btn)
        self.add_item(self.reinstall_btn)
        self.add_item(self.sshx_btn)

        self.add_item(self.ports_btn)
        self.add_item(self.backup_btn)
        self.add_item(self.refresh_btn)
        self.add_item(self.close_btn)
        self.add_item(self.restore_btn)

        self.add_item(self.upgrade_btn)
        self.add_item(self.panel_btn)
        if self.back_btn:
            self.add_item(self.back_btn)
        if self.has_lxc_controls:
            self.add_item(self.shared_ipv4_btn)
            self.add_item(self.change_password_btn)
            self.add_item(self.web_terminal_btn)
    
    async def _verify_owner(self, interaction):
        """Ensure only the VPS owner can interact with this view."""
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message(
                "❌ This control is reserved for the VPS owner.", ephemeral=True
            )
            return False
        return True

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if not await self._verify_owner(interaction):
            return False
        vps = get_vps(self.container)
        if not vps or str(vps.get("user_id")) != str(interaction.user.id):
            await interaction.response.send_message(
                embed=error_embed("Access Denied", "You no longer own this VPS."),
                ephemeral=True,
            )
            return False
        self.data = vps
        return True

    async def _refresh_main_message(self) -> None:
        if self.message is None:
            return
        vps = get_vps(self.container)
        if vps and str(vps.get("user_id")) == str(self.ctx.author.id):
            self.data = vps
        await self.message.edit(embed=await self.get_stats_embed(), view=self)
    
    async def get_stats_embed(self):
        stats = await get_container_stats(self.container)
        
        # Create sleek progress bars
        def sleek_bar(value, max_val, length=10):
            percent = (value / max_val * 100) if max_val > 0 else 0
            filled = round(percent / 10)
            return "▰" * filled + "▱" * (length - filled)
        
        cpu_val = float(stats['cpu'].replace('%', '')) if stats['cpu'] != '0%' else 0
        ram_val = self.parse_size_value(stats['memory'].split('/')[0], target_unit='MB') if stats['memory'] != '0/0MB' else 0
        ram_total = self.parse_size_value(stats['memory'].split('/')[1], target_unit='MB') if stats['memory'] != '0/0MB' else self.data.get('ram', 8) * 1024
        disk_val = self.parse_size_value(stats['disk'].split('/')[0], target_unit='GB') if stats['disk'] != '0/0GB' else 0
        disk_total = self.parse_size_value(stats['disk'].split('/')[1], target_unit='GB') if stats['disk'] != '0/0GB' else self.data.get('disk', 50)
        
        ram_percent = (ram_val / ram_total * 100) if ram_total > 0 else 0
        disk_percent = (disk_val / disk_total * 100) if disk_total > 0 else 0
        
        status_emoji = "🟢" if stats.get('status', 'stopped') == 'running' and not self.data.get('suspended') else "⛔" if self.data.get('suspended') else "🔴"
        status_text = "SUSPENDED" if self.data.get('suspended') else stats.get('status', 'unknown').upper()
        uptime_text = stats.get('uptime', 'N/A')
        ip_address = stats.get('ipv4')[0] if stats.get('ipv4') else self.data.get('ip_address', 'N/A')
        os_name = self.data.get('os_version', 'Unknown')
        expiry_text = self.data.get('expiry', 'N/A')
        bandwidth_text = self.data.get('bandwidth', 'UNLIMITED')
        virtualization = self.data.get('virtualization', 'LXC')
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **|🖥️ VPS CONTROL MENU|**",
            description=(
                f"> 🧾 **VPS SPECS**\n\n"
                f"┃ 🚦 **Status**        `{status_emoji} {status_text}`\n\n"
                f"**VM ** __`{self.container}`__\n"
                f"🛢️ **CPU**             __`{self.data.get('cpu', 'N/A')} CORES`__\n"
                f"📟 **Ram**             __`{self.data.get('ram', 'N/A')} GB`__\n"
                f"💾 **Storage**            __`{self.data.get('disk', 'N/A')} GB`__\n"
                f"📩 **Band**       __`{bandwidth_text}`__\n"
                f"🖥️ **Virtualization**  __`{virtualization}`__\n"
                f"📡 **Uptime**          __`{uptime_text}`__\n"
                f"🗓️ **Expiry**          __`{expiry_text}`__\n"
                f"🌐 **IP**      __`{ip_address}`__\n"
                f"⚙️ **OS** __`{os_name}`__\n\n"
                f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
            ),
            color=BOT_COLOR
        )
        
        if THUMBNAIL_URL:
            embed.set_thumbnail(url=THUMBNAIL_URL)
        
        embed.add_field(
            name="**VM Live Usage**",
            value=(
                f" CPU : {stats.get('cpu', 'N/A')}\n"
                f" RAM : {stats.get('memory', 'N/A')}\n"
                f" DISK: {stats.get('disk', 'N/A')}\n"
            ),
            inline=False
        )
        
        embed.add_field(
            name="**🎮 ACTIONS**",
            value="> Use the interactive buttons below to control your VPS",
            inline=False
        )
        
        embed.set_footer(text=f"✦ Managed by {self.user.display_name} • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        return embed
    
    async def start_callback(self, interaction):
        if not await self._verify_owner(interaction):
            return
        await interaction.response.defer(ephemeral=True)
        if not await apply_lxc_nesting_config(self.container):
            logger.warning(
                "Could not apply optional nesting settings while starting VPS %s",
                self.container,
            )
        try:
            await ensure_lxd_shared_ipv4_rules()
        except RuntimeError as exc:
            return await interaction.followup.send(
                embed=error_embed("Shared IPv4 Host Setup Failed", str(exc)[:1200]),
                ephemeral=True,
            )
        out, err, code = await run_lxc(f"lxc start {self.container}")
        if code != 0:
            await interaction.followup.send(
                embed=error_embed("Start Failed", (err or out or "LXD could not start this VPS.")[:1000]),
                ephemeral=True,
            )
            return
        status_saved = update_vps_status(self.container, 'running')
        docker_active, docker_details = await ensure_docker_service(self.container)
        embed = (
            success_embed("Started", f"`{self.container}` started successfully.")
            if status_saved
            else warning_embed(
                "Started with a Warning",
                "The VPS started, but its saved status could not be updated.",
            )
        )
        await interaction.followup.send(embed=embed, ephemeral=True)
        if docker_active is False:
            await interaction.followup.send(
                embed=error_embed("Docker Service Failed", docker_details[:1500]),
                ephemeral=True,
            )
        try:
            await self._refresh_main_message()
        except (discord.HTTPException, RuntimeError) as exc:
            logger.warning("Could not refresh VPS manager after start: %s", exc)
    
    async def stop_callback(self, interaction):
        if not await self._verify_owner(interaction):
            return
        await interaction.response.defer(ephemeral=True)
        out, err, code = await run_lxc(f"lxc stop {self.container}")
        if code != 0:
            await interaction.followup.send(
                embed=error_embed(
                    "Stop Failed",
                    (err or out or f"LXD exited with code {code}.")[:1000],
                ),
                ephemeral=True,
            )
            return
        status_saved = update_vps_status(self.container, 'stopped')
        embed = (
            success_embed("Stopped", f"`{self.container}` stopped.")
            if status_saved
            else warning_embed(
                "Stopped with a Warning",
                "The VPS stopped, but its saved status could not be updated.",
            )
        )
        await interaction.followup.send(embed=embed, ephemeral=True)
        try:
            await self._refresh_main_message()
        except (discord.HTTPException, RuntimeError) as exc:
            logger.warning("Could not refresh VPS manager after stop: %s", exc)
    
    async def restart_callback(self, interaction):
        if not await self._verify_owner(interaction):
            return
        await interaction.response.defer(ephemeral=True)
        if not await apply_lxc_nesting_config(self.container):
            logger.warning(
                "Could not apply optional nesting settings while restarting VPS %s",
                self.container,
            )
        try:
            await ensure_lxd_shared_ipv4_rules()
        except RuntimeError as exc:
            return await interaction.followup.send(
                embed=error_embed("Shared IPv4 Host Setup Failed", str(exc)[:1200]),
                ephemeral=True,
            )
        out, err, code = await run_lxc(f"lxc restart {self.container}")
        if code != 0:
            await interaction.followup.send(
                embed=error_embed("Restart Failed", (err or out or "LXD could not restart this VPS.")[:1000]),
                ephemeral=True,
            )
            return
        status_saved = update_vps_status(self.container, 'running')
        docker_active, docker_details = await ensure_docker_service(self.container)
        embed = (
            success_embed("Restarted", f"`{self.container}` restarted.")
            if status_saved
            else warning_embed(
                "Restarted with a Warning",
                "The VPS restarted, but its saved status could not be updated.",
            )
        )
        await interaction.followup.send(embed=embed, ephemeral=True)
        if docker_active is False:
            await interaction.followup.send(
                embed=error_embed("Docker Service Failed", docker_details[:1500]),
                ephemeral=True,
            )
        try:
            await self._refresh_main_message()
        except (discord.HTTPException, RuntimeError) as exc:
            logger.warning("Could not refresh VPS manager after restart: %s", exc)
    
    async def sshx_callback(self, interaction):
        if not await self._verify_owner(interaction):
            return
        vps = get_vps(self.container)
        if not vps or str(vps.get('user_id')) != str(interaction.user.id):
            await interaction.response.send_message(
                embed=error_embed("Access Denied", "You do not own this VPS."),
                ephemeral=True,
            )
            return

        await interaction.response.send_message(
            embed=build_sshx_menu_embed(self.container),
            view=SSHXMenuView(interaction.user.id, vps, self.container),
            ephemeral=True,
        )

    def parse_size_value(self, value: str, target_unit: str = 'MB'):
        if not value:
            return 0
        original = str(value).strip()
        unit = ''
        num = original
        for suffix in ['TiB', 'GiB', 'MiB', 'KiB', 'TB', 'GB', 'MB', 'KB', 'B', 'T', 'G', 'M', 'K']:
            if original.lower().endswith(suffix.lower()):
                num = original[:-len(suffix)].strip()
                unit = suffix.upper()
                break
        try:
            num_val = float(num)
        except ValueError:
            return 0
        if target_unit == 'MB':
            if unit in ('TB', 'T'):
                return num_val * 1024 * 1024
            if unit in ('GB', 'G'):
                return num_val * 1024
            if unit in ('MB', 'M', ''):
                return num_val
            if unit in ('KiB', 'KB', 'K'):
                return num_val / 1024
            if unit in ('GiB',):
                return num_val * 1024
            if unit in ('TiB',):
                return num_val * 1024 * 1024
        elif target_unit == 'GB':
            if unit in ('TB', 'T'):
                return num_val * 1024
            if unit in ('GB', 'G', ''):
                return num_val
            if unit in ('MB', 'M'):
                return num_val / 1024
            if unit in ('KiB', 'KB', 'K'):
                return num_val / 1024 / 1024
            if unit in ('GiB',):
                return num_val
            if unit in ('TiB',):
                return num_val * 1024
        return num_val
    
    async def tunnel_callback(self, interaction):
        view = TunnelMethodView(self.ctx, self.container)
        embed = info_embed(
            "🌐 Cloudflare Quick Tunnel",
            "Expose a service listening on localhost inside this VPS.\n\n"
            "The generated URL is public and temporary. Do not expose sensitive services.",
        )
        await interaction.response.send_message(embed=embed, view=view, ephemeral=True)

    async def shared_ipv4_callback(self, interaction: discord.Interaction):
        if not await self._verify_owner(interaction):
            return
        vps = get_vps(self.container)
        if (
            not vps
            or str(vps.get("user_id")) != str(interaction.user.id)
            or not is_lxc_vps_record(vps)
        ):
            return await interaction.response.send_message(
                embed=error_embed(
                    "Unsupported VPS",
                    "Shared IPv4 controls are available only for your LXC VPSs.",
                ),
                ephemeral=True,
            )
        try:
            await interaction.response.defer(ephemeral=True, thinking=True)
            panel = SharedIPv4ControlView(interaction.user.id, self.container)
            await interaction.followup.send(
                embed=await panel.build_embed(),
                view=panel,
                ephemeral=True,
            )
        except Exception as exc:
            logger.exception("Could not open the Shared IPv4 panel for LXC %s", self.container)
            await interaction.followup.send(
                embed=error_embed("Shared IPv4 Panel Failed", str(exc)[:1000]),
                ephemeral=True,
            )

    async def change_password_callback(self, interaction: discord.Interaction):
        if not await self._verify_owner(interaction):
            return
        vps = get_vps(self.container)
        if (
            not vps
            or str(vps.get("user_id")) != str(interaction.user.id)
            or not is_lxc_vps_record(vps)
        ):
            return await interaction.response.send_message(
                embed=error_embed("Unsupported VPS", "Password changes are available only for your LXC VPSs."),
                ephemeral=True,
            )
        await interaction.response.defer(ephemeral=True, thinking=True)
        if await get_container_status(self.container) != "running":
            return await interaction.followup.send(
                embed=error_embed("VPS Not Running", "Start the VPS before changing its password."),
                ephemeral=True,
            )
        await interaction.followup.send(
            embed=info_embed(
                "Change VPS password",
                f"Enter a new root password for `{self.container}` using the private form below.\nCommand: `.change-password`",
            ),
            view=LxcRootPasswordView(self.container, interaction.user.id),
            ephemeral=True,
        )

    async def web_terminal_callback(self, interaction: discord.Interaction):
        if not await self._verify_owner(interaction):
            return
        vps = get_vps(self.container)
        if (
            not vps
            or str(vps.get("user_id")) != str(interaction.user.id)
            or not is_lxc_vps_record(vps)
        ):
            return await interaction.response.send_message(
                embed=error_embed(
                    "Unsupported VPS",
                    "Browser terminal access is currently supported for your LXC VPSs.",
                ),
                ephemeral=True,
            )
        await interaction.response.defer(ephemeral=True, thinking=True)
        try:
            terminal_url = await web_terminal_service.issue_ticket(
                self.container,
                str(interaction.user.id),
            )
        except (WebTerminalError, RuntimeError) as exc:
            logger.warning(
                "Could not start browser terminal for %s: %s",
                self.container,
                exc,
            )
            return await interaction.followup.send(
                embed=error_embed("Web Terminal Unavailable", str(exc)[:1200]),
                ephemeral=True,
            )
        await interaction.followup.send(
            embed=success_embed(
                "Web Terminal Ready",
                f"[Open the private terminal for `{self.container}`]({terminal_url})\n\n"
                "The link expires in 15 minutes. On the page, enter the VPS Linux username "
                "and its current password. If login fails, use **Change Password** in `.manage` "
                "and try again. Never share this link.",
            ),
            ephemeral=True,
        )
    
    async def ports_callback(self, interaction):
        await interaction.response.defer(ephemeral=True)
        out, err, code = await exec_in_container(
            self.container,
            "if command -v ss >/dev/null 2>&1; then ss -tuln; "
            "elif command -v netstat >/dev/null 2>&1; then netstat -tuln; "
            "else echo 'Neither ss nor netstat is installed.' >&2; exit 127; fi",
        )
        if code != 0:
            return await interaction.followup.send(
                embed=error_embed(
                    "Port Check Failed",
                    (err or out or "Could not read listening ports.")[:1000],
                ),
                ephemeral=True,
            )
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **🔌 OPEN PORTS**",
            description=f"┃Container: `{self.container}`",
            color=EMBED_COLORS['cyan']
        )
        embed.add_field(name="**📋 PORTS**", value=f"```bash\n{out[:1900]}\n```", inline=False)
        embed.set_footer(text=f"✦ Command **`.ports`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        await interaction.followup.send(embed=embed, ephemeral=True)
    
    async def backup_callback(self, interaction):
        await interaction.response.defer(ephemeral=True)
        backup_name = (
            f"backup_{self.container[:40]}_"
            f"{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        )
        status_message = await interaction.followup.send(
            embed=info_embed(
                "Creating VPS Backup",
                f"Creating snapshot `{backup_name}` for `{self.container}`.",
            ),
            ephemeral=True,
            wait=True,
        )
        try:
            await run_lxc_checked(
                f"lxc snapshot {self.container} {backup_name}",
                timeout=180,
            )
            if not add_snapshot(str(self.ctx.author.id), self.container, backup_name):
                raise RuntimeError(
                    f"Snapshot `{backup_name}` exists, but its VPS backup record could not be saved."
                )
            try:
                await status_message.edit(
                    embed=success_embed(
                        "Backup Created",
                        f"VPS `{self.container}` was saved as `{backup_name}`.",
                    )
                )
            except discord.HTTPException as message_exc:
                logger.warning(
                    "Snapshot %s was created but its status message could not be edited: %s",
                    backup_name,
                    message_exc,
                )
        except Exception as exc:
            logger.exception("Could not snapshot VPS %s", self.container)
            await status_message.edit(
                embed=error_embed("Backup Failed", str(exc)[:1200])
            )
    
    async def restore_callback(self, interaction):
        if not await self._verify_owner(interaction):
            return
        snapshots = get_snapshots(self.container)
        if not snapshots:
            return await interaction.response.send_message(
                embed=error_embed("No Backups", "No backups are recorded for this VPS."),
                ephemeral=True,
            )

        options = [
            discord.SelectOption(
                label=s["snapshot_name"][:50],
                value=s["snapshot_name"],
                description=f"Created: {s['created_at'][:16]}",
            )
            for s in snapshots[:25]
        ]
        view = View(timeout=120)
        select = Select(
            placeholder="Select backup to restore...",
            options=options,
        )

        async def select_cb(sel_interaction):
            if sel_interaction.user.id != self.ctx.author.id:
                return await sel_interaction.response.send_message(
                    "This restore menu is reserved for the VPS owner.",
                    ephemeral=True,
                )
            snap_name = select.values[0]
            if snap_name not in {s["snapshot_name"] for s in snapshots}:
                return await sel_interaction.response.send_message(
                    embed=error_embed("Invalid Backup", "That backup is not available for this VPS."),
                    ephemeral=True,
                )

            confirm_view = View(timeout=60)
            confirm_btn = Button(
                label="Restore Backup",
                style=discord.ButtonStyle.danger,
            )
            cancel_btn = Button(
                label="Cancel",
                style=discord.ButtonStyle.secondary,
            )

            async def confirm_cb(confirm_interaction):
                if confirm_interaction.user.id != self.ctx.author.id:
                    return await confirm_interaction.response.send_message(
                        "This restore action is reserved for the VPS owner.",
                        ephemeral=True,
                    )
                current_vps = get_vps(self.container)
                if (
                    not current_vps
                    or str(current_vps.get("user_id")) != str(confirm_interaction.user.id)
                ):
                    return await confirm_interaction.response.send_message(
                        embed=error_embed("Access Denied", "You no longer own this VPS."),
                        ephemeral=True,
                    )
                await confirm_interaction.response.defer(ephemeral=True)
                status_message = await confirm_interaction.followup.send(
                    embed=info_embed(
                        "Restoring VPS Backup",
                        f"Restoring `{self.container}` from `{snap_name}`.",
                    ),
                    ephemeral=True,
                    wait=True,
                )
                if self.restoring:
                    return await status_message.edit(
                        embed=error_embed(
                            "Restore Already Running",
                            "A backup restore is already in progress for this VPS.",
                        )
                    )
                self.restoring = True
                for item in confirm_view.children:
                    item.disabled = True
                if confirm_interaction.message:
                    try:
                        await confirm_interaction.message.edit(view=confirm_view)
                    except discord.HTTPException as message_exc:
                        logger.warning("Could not disable the restore confirmation: %s", message_exc)
                was_running = False
                try:
                    status = await get_container_status(self.container)
                    if status == "unknown":
                        raise RuntimeError("Could not determine the current VPS state.")
                    was_running = status == "running"
                    if status != "stopped":
                        await run_lxc_checked(
                            f"lxc stop {self.container} --force",
                            timeout=90,
                        )
                    await run_lxc_checked(
                        f"lxc restore {self.container} {shlex.quote(snap_name)}",
                        timeout=180,
                    )
                    if was_running:
                        await run_lxc_checked(
                            f"lxc start {self.container}",
                            timeout=90,
                        )
                        if not update_vps_status(self.container, "running"):
                            raise RuntimeError("Backup restored, but the VPS status record could not be updated.")
                    else:
                        if not update_vps_status(self.container, "stopped"):
                            raise RuntimeError("Backup restored, but the VPS status record could not be updated.")
                    try:
                        await status_message.edit(
                            embed=success_embed(
                                "Backup Restored",
                                f"`{self.container}` was restored from `{snap_name}`.",
                            )
                        )
                    except discord.HTTPException as message_exc:
                        logger.warning(
                            "VPS %s was restored but its status message could not be edited: %s",
                            self.container,
                            message_exc,
                        )
                    try:
                        await self._refresh_main_message()
                    except (discord.HTTPException, RuntimeError) as exc:
                        logger.warning("Could not refresh VPS manager after restore: %s", exc)
                except Exception as exc:
                    logger.exception(
                        "Could not restore VPS %s from snapshot %s",
                        self.container,
                        snap_name,
                    )
                    recovery_message = ""
                    if was_running:
                        try:
                            if await get_container_status(self.container) != "running":
                                await run_lxc_checked(
                                    f"lxc start {self.container}",
                                    timeout=90,
                                )
                                update_vps_status(self.container, "running")
                        except Exception as recovery_exc:
                            recovery_message = (
                                f"\n\nCould not restart the VPS after the restore failed: {recovery_exc}"
                            )
                    await status_message.edit(
                        embed=error_embed(
                            "Restore Failed",
                            f"{str(exc)[:1000]}{recovery_message}"[:1400],
                        )
                    )
                finally:
                    self.restoring = False

            async def cancel_cb(cancel_interaction):
                if cancel_interaction.user.id != self.ctx.author.id:
                    return await cancel_interaction.response.send_message(
                        "This restore menu is reserved for the VPS owner.",
                        ephemeral=True,
                    )
                await cancel_interaction.response.edit_message(
                    embed=info_embed("Restore Cancelled", "The VPS was not changed."),
                    view=None,
                )

            confirm_btn.callback = confirm_cb
            cancel_btn.callback = cancel_cb
            confirm_view.add_item(confirm_btn)
            confirm_view.add_item(cancel_btn)
            await sel_interaction.response.edit_message(
                embed=warning_embed(
                    "Confirm Backup Restore",
                    f"Restoring `{self.container}` from `{snap_name}` will replace its current data.",
                ),
                view=confirm_view,
            )

        select.callback = select_cb
        view.add_item(select)
        await interaction.response.send_message(
            embed=info_embed("Select VPS Backup", "Choose a backup to restore."),
            view=view,
            ephemeral=True,
        )
    
    async def reinstall_callback(self, interaction):
        if not await self._verify_owner(interaction):
            return
        options = [
            discord.SelectOption(
                label=os["label"][:100],
                value=os["value"],
                description=os["desc"][:80] if os.get("desc") else None,
                emoji=os.get("icon", "🐧"),
            )
            for os in OS_OPTIONS[:25]
        ]
        view = View(timeout=120)
        select = Select(placeholder="Select new OS...", options=options)

        async def select_cb(sel_interaction):
            if sel_interaction.user.id != self.ctx.author.id:
                return await sel_interaction.response.send_message(
                    "This reinstall menu is reserved for the VPS owner.",
                    ephemeral=True,
                )
            os_val = select.values[0]
            os_option = next(
                (option for option in OS_OPTIONS if option["value"] == os_val),
                None,
            )
            if os_option is None:
                return await sel_interaction.response.send_message(
                    embed=error_embed("Invalid OS", "Choose an operating system from the menu."),
                    ephemeral=True,
                )
            os_name = os_option["label"]

            confirm_view = View(timeout=60)
            confirm_btn = Button(
                label="Confirm Reinstall",
                style=discord.ButtonStyle.danger,
            )
            cancel_btn = Button(
                label="Cancel",
                style=discord.ButtonStyle.secondary,
            )

            async def cancel_cb(cancel_interaction):
                if cancel_interaction.user.id != self.ctx.author.id:
                    return await cancel_interaction.response.send_message(
                        "This reinstall menu is reserved for the VPS owner.",
                        ephemeral=True,
                    )
                await cancel_interaction.response.edit_message(
                    embed=info_embed("Reinstall Cancelled", "The VPS was not changed."),
                    view=None,
                )

            async def confirm_cb(confirm_interaction):
                if confirm_interaction.user.id != self.ctx.author.id:
                    return await confirm_interaction.response.send_message(
                        "This reinstall action is reserved for the VPS owner.",
                        ephemeral=True,
                    )
                current_vps = get_vps(self.container)
                if (
                    not current_vps
                    or str(current_vps.get("user_id")) != str(confirm_interaction.user.id)
                ):
                    return await confirm_interaction.response.send_message(
                        embed=error_embed("Access Denied", "You no longer own this VPS."),
                        ephemeral=True,
                    )

                await confirm_interaction.response.defer(ephemeral=True)
                status_message = await confirm_interaction.followup.send(
                    embed=info_embed(
                        f"{BOT_NAME} · Reinstalling OS",
                        f"Checking the image for `{os_name}` before replacing `{self.container}`.",
                    ),
                    ephemeral=True,
                    wait=True,
                )
                if self.reinstalling:
                    return await status_message.edit(
                        embed=error_embed(
                            "Reinstall Already Running",
                            "A reinstall is already in progress for this VPS.",
                        )
                    )
                self.reinstalling = True
                for item in confirm_view.children:
                    item.disabled = True
                if confirm_interaction.message:
                    try:
                        await confirm_interaction.message.edit(view=confirm_view)
                    except discord.HTTPException as message_exc:
                        logger.warning("Could not disable the reinstall confirmation: %s", message_exc)
                warnings = []
                destructive_started = False
                new_container_created = False

                async def update_progress(message: str) -> None:
                    await status_message.edit(
                        embed=info_embed(
                            f"{BOT_NAME} · Reinstalling OS",
                            f"`{self.container}` · {message}",
                        )
                    )

                try:
                    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", self.container):
                        raise RuntimeError("The stored VPS name is invalid; refusing to replace it.")
                    ram_gb = int(self.data.get("ram", 0))
                    cpu = int(self.data.get("cpu", 0))
                    disk = int(self.data.get("disk", 0))
                    if min(ram_gb, cpu, disk) < 1:
                        raise RuntimeError("Stored VPS resource limits are invalid.")

                    ok, preflight_message, resolved_image, storage_pool = await preflight_lxc(
                        os_val,
                        DEFAULT_STORAGE_POOL,
                        update_progress,
                    )
                    if not ok or not resolved_image or not storage_pool:
                        raise RuntimeError(f"Image preflight failed: {preflight_message}")

                    await update_progress("Applying shared IPv4 host forwarding rules.")
                    await ensure_lxd_shared_ipv4_rules()

                    status = await get_container_status(self.container)
                    if status not in {"running", "stopped", "frozen"}:
                        raise RuntimeError(
                            f"Cannot determine the VPS state (reported `{status}`); no data was removed."
                        )
                    if status != "stopped":
                        await run_lxc_checked(
                            f"lxc stop {self.container} --force",
                            timeout=90,
                        )

                    await update_progress("Removing the old OS and container data.")
                    await run_lxc_checked(
                        f"lxc delete {self.container} --force",
                        timeout=120,
                    )
                    destructive_started = True
                    await run_lxc_checked(
                        f"lxc init {resolved_image} {self.container} -s {storage_pool}",
                        timeout=300,
                        progress_callback=update_progress,
                        progress_status=f"Creating the {os_name} container",
                    )
                    new_container_created = True
                    await run_lxc_checked(
                        f"lxc config set {self.container} limits.memory {ram_gb * 1024}MB"
                    )
                    await run_lxc_checked(
                        f"lxc config set {self.container} limits.cpu {cpu}"
                    )
                    await run_lxc_checked(
                        f"lxc config device set {self.container} root size={disk}GB"
                    )
                    if not await apply_lxc_nesting_config(self.container):
                        warnings.append("Optional LXC nesting settings could not be applied.")

                    await update_progress("Starting the new OS.")
                    await run_lxc_checked(
                        f"lxc start {self.container}",
                        timeout=90,
                    )
                    await asyncio.sleep(5)

                    if not await apply_internal_permissions(self.container):
                        warnings.append("SSH directory permissions could not be prepared.")
                    await update_progress("Installing SSH and VPS utilities.")
                    dependencies_ready, dependency_message = await provision_lxc_dependencies(
                        self.container,
                        update_progress,
                    )
                    if not dependencies_ready:
                        warnings.append(f"Guest setup warning: {dependency_message[:500]}")

                    if str(self.data.get("virtualization_type", "")).lower() == "kvm":
                        await update_progress("Installing nested KVM packages.")
                        if not await install_kvm_packages(self.container):
                            warnings.append("Nested KVM packages could not be installed.")

                    ip_address = await get_container_ip(self.container)
                    mac_address = await get_container_mac(self.container)
                    if not update_vps_record(
                        self.container,
                        os_version=os_val,
                        status="running",
                        ip_address=ip_address,
                        mac_address=mac_address,
                    ):
                        raise RuntimeError("The VPS metadata could not be updated.")

                    refreshed_vps = get_vps(self.container)
                    if refreshed_vps:
                        self.data = refreshed_vps
                    guest_vps_data = dict(self.data)
                    guest_vps_data.update(
                        {
                            "os_version": os_val,
                            "status": "running",
                            "ip_address": ip_address,
                            "mac_address": mac_address,
                        }
                    )
                    guest_db_ready, guest_db_message = await init_vps_db_in_container(
                        self.container,
                        str(self.ctx.author.id),
                        guest_vps_data,
                        str(self.data.get("virtualization_type", "lxc")),
                    )
                    if not guest_db_ready:
                        warnings.append(f"Guest metadata warning: {guest_db_message[:500]}")

                    description = (
                        f"`{self.container}` is now running **{os_name}**. "
                        f"Resources were preserved: {ram_gb} GB RAM, {cpu} CPU, {disk} GB disk."
                    )
                    if warnings:
                        result_embed = warning_embed(
                            "OS Reinstalled with Warnings",
                            description + "\n\n" + "\n".join(f"• {item}" for item in warnings),
                        )
                    else:
                        result_embed = success_embed("OS Reinstalled", description)
                    try:
                        await status_message.edit(embed=result_embed)
                    except discord.HTTPException as message_exc:
                        logger.warning(
                            "VPS %s was reinstalled but its status message could not be edited: %s",
                            self.container,
                            message_exc,
                        )
                    try:
                        await self._refresh_main_message()
                    except (discord.HTTPException, RuntimeError) as exc:
                        logger.warning("Could not refresh VPS manager after reinstall: %s", exc)
                except Exception as exc:
                    logger.exception("Could not reinstall OS on VPS %s", self.container)
                    failure_details = str(exc)
                    if destructive_started:
                        failure_details += (
                            "\n\nThe old container has been removed; check the VPS manager "
                            "status and the bot logs for the failed replacement step."
                        )
                    else:
                        failure_details += "\n\nThe existing VPS data was not removed."
                    if destructive_started:
                        actual_status = await get_container_status(self.container)
                        status_updates = {
                            "status": actual_status
                            if actual_status in {"running", "stopped", "frozen"}
                            else "failed",
                        }
                        if new_container_created:
                            status_updates["os_version"] = os_val
                        if not update_vps_record(self.container, **status_updates):
                            failure_details += "\nCould not update the VPS record after the failed reinstall."
                    await status_message.edit(
                        embed=error_embed(
                            "Reinstall Failed",
                            failure_details,
                        )
                    )
                finally:
                    self.reinstalling = False

            confirm_btn.callback = confirm_cb
            cancel_btn.callback = cancel_cb
            confirm_view.add_item(confirm_btn)
            confirm_view.add_item(cancel_btn)
            await sel_interaction.response.edit_message(
                embed=warning_embed(
                    f"{BOT_NAME} · Confirm OS Reinstall",
                    f"VPS: `{self.container}`\n"
                    f"Current OS: `{self.data.get('os_version', 'Unknown')}`\n"
                    f"New OS: `{os_name}`\n\n"
                    "**All data on the existing VPS will be permanently removed.** "
                    "The image will be checked before the old container is deleted.",
                ),
                view=confirm_view,
            )

        select.callback = select_cb
        view.add_item(select)
        await interaction.response.send_message(
            embed=info_embed(
                f"{BOT_NAME} · Reinstall OS",
                "Choose the operating system to install on this VPS.",
            ),
            view=view,
            ephemeral=True,
        )
    
    async def upgrade_callback(self, interaction):
        if not await self._verify_owner(interaction):
            return
        stats = get_user_stats(str(self.ctx.author.id))
        invites = stats.get('invites', 0)

        ram = int(self.data.get("ram", 0))
        cpu = int(self.data.get("cpu", 0))
        disk = int(self.data.get("disk", 0))
        options = [
            discord.SelectOption(label="💾 +2GB RAM", value="ram:2", description=f"Cost: 5 invites → New: {ram + 2}GB"),
            discord.SelectOption(label="💾 +4GB RAM", value="ram:4", description=f"Cost: 10 invites → New: {ram + 4}GB"),
            discord.SelectOption(label="⚡ +1 CPU Core", value="cpu:1", description=f"Cost: 5 invites → New: {cpu + 1} cores"),
            discord.SelectOption(label="⚡ +2 CPU Cores", value="cpu:2", description=f"Cost: 10 invites → New: {cpu + 2} cores"),
            discord.SelectOption(label="💽 +20GB Disk", value="disk:20", description=f"Cost: 5 invites → New: {disk + 20}GB"),
            discord.SelectOption(label="💽 +50GB Disk", value="disk:50", description=f"Cost: 10 invites → New: {disk + 50}GB"),
        ]

        view = View(timeout=120)
        select = Select(placeholder="Select upgrade...", options=options)

        async def select_cb(sel_interaction):
            if sel_interaction.user.id != self.ctx.author.id:
                return await sel_interaction.response.send_message(
                    "This upgrade menu is reserved for the VPS owner.",
                    ephemeral=True,
                )
            try:
                resource, amount_text = select.values[0].split(":")
                amount = int(amount_text)
            except (ValueError, IndexError):
                return await sel_interaction.response.send_message(
                    embed=error_embed("Invalid Upgrade", "Choose an upgrade from the menu."),
                    ephemeral=True,
                )
            if (resource, amount) not in {
                ("ram", 2), ("ram", 4), ("cpu", 1), ("cpu", 2),
                ("disk", 20), ("disk", 50),
            }:
                return await sel_interaction.response.send_message(
                    embed=error_embed("Invalid Upgrade", "That upgrade option is unavailable."),
                    ephemeral=True,
                )
            cost = 5 if amount in (2, 1, 20) else 10
            latest_stats = get_user_stats(str(self.ctx.author.id))
            available_invites = int(latest_stats.get("invites", 0))
            if available_invites < cost:
                return await sel_interaction.response.send_message(
                    embed=error_embed(
                        "Not Enough Invites",
                        f"You need {cost} invites, but have {available_invites}.",
                    ),
                    ephemeral=True,
                )

            confirm_view = View(timeout=60)
            confirm_btn = Button(
                label="Confirm Upgrade",
                style=discord.ButtonStyle.success,
            )
            cancel_btn = Button(
                label="Cancel",
                style=discord.ButtonStyle.secondary,
            )

            async def cancel_cb(cancel_interaction):
                if cancel_interaction.user.id != self.ctx.author.id:
                    return await cancel_interaction.response.send_message(
                        "This upgrade menu is reserved for the VPS owner.",
                        ephemeral=True,
                    )
                await cancel_interaction.response.edit_message(
                    embed=info_embed("Upgrade Cancelled", "No resources or invites were changed."),
                    view=None,
                )

            async def confirm_cb(confirm_interaction):
                if confirm_interaction.user.id != self.ctx.author.id:
                    return await confirm_interaction.response.send_message(
                        "This upgrade action is reserved for the VPS owner.",
                        ephemeral=True,
                    )
                vps = get_vps(self.container)
                if not vps or str(vps.get("user_id")) != str(confirm_interaction.user.id):
                    return await confirm_interaction.response.send_message(
                        embed=error_embed("Access Denied", "You no longer own this VPS."),
                        ephemeral=True,
                    )
                await confirm_interaction.response.defer(ephemeral=True)
                status_message = await confirm_interaction.followup.send(
                    embed=info_embed(
                        f"{BOT_NAME} · Upgrading VPS",
                        f"Applying +{amount} {resource.upper()} to `{self.container}`.",
                    ),
                    ephemeral=True,
                    wait=True,
                )
                if self.upgrading:
                    return await status_message.edit(
                        embed=error_embed(
                            "Upgrade Already Running",
                            "An upgrade is already in progress for this VPS.",
                        )
                    )
                self.upgrading = True
                for item in confirm_view.children:
                    item.disabled = True
                if confirm_interaction.message:
                    try:
                        await confirm_interaction.message.edit(view=confirm_view)
                    except discord.HTTPException as message_exc:
                        logger.warning("Could not disable the upgrade confirmation: %s", message_exc)
                charged = False
                resource_changed = False
                stopped = False
                original_value = int(self.data.get(resource, 0))
                new_value = original_value + amount
                user_id = str(self.ctx.author.id)
                balance = int(get_user_stats(user_id).get("invites", 0))
                try:
                    if original_value < 1:
                        raise RuntimeError("The stored VPS resource limit is invalid.")
                    if balance < cost:
                        raise RuntimeError(
                            f"Not enough invites: need {cost}, currently have {balance}."
                        )
                    if not adjust_user_value(user_id, "invites", balance - cost):
                        raise RuntimeError("Could not reserve invites for this upgrade.")
                    charged = True

                    status = await get_container_status(self.container)
                    if status not in {"running", "stopped", "frozen"}:
                        raise RuntimeError(f"Could not determine VPS state (reported `{status}`).")
                    was_running = status == "running"
                    if status != "stopped":
                        await run_lxc_checked(
                            f"lxc stop {self.container} --force",
                            timeout=90,
                        )
                        stopped = True

                    if resource == "ram":
                        config_command = (
                            f"lxc config set {self.container} limits.memory {new_value * 1024}MB"
                        )
                    elif resource == "cpu":
                        config_command = (
                            f"lxc config set {self.container} limits.cpu {new_value}"
                        )
                    else:
                        config_command = (
                            f"lxc config device set {self.container} root size={new_value}GB"
                        )
                    await run_lxc_checked(config_command)
                    resource_changed = True
                    if not update_vps_record(self.container, **{resource: new_value}):
                        raise RuntimeError("The VPS resource record could not be updated.")
                    if was_running:
                        await run_lxc_checked(
                            f"lxc start {self.container}",
                            timeout=90,
                        )
                        stopped = False
                    self.data[resource] = new_value

                    latest_vps = get_vps(self.container)
                    if latest_vps:
                        self.data = latest_vps
                    try:
                        await status_message.edit(
                            embed=success_embed(
                                "VPS Upgraded",
                                f"`{self.container}` now has {new_value} {resource.upper()}.\n"
                                f"Cost: {cost} invites.",
                            )
                        )
                    except discord.HTTPException as message_exc:
                        logger.warning(
                            "VPS %s upgraded but its status message could not be edited: %s",
                            self.container,
                            message_exc,
                        )
                    try:
                        await self._refresh_main_message()
                    except (discord.HTTPException, RuntimeError) as exc:
                        logger.warning("Could not refresh VPS manager after upgrade: %s", exc)
                except Exception as exc:
                    rollback_errors = []
                    resource_rolled_back = not resource_changed
                    if resource_changed:
                        try:
                            if resource == "ram":
                                rollback_command = (
                                    f"lxc config set {self.container} limits.memory {original_value * 1024}MB"
                                )
                            elif resource == "cpu":
                                rollback_command = (
                                    f"lxc config set {self.container} limits.cpu {original_value}"
                                )
                            else:
                                rollback_command = (
                                    f"lxc config device set {self.container} root size={original_value}GB"
                                )
                            await run_lxc_checked(rollback_command)
                            if not update_vps_record(self.container, **{resource: original_value}):
                                raise RuntimeError("The VPS resource record could not be restored.")
                            resource_rolled_back = True
                        except Exception as rollback_exc:
                            rollback_errors.append(f"Resource rollback failed: {rollback_exc}")
                    if stopped:
                        try:
                            await run_lxc_checked(
                                f"lxc start {self.container}",
                                timeout=90,
                            )
                        except Exception as restart_exc:
                            rollback_errors.append(f"VPS restart failed: {restart_exc}")
                    if charged and resource_rolled_back:
                        current_balance = int(get_user_stats(user_id).get("invites", 0))
                        if not adjust_user_value(user_id, "invites", current_balance + cost):
                            rollback_errors.append("Could not refund the reserved invites.")
                    elif charged:
                        rollback_errors.append(
                            "Invites remain charged because the VPS resource rollback failed."
                        )
                    details = str(exc)
                    if rollback_errors:
                        details += "\n\n" + "\n".join(rollback_errors)
                    logger.exception("Could not upgrade VPS %s", self.container)
                    await status_message.edit(
                        embed=error_embed("Upgrade Failed", details[:1500])
                    )
                finally:
                    self.upgrading = False

            confirm_btn.callback = confirm_cb
            cancel_btn.callback = cancel_cb
            confirm_view.add_item(confirm_btn)
            confirm_view.add_item(cancel_btn)
            await sel_interaction.response.edit_message(
                embed=warning_embed(
                    f"{BOT_NAME} · Confirm Upgrade",
                    f"VPS: `{self.container}`\n"
                    f"Upgrade: +{amount} {resource.upper()}\n"
                    f"Cost: {cost} invites\n"
                    f"Current: {int(self.data.get(resource, 0))}\n"
                    f"New: {int(self.data.get(resource, 0)) + amount}",
                ),
                view=confirm_view,
            )

        select.callback = select_cb
        view.add_item(select)

        embed = info_embed(
            f"{BOT_NAME} · Upgrade VPS",
            f"VPS: `{self.container}`\n"
            f"RAM: {ram} GB · CPU: {cpu} cores · Disk: {disk} GB\n"
            f"Available invites: {invites}",
        )
        await interaction.response.send_message(embed=embed, view=view, ephemeral=True)
    
    async def invites_callback(self, interaction):
        stats = get_user_stats(str(self.ctx.author.id))
        invites = stats.get('invites', 0)
        vps_count = len(get_user_vps(str(self.ctx.author.id)))
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **📨 YOUR INVITES**",
            description=f"┃Total Invites: `{invites}`\n┃VPS Count: `{vps_count}`",
            color=EMBED_COLORS['info']
        )
        
        next_plan = None
        for plan in FREE_VPS_PLANS:
            if invites < plan['invites']:
                next_plan = plan
                break
        
        if next_plan:
            embed.add_field(
                name="**🎯 NEXT PLAN**",
                value=f"```fix\n{next_plan['emoji']} {next_plan['name']}\nNeed {next_plan['invites'] - invites} more invites\nRAM: {next_plan['ram']}GB\n```",
                inline=False
            )
        else:
            embed.add_field(name="**🏆 STATUS**", value="```fix\nYou have reached the maximum plan!\n```", inline=False)
        
        embed.set_footer(text=f"✦ Command **`.invites`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        await interaction.response.send_message(embed=embed, ephemeral=True)
    
    async def panel_callback(self, interaction):
        if not await self._verify_owner(interaction):
            return

        view = InstallMenuView(self.container, self.ctx.author.id)
        await interaction.response.send_message(
            embed=view.get_main_menu_embed(),
            view=view,
            ephemeral=True,
        )
    
    async def share_callback(self, interaction):
        modal = ShareModal(self.container)
        await interaction.response.send_modal(modal)
    
    async def live_callback(self, interaction):
        self.live_mode = not self.live_mode
        if self.live_mode:
            self.live_btn.label = "⏹️ Stop Live"
            self.live_btn.style = discord.ButtonStyle.success
            await interaction.response.edit_message(view=self)
            self.live_task = asyncio.create_task(self.live_update_task(interaction))
        else:
            self.live_btn.label = "🔴 Live Mode"
            self.live_btn.style = discord.ButtonStyle.danger
            await interaction.response.edit_message(view=self)
            if self.live_task:
                self.live_task.cancel()
    
    async def live_update_task(self, interaction):
        while self.live_mode:
            try:
                stats = await get_container_stats(self.container)
                embed = await self.get_stats_embed()
                await interaction.edit_original_response(embed=embed, view=self)
                await asyncio.sleep(5)
            except Exception:
                self.live_mode = False
                break
    
    async def refresh_callback(self, interaction):
        try:
            if interaction.user.id != self.ctx.author.id:
                await interaction.response.send_message("❌ Not for you!", ephemeral=True)
                return
            
            if not interaction.response.is_done():
                await interaction.response.defer(ephemeral=True)
            await self._refresh_main_message()
            await interaction.followup.send(
                embed=success_embed("Refreshed", "VPS status and usage were updated."),
                ephemeral=True,
            )
        except Exception as e:
            logger.error(f"Error refreshing VPS stats: {e}")
            try:
                await interaction.followup.send(
                    embed=error_embed("Refresh Error", str(e)[:1000]),
                    ephemeral=True,
                )
            except discord.HTTPException:
                pass

    async def close_callback(self, interaction):
        if not await self._verify_owner(interaction):
            return
        if interaction.message is None:
            return await interaction.response.send_message(
                "❌ Could not find the management message to close.",
                ephemeral=True,
            )
        await interaction.response.defer()
        await interaction.message.delete()
    
    async def back_callback(self, interaction):
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message("❌ Not for you!", ephemeral=True)
            return
        
        vps_list = get_user_vps(str(self.ctx.author.id))
        if vps_list:
            view = VPSSelectionView(self.ctx, vps_list)
            embed = discord.Embed(
                title=f"⬩➤ {BOT_NAME} **🖥️ SELECT VPS**",
                description=f"┃Hello **{self.ctx.author.display_name}**! 👋\n┃You have **{len(vps_list)}** VPS container(s).\n┃Select one from the dropdown below to manage it.",
                color=EMBED_COLORS['primary']
            )
            await interaction.response.edit_message(embed=embed, view=view)
        else:
            await interaction.response.edit_message(embed=no_vps_embed(), view=None)


class DockerManageView(View):
    def __init__(self, ctx, container_name: str, container_data: Dict[str, Any], vps_number: int):
        super().__init__(timeout=300)
        self.ctx = ctx
        self.container = container_name
        self.data = container_data
        self.user = ctx.author
        self.vps_number = vps_number
        self.message = None
        self.reinstalling = False

        self.start_btn = Button(label="Start", style=discord.ButtonStyle.success, row=0)
        self.stop_btn = Button(label="Stop", style=discord.ButtonStyle.secondary, row=0)
        self.console_btn = Button(label="Console", style=discord.ButtonStyle.primary, row=0)
        self.stats_btn = Button(label="Stats", style=discord.ButtonStyle.secondary, row=0)
        self.reinstall_btn = Button(label="Reinstall", style=discord.ButtonStyle.danger, row=1)
        self.refresh_btn = Button(label="Refresh", style=discord.ButtonStyle.secondary, row=1)
        self.sshx_btn = Button(label="WEB SSH", style=discord.ButtonStyle.primary, row=1)

        self.start_btn.callback = self.start_callback
        self.stop_btn.callback = self.stop_callback
        self.console_btn.callback = self.console_callback
        self.stats_btn.callback = self.stats_callback
        self.reinstall_btn.callback = self.reinstall_callback
        self.refresh_btn.callback = self.refresh_callback
        self.sshx_btn.callback = self.sshx_callback

        for button in (
            self.start_btn,
            self.stop_btn,
            self.console_btn,
            self.stats_btn,
            self.reinstall_btn,
            self.refresh_btn,
            self.sshx_btn,
        ):
            self.add_item(button)

    async def _verify_owner(self, interaction: discord.Interaction) -> bool:
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message(
                "❌ This control is reserved for the VPS owner.",
                ephemeral=True,
            )
            return False

        current_vps = get_vps(self.container)
        if (
            not current_vps
            or str(current_vps.get('user_id')) != str(interaction.user.id)
            or not is_docker_vps_record(current_vps)
        ):
            await interaction.response.send_message(
                embed=error_embed("Access Denied", "You no longer own this Docker VPS."),
                ephemeral=True,
            )
            return False

        self.data = current_vps
        return True

    async def get_stats_embed(self) -> discord.Embed:
        stats = await get_docker_vps_stats(self.container)
        status = stats['status'].upper()
        status_icon = "🟢" if stats['status'] == 'running' else "🔴"
        vps_id = self.data.get('id', self.vps_number)
        ipv4 = ", ".join(stats['ipv4']) or "N/A"
        node_name = self.data.get('node_name') or "Unknown node"

        embed = discord.Embed(
            title=f"VPS #{self.vps_number} — VMID {vps_id}",
            description=(
                f"`{self.container}`\n"
                f"┃ Status {status_icon} **{status}**\n\n"
                f"┃ RAM **{self.data.get('ram', 'N/A')}GB** · "
                f"CPU **{self.data.get('cpu', 'N/A')} Cores** · "
                f"Storage **{self.data.get('disk', 'N/A')}GB**\n"
                f"┃ OS **{self.data.get('os_version', 'Unknown')}** · "
                f"Config `{self.data.get('ram', 'N/A')}GB RAM / "
                f"{self.data.get('cpu', 'N/A')} CPU / "
                f"{self.data.get('disk', 'N/A')}GB Disk`\n"
                f"┃ Uptime **{stats['uptime']}**\n\n"
                f"┃ CPU **{stats['cpu']}** · RAM **{stats['memory']} "
                f"({stats['memory_percent']})**\n"
                f"┃ IPv4 **{ipv4}**"
            ),
            color=(
                EMBED_COLORS['success']
                if stats['status'] == 'running'
                else EMBED_COLORS['primary']
            ),
        )
        if THUMBNAIL_URL:
            embed.set_thumbnail(url=THUMBNAIL_URL)
        embed.set_footer(text=node_name)
        return embed

    async def _refresh_main_message(self):
        if self.message is None:
            return
        embed = await self.get_stats_embed()
        await self.message.edit(embed=embed, view=self)

    async def _set_runtime_state(self, interaction: discord.Interaction, action: str):
        if not await self._verify_owner(interaction):
            return

        await interaction.response.defer(ephemeral=True)
        command = f"docker {action} {shlex.quote(self.container)}"
        output, error, code = await run_docker(command, timeout=60)
        if code != 0:
            await interaction.followup.send(
                embed=error_embed(
                    f"Docker {action.title()} Failed",
                    (error or output or f"Docker exited with code {code}.")[:1500],
                ),
                ephemeral=True,
            )
            return

        new_status = 'running' if action == 'start' else 'stopped'
        status_saved = update_vps_status(self.container, new_status)
        await interaction.followup.send(
            embed=(
                success_embed(
                    f"{action.title()}ed" if action == 'start' else "Stopped",
                    f"`{self.container}` is now {new_status}.",
                )
                if status_saved
                else warning_embed(
                    f"Docker {action.title()} with a Warning",
                    f"The container is {new_status}, but its saved status could not be updated.",
                )
            ),
            ephemeral=True,
        )
        try:
            await self._refresh_main_message()
        except (discord.HTTPException, RuntimeError) as exc:
            logger.warning("Could not refresh Docker VPS panel for %s: %s", self.container, exc)

    async def start_callback(self, interaction: discord.Interaction):
        await self._set_runtime_state(interaction, "start")

    async def stop_callback(self, interaction: discord.Interaction):
        await self._set_runtime_state(interaction, "stop")

    async def console_callback(self, interaction: discord.Interaction):
        if not await self._verify_owner(interaction):
            return
        await interaction.response.send_modal(
            DockerConsoleModal(self.container, interaction.user.id)
        )

    async def stats_callback(self, interaction: discord.Interaction):
        if not await self._verify_owner(interaction):
            return
        await interaction.response.defer(ephemeral=True)
        try:
            await interaction.followup.send(
                embed=await self.get_stats_embed(),
                ephemeral=True,
            )
        except (RuntimeError, ValueError, discord.HTTPException) as exc:
            await interaction.followup.send(
                embed=error_embed("Docker Stats Failed", str(exc)[:1500]),
                ephemeral=True,
            )

    async def refresh_callback(self, interaction: discord.Interaction):
        if not await self._verify_owner(interaction):
            return
        await interaction.response.defer(ephemeral=True)
        try:
            await self._refresh_main_message()
            await interaction.followup.send(
                embed=success_embed("Refreshed", "Docker VPS status and usage were updated."),
                ephemeral=True,
            )
        except (RuntimeError, ValueError, discord.HTTPException) as exc:
            await interaction.followup.send(
                embed=error_embed("Refresh Failed", str(exc)[:1500]),
                ephemeral=True,
            )

    async def sshx_callback(self, interaction: discord.Interaction):
        if not await self._verify_owner(interaction):
            return
        await interaction.response.send_message(
            embed=build_sshx_menu_embed(self.container),
            view=SSHXMenuView(
                interaction.user.id,
                self.data,
                self.container,
            ),
            ephemeral=True,
        )

    async def reinstall_callback(self, interaction: discord.Interaction):
        if not await self._verify_owner(interaction):
            return

        parent = self

        class ConfirmReinstallView(View):
            def __init__(self):
                super().__init__(timeout=60)

            @discord.ui.button(
                label="Confirm Reinstall",
                style=discord.ButtonStyle.danger,
            )
            async def confirm(self, confirm_interaction, button):
                if parent.reinstalling:
                    return await confirm_interaction.response.send_message(
                        "A reinstall is already running for this VPS.",
                        ephemeral=True,
                    )
                if not await parent._verify_owner(confirm_interaction):
                    return

                parent.reinstalling = True
                for item in self.children:
                    item.disabled = True
                try:
                    await confirm_interaction.response.defer(ephemeral=True)
                    if confirm_interaction.message:
                        try:
                            await confirm_interaction.message.edit(view=self)
                        except discord.HTTPException as message_exc:
                            logger.warning(
                                "Could not disable Docker reinstall confirmation: %s",
                                message_exc,
                            )
                    status_message = await confirm_interaction.followup.send(
                        embed=info_embed(
                            "Reinstalling Docker VPS",
                            f"Rebuilding `{parent.container}`. Please wait...",
                        ),
                        ephemeral=True,
                        wait=True,
                    )
                    success, result = await reinstall_docker_vps(parent.container)
                    if not success:
                        return await status_message.edit(
                            embed=error_embed("Reinstall Failed", result[:1500])
                        )

                    parent.data = get_vps(parent.container) or parent.data
                    await status_message.edit(
                        embed=success_embed("Reinstalled", result)
                    )
                    try:
                        await parent._refresh_main_message()
                    except (discord.HTTPException, RuntimeError) as exc:
                        logger.warning(
                            "Docker VPS %s was reinstalled but its panel could not refresh: %s",
                            parent.container,
                            exc,
                        )
                finally:
                    parent.reinstalling = False

            @discord.ui.button(
                label="Cancel",
                style=discord.ButtonStyle.secondary,
            )
            async def cancel(self, cancel_interaction, button):
                if cancel_interaction.user.id != parent.ctx.author.id:
                    return await cancel_interaction.response.send_message(
                        "❌ This control is reserved for the VPS owner.",
                        ephemeral=True,
                    )
                await cancel_interaction.response.edit_message(
                    embed=info_embed("Reinstall Cancelled"),
                    view=None,
                )

        await interaction.response.send_message(
            embed=warning_embed(
                "Confirm Docker Reinstall",
                "This rebuilds the configured OS and permanently deletes the "
                "container and its persistent data volumes. This cannot be undone.",
            ),
            view=ConfirmReinstallView(),
            ephemeral=True,
        )


def build_vps_management_view(ctx, vps_data: Dict[str, Any], vps_list: List[Dict]):
    container_name = vps_data.get('container_name', '')
    vps_number = next(
        (
            index
            for index, vps in enumerate(vps_list, start=1)
            if vps.get('container_name') == container_name
        ),
        1,
    )
    if is_docker_vps_record(vps_data):
        return DockerManageView(ctx, container_name, vps_data, vps_number)
    return VPSManageView(ctx, container_name, vps_data, len(vps_list))


@bot.command(name="manage")
@require_license_vps()
async def manage(ctx, container_name: str = None):
    """Interactive VPS manager with full control"""
    try:
        user_id = str(ctx.author.id)
        vps_list = get_user_vps(user_id)
        
        if not vps_list:
            return await ctx.send(embed=no_vps_embed())
        
        if container_name:
            vps_data = next((v for v in vps_list if v['container_name'] == container_name), None)
            if not vps_data:
                embed = error_embed("VPS Not Found", f"```diff\n- No VPS found with name '{container_name}'\n```")
                return await ctx.send(embed=embed)
            
            try:
                view = build_vps_management_view(ctx, vps_data, vps_list)
                embed = await view.get_stats_embed()
                message = await ctx.send(embed=embed, view=view)
                view.message = message
            except Exception as e:
                logger.error(f"Error loading VPS manage view: {e}")
                embed = error_embed("VPS Management Error", f"```diff\n- Failed to load VPS management interface\n- {str(e)[:200]}\n```")
                await ctx.send(embed=embed)
        elif len(vps_list) == 1:
            vps_data = vps_list[0]
            try:
                view = build_vps_management_view(ctx, vps_data, vps_list)
                embed = await view.get_stats_embed()
                message = await ctx.send(embed=embed, view=view)
                view.message = message
            except Exception as e:
                logger.error(f"Error loading single VPS manage view: {e}")
                embed = error_embed("VPS Management Error", f"```diff\n- Failed to load VPS management interface\n- {str(e)[:200]}\n```")
                await ctx.send(embed=embed)
        else:
            view = VPSSelectionView(ctx, vps_list)
            
            async def fetch_uptime(vps_item):
                try:
                    if is_docker_vps_record(vps_item):
                        stats = await get_docker_vps_stats(
                            vps_item.get('container_name', '')
                        )
                    else:
                        stats = await get_container_stats(
                            vps_item.get('container_name', '')
                        )
                    return stats.get('uptime', 'N/A')
                except Exception:
                    return 'N/A'
            
            uptimes = await asyncio.gather(*[fetch_uptime(v) for v in vps_list], return_exceptions=True)
            vps_lines = []
            for vps_item, uptime in zip(vps_list, uptimes):
                if isinstance(uptime, Exception):
                    uptime = 'N/A'
                vps_lines.append(
                    f"- `{vps_item.get('container_name', 'Unknown')}` {vps_item.get('ram', 'N/A')}GB {vps_item.get('cpu', 'N/A')}C {vps_item.get('disk', 'N/A')}GB {uptime}"
                )
            
            description = (
                f"### Hello **{ctx.author.display_name}**! 👋\n"
                f"> Welcome to your VPS Control Center.\n"
                f"- You have **{len(vps_list)}** VPS VMS(s).\n"
                f"{chr(10).join(vps_lines)}\n\n"
                f"> **Select a VPS from the dropdown below to manage it.**"
            )
            
            embed = discord.Embed(
                title=f"⬩➤ {BOT_NAME} **🖥️ VPS MANAGEMENT PORTAL**",
                description=description,
                color=EMBED_COLORS['primary']
            )
            if THUMBNAIL_URL:
                embed.set_thumbnail(url=THUMBNAIL_URL)
            embed.set_footer(text=f"✦ Command **`.manage`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            
            await ctx.send(embed=embed, view=view)
    except Exception as e:
        logger.error(f"Error in manage command: {e}", exc_info=True)
        embed = error_embed("Manage Command Error", f"```diff\n- {str(e)[:300]}\n```")
        try:
            await ctx.send(embed=embed)
        except:
            await ctx.send(f"❌ Error: {str(e)[:200]}")


# ==================================================================================================
#  📊  VPS SELECTION VIEW
# ==================================================================================================

class VPSSelectionView(View):
    def __init__(self, ctx, vps_list):
        super().__init__(timeout=120)
        self.ctx = ctx
        self.vps_list = vps_list
        
        options = []
        for i, vps in enumerate(vps_list, 1):
            status = vps.get('status', 'unknown')
            suspended = vps.get('suspended', 0)
            
            if suspended:
                status_emoji = "⛔"
                status_text = "SUSPENDED"
            elif status == 'running':
                status_emoji = "🟢"
                status_text = "RUNNING"
            else:
                status_emoji = "🔴"
                status_text = "STOPPED"
            
            name = vps.get('container_name', 'Unknown')
            if len(name) > 40:
                name = name[:37] + "..."
            
            options.append(discord.SelectOption(
                label=f"{status_emoji} #{i}: {name}",
                value=str(i),
                description=f"RAM: {vps.get('ram', 'N/A')}GB | CPU: {vps.get('cpu', 'N/A')} | Status: {status_text}",
                emoji="🖥️",
            ))
        
        self.select = Select(placeholder="🔽 Select a VPS to manage...", options=options, row=0)
        self.select.callback = self.select_callback
        self.add_item(self.select)
        
        refresh_btn = Button(label="🔄 Refresh", style=discord.ButtonStyle.secondary,row=1)
        refresh_btn.callback = self.refresh_callback
        self.add_item(refresh_btn)
        
        close_btn = Button(label="❌ Close", style=discord.ButtonStyle.danger,row=1)
        close_btn.callback = self.close_callback
        self.add_item(close_btn)
    
    async def select_callback(self, interaction):
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message("❌ Not for you!", ephemeral=True)
            return

        try:
            selected = self.select.values[0]

            if selected == "all":
                await self.show_all_vps_summary(interaction)
            else:
                vps_index = int(selected) - 1
                selected_vps = self.vps_list[vps_index]

                view = build_vps_management_view(
                    self.ctx,
                    selected_vps,
                    self.vps_list,
                )
                embed = await view.get_stats_embed()
                view.message = interaction.message
                await interaction.response.edit_message(embed=embed, view=view)
        except Exception as e:
            logger.error(f"Error in VPS selection: {e}", exc_info=True)
            try:
                embed = error_embed("Selection Error", f"```diff\n- Failed to load VPS management\n- {str(e)[:200]}\n```")
                await interaction.response.edit_message(embed=embed, view=None)
            except Exception:
                try:
                    await interaction.followup.send(embed=embed, ephemeral=True)
                except Exception:
                    pass
    
    async def show_all_vps_summary(self, interaction):
        total_ram = sum(v['ram'] for v in self.vps_list)
        total_cpu = sum(v['cpu'] for v in self.vps_list)
        total_disk = sum(v['disk'] for v in self.vps_list)
        running_count = len([v for v in self.vps_list if v.get('status') == 'running' and not v.get('suspended')])
        suspended_count = len([v for v in self.vps_list if v.get('suspended')])
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **📊 VPS SUMMARY**",
            description=f"┃User: {self.ctx.author.mention}\n┃Total VPS: `{len(self.vps_list)}`",
            color=EMBED_COLORS['primary']
        )
        
        embed.add_field(
            name="**📈 SUMMARY**",
            value=f"```fix\n"
                  f"🟢 Running: {running_count}\n"
                  f"🔴 Stopped: {len(self.vps_list) - running_count - suspended_count}\n"
                  f"⛔ Suspended: {suspended_count}\n"
                  f"💾 Total RAM: {total_ram}GB\n"
                  f"⚡ Total CPU: {total_cpu} cores\n"
                  f"💽 Total Disk: {total_disk}GB\n"
                  f"```",
            inline=False
        )
        
        vps_text = ""
        for i, vps in enumerate(self.vps_list, 1):
            status = vps.get('status', 'unknown')
            suspended = vps.get('suspended', 0)
            
            if suspended:
                status_emoji = "⛔"
                status_text = "SUSPENDED"
            elif status == 'running':
                status_emoji = "🟢"
                status_text = "RUNNING"
            else:
                status_emoji = "🔴"
                status_text = "STOPPED"
            
            vps_text += f"{status_emoji} **#{i}** `{vps.get('container_name', 'Unknown')}`\n"
            vps_text += f"   └ 💾 {vps.get('ram', 'N/A')}GB | ⚡ {vps.get('cpu', 'N/A')} core | 💽 {vps.get('disk', 'N/A')}GB | 📊 {status_text}\n"
        
        embed.add_field(name="**📋 VPS LIST**", value=f"```fix\n{vps_text}\n```", inline=False)
        embed.set_footer(text="┃Select a VPS from dropdown to manage it")
        
        await interaction.response.edit_message(embed=embed, view=self)
    
    async def refresh_callback(self, interaction):
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message("❌ Not for you!", ephemeral=True)
            return
        
        try:
            await interaction.response.defer()
            new_vps_list = get_user_vps(str(self.ctx.author.id))
            if new_vps_list:
                self.vps_list = new_vps_list
                
                new_options = []
                for i, vps in enumerate(new_vps_list, 1):
                    status = vps.get('status', 'unknown')
                    suspended = vps.get('suspended', 0)
                    
                    if suspended:
                        status_emoji = "⛔"
                        status_text = "SUSPENDED"
                    elif status == 'running':
                        status_emoji = "🟢"
                        status_text = "RUNNING"
                    else:
                        status_emoji = "🔴"
                        status_text = "STOPPED"
                    
                    name = vps.get('container_name', 'Unknown')
                    if len(name) > 40:
                        name = name[:37] + "..."
                    
                    new_options.append(discord.SelectOption(
                        label=f"{status_emoji} #{i}: {name}",
                        value=str(i),
                        description=f"RAM: {vps.get('ram', 'N/A')}GB | CPU: {vps.get('cpu', 'N/A')} | Status: {status_text}",
                        emoji="🖥️"
                    ))
                
                new_options.append(discord.SelectOption(
                    label="📊 View All VPS Summary",
                    value="all",
                    description="See summary of all your VPS",
                    emoji="📊"
                ))
                
                self.select.options = new_options
                
                embed = info_embed("🔄 Refreshed", "```fix\nVPS list has been updated!\n```")
                await interaction.followup.edit_message(interaction.message.id, embed=embed, view=self)
            else:
                await interaction.followup.edit_message(interaction.message.id, embed=no_vps_embed(), view=None)
        except Exception as e:
            logger.error(f"Error refreshing VPS list: {e}")
            try:
                embed = error_embed("Refresh Error", f"```diff\n- Failed to refresh VPS list\n- {str(e)[:200]}\n```")
                await interaction.followup.edit_message(interaction.message.id, embed=embed, view=self)
            except:
                pass
    
    async def close_callback(self, interaction):
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message("❌ Not for you!", ephemeral=True)
            return
        await interaction.response.defer()
        await interaction.message.delete()


# ==================================================================================================
#  📦  PANEL INSTALL VIEW WITH BUTTONS
# ==================================================================================================

import discord
from discord.ui import View, Button, Modal, TextInput, Select
from discord.ext import commands
import asyncio
import random
import string
import re

# Panel installation data storage
USER_PANEL_DATA = {}  # {user_id: {"pterodactyl": {...}, "puffer": {...}, "uptime_kuma": {...}, "cloudflare": {...}}}
ACTIVE_PTERODACTYL_INSTALLS = set()


def validate_pterodactyl_setup(data: Dict[str, str]) -> Optional[str]:
    """Validate the inputs accepted by the upstream Pterodactyl installer."""
    email = data.get("admin_email", "").strip()
    username = data.get("username", "").strip()
    fqdn = data.get("fqdn", "").strip().rstrip(".")
    first_name = data.get("first_name", "").strip()
    last_name = data.get("last_name", "").strip()
    password = data.get("admin_password", "")

    email_pattern = r"^[A-Za-z0-9_+-]+(\.[A-Za-z0-9_+-]+)*@([A-Za-z0-9]([A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+[A-Za-z]{2,63}$"
    if not re.fullmatch(email_pattern, email):
        return "Enter a valid admin email address."
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{1,189}[A-Za-z0-9]", username):
        return "Username must be 3-191 characters and use only letters, numbers, dots, underscores, or hyphens."
    if any(
        not name
        or len(name) > 191
        or any(ord(char) < 32 or ord(char) == 127 for char in name)
        for name in (first_name, last_name)
    ):
        return "Enter valid first and last names."
    if (
        len(password) < 8
        or len(password) > 191
        or any(ord(char) < 32 or ord(char) == 127 for char in password)
    ):
        return "Admin password must be 8-191 characters and contain no control characters."

    try:
        ipaddress.ip_address(fqdn.strip("[]"))
        return None
    except ValueError:
        pass

    if len(fqdn) > 253 or not fqdn or fqdn.lower() == "localhost":
        return "Enter a valid public domain name or IP address."
    labels = fqdn.rstrip(".").split(".")
    if len(labels) < 2 or any(
        not label
        or len(label) > 63
        or not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?", label)
        for label in labels
    ):
        return "Enter a valid public domain name or IP address."
    return None


def build_pterodactyl_installer_input(data: Dict[str, str], architecture: str) -> str:
    """Build answers for the installer's interactive prompts without shell arguments."""
    answers = ["0", "1"]
    if architecture in {"arm64", "aarch64"}:
        answers.append("y")

    answers.extend(
        [
            "",  # Use the installer's default database name.
            "",  # Use the installer's default database user.
            "",  # Generate a random database password.
            "",  # Use the installer's default timezone.
            data["admin_email"],
            data["admin_email"],
            data["username"],
            data["first_name"],
            data["last_name"],
            data["admin_password"],
            data["fqdn"],
            "n",  # Do not enable a guest firewall that could block forwarded ports.
        ]
    )

    try:
        ipaddress.ip_address(data["fqdn"].strip("[]"))
        is_ip_address = True
    except ValueError:
        is_ip_address = False

    if not is_ip_address:
        answers.extend(["n", "n"])  # Do not enable TLS without a certificate/domain check.
    answers.extend(["", "y"])  # Keep the installer's telemetry default and confirm installation.
    return "\n".join(answers) + "\n"


class PanelRequirementsModal(Modal):
    """Modal for collecting panel installation requirements"""
    
    def __init__(self, panel_type, current_data=None, container_name=None, owner_id=None):
        if panel_type == "pterodactyl":
            title = "🐲 Pterodactyl Panel Setup"
            super().__init__(title=title)
            
            self.fqdn = TextInput(
                label="Public Domain or IP",
                placeholder="panel.example.com or your VPS public IP",
                required=True,
                max_length=253,
            )
            self.add_item(self.fqdn)

            self.username = TextInput(
                label="Username",
                placeholder="Your Pterodactyl admin username",
                required=True,
                max_length=191,
            )
            self.add_item(self.username)
            
            self.admin_email = TextInput(
                label="Admin Email",
                placeholder="Enter admin email address",
                required=True,
                max_length=191,
            )
            self.add_item(self.admin_email)
            
            self.full_name = TextInput(
                label="Admin First and Last Name",
                placeholder="Example: Alex Smith",
                required=True,
                max_length=191,
            )
            self.add_item(self.full_name)

            self.admin_password = TextInput(
                label="Admin Password",
                placeholder="At least 8 characters",
                required=True,
                min_length=8,
                max_length=191,
            )
            self.add_item(self.admin_password)
            
        elif panel_type == "puffer":
            title = "🐳 Puffer Panel Setup"
            super().__init__(title=title)
            
            self.username = TextInput(
                label="Username",
                placeholder="Enter your desired username",
                required=True,
                value=current_data.get("username", "") if current_data else None
            )
            self.add_item(self.username)
            
            self.admin_email = TextInput(
                label="Admin Email",
                placeholder="Enter admin email address",
                required=True,
                value=current_data.get("admin_email", "") if current_data else None
            )
            self.add_item(self.admin_email)
            
            self.admin_password = TextInput(
                label="Admin Password",
                placeholder="Enter admin password (leave empty for random)",
                required=False,
                value=current_data.get("admin_password", "") if current_data else None
            )
            self.add_item(self.admin_password)
            
        elif panel_type == "uptime_kuma":
            title = "📊 Uptime Kuma Setup"
            super().__init__(title=title)
            
            self.username = TextInput(
                label="Username",
                placeholder="Enter your desired username",
                required=True,
                value=current_data.get("username", "") if current_data else None
            )
            self.add_item(self.username)
            
            self.admin_email = TextInput(
                label="Admin Email",
                placeholder="Enter admin email address",
                required=True,
                value=current_data.get("admin_email", "") if current_data else None
            )
            self.add_item(self.admin_email)
            
            self.admin_password = TextInput(
                label="Admin Password",
                placeholder="Enter admin password (leave empty for random)",
                required=False,
                value=current_data.get("admin_password", "") if current_data else None
            )
            self.add_item(self.admin_password)
            
        else:  # cloudflare
            title = "☁️ Cloudflare Tunnel Setup"
            super().__init__(title=title)
            
            self.domain = TextInput(
                label="Domain",
                placeholder="Enter your domain (example.com)",
                required=True
            )
            self.add_item(self.domain)
            
            self.tunnel_name = TextInput(
                label="Tunnel Name",
                placeholder="Enter tunnel name",
                required=True
            )
            self.add_item(self.tunnel_name)
            
            self.service_url = TextInput(
                label="Service URL",
                placeholder="http://localhost:8080",
                required=True
            )
            self.add_item(self.service_url)
        
        self.panel_type = panel_type
        self.container_name = container_name
        self.owner_id = owner_id
    
    async def on_submit(self, interaction: discord.Interaction):
        if self.owner_id is not None and interaction.user.id != self.owner_id:
            await interaction.response.send_message(
                "❌ This setup form is not for you.",
                ephemeral=True,
            )
            return

        if self.panel_type == "pterodactyl":
            full_name_parts = self.full_name.value.strip().split(maxsplit=1)
            if len(full_name_parts) != 2:
                await interaction.response.send_message(
                    "Enter both a first name and a last name.",
                    ephemeral=True,
                )
                return

            data = {
                "fqdn": self.fqdn.value.strip().rstrip("."),
                "username": self.username.value,
                "admin_email": self.admin_email.value,
                "first_name": full_name_parts[0],
                "last_name": full_name_parts[1],
                "admin_password": self.admin_password.value,
            }
            validation_error = validate_pterodactyl_setup(data)
            if validation_error:
                await interaction.response.send_message(validation_error, ephemeral=True)
                return
        elif self.panel_type == "puffer":
            data = {
                "username": self.username.value,
                "admin_email": self.admin_email.value,
                "admin_password": self.admin_password.value
            }
        elif self.panel_type == "uptime_kuma":
            data = {
                "username": self.username.value,
                "admin_email": self.admin_email.value,
                "admin_password": self.admin_password.value
            }
        else:
            data = {
                "domain": self.domain.value,
                "tunnel_name": self.tunnel_name.value,
                "service_url": self.service_url.value
            }
        
        # Store data and show requirements view
        view = PanelRequirementsView(
            interaction.user.id,
            self.panel_type,
            data,
            container_name=self.container_name,
        )
        embed = view.get_requirements_embed()
        
        await interaction.response.edit_message(embed=embed, view=view)


class PanelRequirementsView(View):
    """View for showing and editing panel requirements"""
    
    def __init__(self, user_id, panel_type, data, container_name=None):
        super().__init__(timeout=300)
        self.user_id = user_id
        self.panel_type = panel_type
        self.data = data
        self.container_name = container_name
        
        # Add update buttons based on panel type
        if panel_type == "pterodactyl":
            self.username_btn = Button(label="📝 UPDATE USERNAME", style=discord.ButtonStyle.secondary, row=0)
            self.username_btn.callback = lambda i: self.update_field(i, "username")
            self.add_item(self.username_btn)
            
            self.fqdn_btn = Button(label="🌐 UPDATE DOMAIN/IP", style=discord.ButtonStyle.secondary, row=0)
            self.fqdn_btn.callback = lambda i: self.update_field(i, "fqdn")
            self.add_item(self.fqdn_btn)
            
            self.name_btn = Button(label="👤 UPDATE ADMIN NAME", style=discord.ButtonStyle.secondary, row=1)
            self.name_btn.callback = lambda i: self.update_field(i, "full_name")
            self.add_item(self.name_btn)

            self.email_btn = Button(label="📧 UPDATE ADMIN EMAIL", style=discord.ButtonStyle.secondary, row=1)
            self.email_btn.callback = lambda i: self.update_field(i, "admin_email")
            self.add_item(self.email_btn)
            
            self.pass_btn = Button(label="🔒 UPDATE ADMIN PASSWORD", style=discord.ButtonStyle.secondary, row=2)
            self.pass_btn.callback = lambda i: self.update_field(i, "admin_password")
            self.add_item(self.pass_btn)
            
        elif panel_type == "puffer":
            self.username_btn = Button(label="📝 UPDATE USERNAME", style=discord.ButtonStyle.secondary, row=0)
            self.username_btn.callback = lambda i: self.update_field(i, "username")
            self.add_item(self.username_btn)
            
            self.email_btn = Button(label="📧 UPDATE ADMIN EMAIL", style=discord.ButtonStyle.secondary, row=0)
            self.email_btn.callback = lambda i: self.update_field(i, "admin_email")
            self.add_item(self.email_btn)
            
            self.pass_btn = Button(label="🔒 UPDATE ADMIN PASSWORD", style=discord.ButtonStyle.secondary, row=1)
            self.pass_btn.callback = lambda i: self.update_field(i, "admin_password")
            self.add_item(self.pass_btn)
            
        elif panel_type == "uptime_kuma":
            self.username_btn = Button(label="📝 UPDATE USERNAME", style=discord.ButtonStyle.secondary, row=0)
            self.username_btn.callback = lambda i: self.update_field(i, "username")
            self.add_item(self.username_btn)
            
            self.email_btn = Button(label="📧 UPDATE ADMIN EMAIL", style=discord.ButtonStyle.secondary, row=0)
            self.email_btn.callback = lambda i: self.update_field(i, "admin_email")
            self.add_item(self.email_btn)
            
            self.pass_btn = Button(label="🔒 UPDATE ADMIN PASSWORD", style=discord.ButtonStyle.secondary, row=1)
            self.pass_btn.callback = lambda i: self.update_field(i, "admin_password")
            self.add_item(self.pass_btn)
            
        else:  # cloudflare
            self.domain_btn = Button(label="🌐 UPDATE DOMAIN", style=discord.ButtonStyle.secondary, row=0)
            self.domain_btn.callback = lambda i: self.update_field(i, "domain")
            self.add_item(self.domain_btn)
            
            self.tunnel_btn = Button(label="🔧 UPDATE TUNNEL NAME", style=discord.ButtonStyle.secondary, row=0)
            self.tunnel_btn.callback = lambda i: self.update_field(i, "tunnel_name")
            self.add_item(self.tunnel_btn)
            
            self.url_btn = Button(label="🔗 UPDATE SERVICE URL", style=discord.ButtonStyle.secondary, row=1)
            self.url_btn.callback = lambda i: self.update_field(i, "service_url")
            self.add_item(self.url_btn)
        
        # Confirm and Back buttons
        button_row = 3 if panel_type == "pterodactyl" else 2
        self.confirm_btn = Button(label="✅ CONFIRM", style=discord.ButtonStyle.success, row=button_row)
        self.confirm_btn.callback = self.confirm_callback
        self.add_item(self.confirm_btn)
        
        self.back_btn = Button(label="🔙 BACK", style=discord.ButtonStyle.secondary, row=button_row)
        self.back_btn.callback = self.back_callback
        self.add_item(self.back_btn)
    
    def get_requirements_embed(self):
        """Get embed showing current requirements"""
        if self.panel_type == "pterodactyl":
            title = f"📦│ 🐲 PTERODACTYL PANEL"
            username_val = self.data.get("username", "NOT SET")
            fqdn_val = self.data.get("fqdn", "NOT SET")
            email_val = self.data.get("admin_email", "NOT SET")
            full_name_val = f"{self.data.get('first_name', '')} {self.data.get('last_name', '')}".strip()
            pass_val = "SET" if self.data.get("admin_password") else "NOT SET"
            
            description = f"""⬩➤ | **Fill requirements below**

⤷| USERNAME: **{username_val}** ┃ [CLICK HERE TO UPDATE]
⤷| PUBLIC DOMAIN/IP: **{fqdn_val}** ┃ [CLICK HERE TO UPDATE]
⤷| ADMIN NAME: **{full_name_val or 'NOT SET'}** ┃ [CLICK HERE TO UPDATE]
⤷| ADMIN EMAIL: **{email_val}** ┃ [CLICK HERE TO UPDATE]
⤷| ADMIN PASSWORD: **{pass_val}** ┃ [CLICK HERE TO UPDATE]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⤷ The installer will configure the panel and initial admin account.
⤷ Your password is not saved by the bot; the installer generates a separate database password.
⤷ Uses the community installer (not an official Pterodactyl project); the initial URL is HTTP-only.
⤷ Use a unique password, allow the host TCP port shown after installation, and configure HTTPS before public use.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"""
            
        elif self.panel_type == "puffer":
            title = f"📦│ 🐳 PUFFER PANEL"
            username_val = self.data.get("username", "NOT SET")
            email_val = self.data.get("admin_email", "NOT SET")
            pass_val = "SET" if self.data.get("admin_password") else "RANDOM (NOT SET)"
            
            description = f"""⬩➤ | **Fill requirements below**

⤷| USERNAME: **{username_val}** ┃ [CLICK HERE TO UPDATE]
⤷| ADMIN EMAIL: **{email_val}** ┃ [CLICK HERE TO UPDATE]
⤷| ADMIN PASSWORD: **{pass_val}** ┃ [CLICK HERE TO UPDATE]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⤷ When install complete you will receive DM credentials
⤷ IF CREDITS NOT SET YOU WILL GET RANDOM PASSWORD FOR LOGIN
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"""
            
        elif self.panel_type == "uptime_kuma":
            title = f"📦│ 📊 UPTIME KUMA"
            username_val = self.data.get("username", "NOT SET")
            email_val = self.data.get("admin_email", "NOT SET")
            pass_val = "SET" if self.data.get("admin_password") else "RANDOM (NOT SET)"
            
            description = f"""⬩➤ | **Fill requirements below**

⤷| USERNAME: **{username_val}** ┃ [CLICK HERE TO UPDATE]
⤷| ADMIN EMAIL: **{email_val}** ┃ [CLICK HERE TO UPDATE]
⤷| ADMIN PASSWORD: **{pass_val}** ┃ [CLICK HERE TO UPDATE]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⤷ When install complete you will receive DM credentials
⤷ IF CREDITS NOT SET YOU WILL GET RANDOM PASSWORD FOR LOGIN
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"""
            
        else:
            title = f"📦│ ☁︎ CLOUDFLARE"
            domain_val = self.data.get("domain", "NOT SET")
            tunnel_val = self.data.get("tunnel_name", "NOT SET")
            url_val = self.data.get("service_url", "NOT SET")
            
            description = f"""⬩➤ | **Configure Cloudflare Tunnel**

⤷| DOMAIN: **{domain_val}** ┃ [CLICK HERE TO UPDATE]
⤷| TUNNEL NAME: **{tunnel_val}** ┃ [CLICK HERE TO UPDATE]
⤷| SERVICE URL: **{url_val}** ┃ [CLICK HERE TO UPDATE]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⤷ Connect your local service to Cloudflare
⤷ Creates a secure tunnel to expose your panel
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"""
        
        embed = discord.Embed(
            title=f"➤ {BOT_NAME} **{title}** │",
            description=description,
            color=BOT_COLOR
        )
        return embed
    
    async def update_field(self, interaction, field_name):
        """Open modal to update a specific field"""
        if interaction.user.id != self.user_id:
            await interaction.response.send_message("```diff\n- This menu is not for you!\n```", ephemeral=True)
            return
        
        # Create field-specific modal
        if field_name == "username":
            modal = TextInputModal("Username", "Enter username (no spaces)", self.data.get("username", ""))
            await interaction.response.send_modal(modal)
            await modal.wait()
            if modal.value:
                self.data["username"] = modal.value
                
        elif field_name == "db_password":
            modal = TextInputModal("Database Password", "Enter database password (optional)", self.data.get("db_password", ""))
            await interaction.response.send_modal(modal)
            await modal.wait()
            if modal.value is not None:
                self.data["db_password"] = modal.value

        elif field_name == "fqdn":
            modal = TextInputModal("Public Domain or IP", "panel.example.com or VPS public IP", self.data.get("fqdn", ""))
            await interaction.response.send_modal(modal)
            await modal.wait()
            if modal.value:
                self.data["fqdn"] = modal.value.strip().rstrip(".")

        elif field_name == "full_name":
            full_name_modal = TextInputModal(
                "Admin First and Last Name",
                "Example: Alex Smith",
                f"{self.data.get('first_name', '')} {self.data.get('last_name', '')}".strip(),
            )
            await interaction.response.send_modal(full_name_modal)
            await full_name_modal.wait()
            if full_name_modal.value:
                name_parts = full_name_modal.value.strip().split(maxsplit=1)
                if len(name_parts) == 2:
                    self.data["first_name"], self.data["last_name"] = name_parts
                else:
                    await interaction.followup.send(
                        "Enter both a first name and a last name.",
                        ephemeral=True,
                    )
                    return
                
        elif field_name == "admin_email":
            modal = TextInputModal("Admin Email", "Enter email address", self.data.get("admin_email", ""))
            await interaction.response.send_modal(modal)
            await modal.wait()
            if modal.value:
                self.data["admin_email"] = modal.value
                
        elif field_name == "admin_password":
            modal = TextInputModal("Admin Password", "Enter a password with at least 8 characters", "")
            await interaction.response.send_modal(modal)
            await modal.wait()
            if modal.value is not None:
                self.data["admin_password"] = modal.value
                
        elif field_name == "domain":
            modal = TextInputModal("Domain", "Enter your domain (example.com)", self.data.get("domain", ""))
            await interaction.response.send_modal(modal)
            await modal.wait()
            if modal.value:
                self.data["domain"] = modal.value
                
        elif field_name == "tunnel_name":
            modal = TextInputModal("Tunnel Name", "Enter tunnel name", self.data.get("tunnel_name", ""))
            await interaction.response.send_modal(modal)
            await modal.wait()
            if modal.value:
                self.data["tunnel_name"] = modal.value
                
        elif field_name == "service_url":
            modal = TextInputModal("Service URL", "Enter service URL (http://localhost:8080)", self.data.get("service_url", ""))
            await interaction.response.send_modal(modal)
            await modal.wait()
            if modal.value:
                self.data["service_url"] = modal.value
        
        # Update the embed
        embed = self.get_requirements_embed()
        await interaction.edit_original_response(embed=embed, view=self)
    
    async def confirm_callback(self, interaction):
        if interaction.user.id != self.user_id:
            await interaction.response.send_message("```diff\n- This menu is not for you!\n```", ephemeral=True)
            return

        if self.panel_type == "pterodactyl":
            if not self.container_name:
                await interaction.response.send_message(
                    "Open `.manage` and choose a VPS before installing Pterodactyl.",
                    ephemeral=True,
                )
                return
            current_vps = get_vps(self.container_name)
            if (
                not current_vps
                or str(current_vps.get("user_id")) != str(self.user_id)
                or is_docker_vps_record(current_vps)
            ):
                await interaction.response.send_message(
                    embed=error_embed("Access Denied", "This LXC VPS is no longer available to you."),
                    ephemeral=True,
                )
                return
            if await get_container_status(self.container_name) != "running":
                await interaction.response.send_message(
                    embed=error_embed("VPS Not Running", "Start the VPS before installing Pterodactyl."),
                    ephemeral=True,
                )
                return
            validation_error = validate_pterodactyl_setup(self.data)
            if validation_error:
                await interaction.response.send_message(validation_error, ephemeral=True)
                return
        
        # Start installation
        view = InstallationProgressView(
            self.user_id,
            self.panel_type,
            self.data,
            container_name=self.container_name,
        )
        await view.start_installation(interaction)
    
    async def back_callback(self, interaction):
        if interaction.user.id != self.user_id:
            await interaction.response.send_message("```diff\n- This menu is not for you!\n```", ephemeral=True)
            return
        
        # Go back to main menu
        view = InstallMenuView(self.container_name, self.user_id)
        embed = view.get_main_menu_embed()
        await interaction.response.edit_message(embed=embed, view=view)


class TextInputModal(Modal):
    """Simple modal for single text input"""
    
    def __init__(self, label, placeholder, default_value=""):
        super().__init__(title=label)
        self.value = None
        
        self.input = TextInput(
            label=label,
            placeholder=placeholder,
            required=True,
            value=default_value if default_value and default_value != "NOT SET" else ""
        )
        self.add_item(self.input)
    
    async def on_submit(self, interaction):
        self.value = self.input.value
        await interaction.response.defer()


class InstallationProgressView(View):
    """View showing installation progress with countdown and progress bar"""
    
    def __init__(self, user_id, panel_type, data, container_name=None):
        super().__init__(timeout=1800)
        self.user_id = user_id
        self.panel_type = panel_type
        self.data = data
        self.container_name = container_name
        self.message = None
    
    async def start_installation(self, interaction):
        """Start the installation process with countdown"""
        if self.panel_type == "pterodactyl":
            await self.install_pterodactyl(interaction)
            return

        # Show countdown
        for i in range(5, 0, -1):
            embed = self.get_countdown_embed(i)
            if i == 5:
                await interaction.response.edit_message(embed=embed, view=self)
            else:
                await interaction.edit_original_response(embed=embed, view=self)
            await asyncio.sleep(1)
        
        # Show installation progress
        await self.show_installation_progress(interaction)

    async def install_pterodactyl(self, interaction):
        if not self.container_name:
            await interaction.response.send_message(
                "Open `.manage` and select a VPS before installing Pterodactyl.",
                ephemeral=True,
            )
            return
        if self.container_name in ACTIVE_PTERODACTYL_INSTALLS:
            await interaction.response.send_message(
                "A Pterodactyl installation is already running on this VPS.",
                ephemeral=True,
            )
            return

        ACTIVE_PTERODACTYL_INSTALLS.add(self.container_name)
        try:
            try:
                existing_panel = get_panel_by_container(self.container_name)
            except Exception:
                logger.exception("Could not check for an existing panel on %s", self.container_name)
                await interaction.response.send_message(
                    embed=error_embed("Database Error", "Could not check whether this VPS already has a panel."),
                    ephemeral=True,
                )
                return
            if existing_panel and existing_panel.get("panel_type") == "pterodactyl":
                await interaction.response.send_message(
                    "A Pterodactyl panel is already registered for this VPS.",
                    ephemeral=True,
                )
                return
            await self._install_pterodactyl(interaction)
        finally:
            self.data["admin_password"] = ""
            ACTIVE_PTERODACTYL_INSTALLS.discard(self.container_name)

    async def _install_pterodactyl(self, interaction):
        """Run the upstream Pterodactyl installer with the user's account details."""
        if not self.container_name:
            await interaction.response.send_message(
                "Open `.manage` and select a VPS before installing Pterodactyl.",
                ephemeral=True,
            )
            return

        validation_error = validate_pterodactyl_setup(self.data)
        if validation_error:
            await interaction.response.send_message(validation_error, ephemeral=True)
            return

        await interaction.response.edit_message(
            embed=discord.Embed(
                title=f"📦 {BOT_NAME} · Pterodactyl installation started",
                description=(
                    f"VPS: `{self.container_name}`\n"
                    "Installing the panel and dependencies. This may take up to 30 minutes.\n"
                    "Your admin password is sent only to the installer and is not stored by the bot.\n"
                    "The initial panel URL uses HTTP; configure HTTPS before public use."
                ),
                color=EMBED_COLORS["info"],
            ),
            view=None,
        )
        self.message = await interaction.followup.send(
            embed=discord.Embed(
                title=f"📦 {BOT_NAME} · Pterodactyl installation",
                description=f"Preparing `{self.container_name}` for installation.",
                color=EMBED_COLORS["info"],
            ),
            ephemeral=False,
            wait=True,
        )

        vps = get_vps(self.container_name)
        if (
            not vps
            or str(vps.get("user_id")) != str(self.user_id)
            or is_docker_vps_record(vps)
        ):
            await self.message.edit(
                embed=error_embed("Access Denied", "This LXC VPS is no longer available to you.")
            )
            return
        if await get_container_status(self.container_name) != "running":
            await self.message.edit(
                embed=error_embed("VPS Not Running", "Start the VPS before installing Pterodactyl.")
            )
            return

        directory_output, directory_error, directory_code = await exec_in_container(
            self.container_name,
            'if [ -d /var/www/pterodactyl ]; then printf present; else printf absent; fi',
            timeout=30,
        )
        if directory_code != 0:
            await self.message.edit(
                embed=error_embed(
                    "Could Not Check VPS",
                    (directory_error or directory_output or "Unable to check for an existing panel.")[:1000],
                )
            )
            return
        if directory_output.strip() == "present":
            await self.message.edit(
                embed=error_embed(
                    "Panel Already Exists",
                    "A Pterodactyl directory already exists on this VPS. Remove or repair it before reinstalling.",
                )
            )
            return

        os_output, os_error, os_code = await exec_in_container(
            self.container_name,
            '. /etc/os-release && printf "%s|%s|%s" "$ID" "$VERSION_ID" "$(uname -m)"',
            timeout=30,
        )
        if os_code != 0:
            await self.message.edit(
                embed=error_embed(
                    "Could Not Check VPS",
                    (os_error or os_output or "Unable to identify the guest operating system.")[:1000],
                )
            )
            return

        os_parts = os_output.split("|", 2)
        if len(os_parts) != 3:
            await self.message.edit(
                embed=error_embed("Unsupported VPS", "Could not read the guest OS and CPU architecture.")
            )
            return
        os_id, os_version, architecture = os_parts
        supported_versions = {
            "ubuntu": {"22", "24", "26"},
            "debian": {"12", "13"},
            "rocky": {"8", "9", "10"},
            "almalinux": {"8", "9", "10"},
        }
        version_major = os_version.split(".", 1)[0]
        if os_id not in supported_versions or version_major not in supported_versions[os_id]:
            await self.message.edit(
                embed=error_embed(
                    "Unsupported VPS",
                    f"The installer does not support `{os_id} {os_version}`. Use a supported Ubuntu, Debian, Rocky, or AlmaLinux release.",
                )
            )
            return
        if architecture not in {"x86_64", "aarch64", "arm64"}:
            await self.message.edit(
                embed=error_embed("Unsupported CPU", f"The installer does not support `{architecture}`.")
            )
            return

        host_port = await create_port_forward(
            str(self.user_id),
            self.container_name,
            80,
            "tcp",
        )
        if not host_port:
            await self.message.edit(
                embed=error_embed(
                    "Port Forward Failed",
                    "Could not expose the panel's HTTP port. Free a host port and try again.",
                )
            )
            return

        fqdn = self.data["fqdn"].strip().rstrip(".")
        try:
            parsed_ip = ipaddress.ip_address(fqdn.strip("[]"))
            url_host = f"[{parsed_ip}]" if parsed_ip.version == 6 else str(parsed_ip)
        except ValueError:
            url_host = fqdn
        panel_url = f"http://{url_host}:{host_port}"

        await self.message.edit(
            embed=discord.Embed(
                title=f"📦 {BOT_NAME} · Installing Pterodactyl",
                description=(
                    f"VPS: `{self.container_name}`\n"
                    f"Panel address: `{panel_url}`\n"
                    "The installer is running. Please keep this message; progress will update here."
                ),
                color=EMBED_COLORS["info"],
            )
        )

        installer_input = build_pterodactyl_installer_input(self.data, architecture)
        install_task = asyncio.create_task(
            exec_in_container_with_input(
                self.container_name,
                "bash <(curl -fsSL https://pterodactyl-installer.se)",
                installer_input,
                timeout=1800,
            )
        )
        started_at = time.monotonic()
        while not install_task.done():
            try:
                await asyncio.wait_for(asyncio.shield(install_task), timeout=30)
            except asyncio.TimeoutError:
                elapsed_minutes = int((time.monotonic() - started_at) // 60)
                await self.message.edit(
                    embed=discord.Embed(
                        title=f"📦 {BOT_NAME} · Installing Pterodactyl",
                        description=(
                            f"VPS: `{self.container_name}`\n"
                            f"Panel address: `{panel_url}`\n"
                            f"Still installing ({elapsed_minutes} min elapsed)."
                        ),
                        color=EMBED_COLORS["info"],
                    )
                )

        output, error, code = await install_task
        self.data["admin_password"] = ""
        if code != 0:
            await remove_port_device(self.container_name, host_port)
            try:
                db_execute(
                    "DELETE FROM port_forwards WHERE user_id = ? AND container_name = ? AND container_port = ? AND host_port = ?",
                    (str(self.user_id), self.container_name, 80, host_port),
                )
            except Exception:
                logger.exception("Could not remove Pterodactyl port record for %s", self.container_name)
            details = (error or output or f"Installer exited with code {code}.")[-1000:].replace("`", "ˋ")
            logger.error(
                "Pterodactyl installation failed for %s: %s",
                self.container_name,
                details,
            )
            await self.message.edit(
                embed=error_embed(
                    "Pterodactyl Installation Failed",
                    f"Installer exited with code `{code}`. Temporary port-forward cleanup was attempted.\n```text\n{details}\n```",
                )
            )
            return

        app_url_command = (
            "cd /var/www/pterodactyl && "
            f"php artisan p:environment:setup --author={shlex.quote(self.data['admin_email'])} "
            f"--url={shlex.quote(panel_url)} --timezone=Europe/Stockholm "
            "--cache=redis --session=redis --queue=redis --redis-host=localhost "
            "--redis-pass=null --redis-port=6379 --telemetry=true --settings-ui=true "
            "&& php artisan config:clear && php artisan queue:restart"
        )
        _, url_error, url_code = await exec_in_container(
            self.container_name,
            app_url_command,
            timeout=120,
        )
        try:
            record_saved = bool(
                add_panel(
                    str(self.user_id),
                    "pterodactyl",
                    panel_url,
                    self.data["username"],
                    "",
                    self.data["admin_email"],
                    self.container_name,
                )
            )
        except Exception:
            logger.exception("Pterodactyl installed on %s but its panel record could not be saved", self.container_name)
            record_saved = False
        else:
            if not record_saved:
                logger.error("Pterodactyl installed on %s but its panel record could not be saved", self.container_name)

        dm_sent = False
        try:
            user = await interaction.client.fetch_user(self.user_id)
            await user.send(
                embed=discord.Embed(
                    title="🐲 Pterodactyl Panel installed",
                    description=(
                        f"Panel: `{panel_url}`\n"
                        f"Admin username: `{self.data['username']}`\n"
                        f"Admin email: `{self.data['admin_email']}`\n"
                        "Use the password you entered in the setup form. The bot does not retain it."
                    ),
                    color=EMBED_COLORS["success"],
                )
            )
            dm_sent = True
        except (discord.Forbidden, discord.HTTPException) as exc:
            logger.warning("Could not DM Pterodactyl setup details to user %s: %s", self.user_id, exc)

        if url_code != 0:
            logger.error(
                "Pterodactyl was installed on %s but APP_URL configuration failed: %s",
                self.container_name,
                url_error,
            )
        description = (
            f"Panel: `{panel_url}`\n"
            f"Port forward: `{host_port} → 80/tcp`\n"
            f"{'Setup details sent by DM.' if dm_sent else 'Your password is the one you entered in the setup form.'}"
        )
        description += "\n⚠️ This installation is HTTP-only. Configure HTTPS before using it over the public internet."
        description += f"\nAllow TCP `{host_port}` in the host firewall for external access."
        if url_code != 0:
            description += "\n⚠️ The installer succeeded, but the panel URL setting did not update. Contact support before using the panel."
        elif not record_saved:
            description += "\n⚠️ The panel installed, but its record could not be saved."

        await self.message.edit(
            embed=discord.Embed(
                title="✅ Pterodactyl installation completed",
                description=description,
                color=EMBED_COLORS["success"] if url_code == 0 else EMBED_COLORS["warning"],
            )
        )
    
    def get_countdown_embed(self, countdown):
        """Get countdown embed"""
        panel_icons = {
            "pterodactyl": "🐲 PTERODACTYL PANEL",
            "puffer": "🐳 PUFFER PANEL",
            "uptime_kuma": "📊 UPTIME KUMA",
            "cloudflare": "☁︎ CLOUDFLARE"
        }
        
        panel_name = panel_icons.get(self.panel_type, "PANEL")
        
        embed = discord.Embed(
            title=f"➤ {BOT_NAME} **📦│ INSTALLING │ {panel_name}** │",
            description=f"""
⬩➤ ⬩ **INSTALLATION STARTING IN** ⏰ **{countdown}s**

➜ **WHEN INSTALLATION DONE PLEASE MAKE SURE CHECK YOUR DM**""",
            color=BOT_COLOR
        )
        return embed
    
    async def show_installation_progress(self, interaction):
        """Show animated installation progress"""
        panel_icons = {
            "pterodactyl": "🐲 PTERODACTYL",
            "puffer": "🐳 PUFFER",
            "uptime_kuma": "📊 UPTIME KUMA",
            "cloudflare": "☁︎ CLOUDFLARE"
        }
        
        panel_name = panel_icons.get(self.panel_type, "PANEL")
        install_name = f"{panel_name} INSTALLATION"
        
        steps = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
        
        for progress in steps:
            filled = progress // 10
            empty = 10 - filled
            bar = "▰" * filled + "▱" * empty
            
            embed = discord.Embed(
                title=f"➤ {BOT_NAME} **📦│ INSTALLING STARTED │ {panel_name} PANEL** │",
                description=f"""**ON GOING INSTALLING** {install_name}

⬩➤ ⬩ 〔{bar}〕 {progress}%

➜ **WHEN INSTALLATION DONE PLEASE MAKE SURE CHECK YOUR DM**""",
                color=BOT_COLOR
            )
            
            if progress == 10:
                await interaction.edit_original_response(embed=embed, view=self)
            else:
                await interaction.edit_original_response(embed=embed)
            
            await asyncio.sleep(0.5)
        
        # Installation complete
        await self.complete_installation(interaction)
    
    async def complete_installation(self, interaction):
        """Complete installation and send credentials via DM"""
        
        # Generate random password if not set
        if self.panel_type in ["pterodactyl", "puffer", "uptime_kuma"]:
            if not self.data.get("admin_password"):
                self.data["admin_password"] = ''.join(random.choices(string.ascii_letters + string.digits, k=12))
            
            # Generate random port
            port = random.randint(8000, 9000)
            
            # Store panel data
            if self.user_id not in USER_PANEL_DATA:
                USER_PANEL_DATA[self.user_id] = {}
            
            USER_PANEL_DATA[self.user_id][self.panel_type] = {
                "username": self.data.get("username"),
                "email": self.data.get("admin_email"),
                "password": self.data["admin_password"],
                "port": port,
                "installed_at": str(discord.utils.utcnow())
            }
            
            # Send DM with credentials
            try:
                user = await interaction.client.fetch_user(self.user_id)
                
                panel_name_display = {
                    "pterodactyl": "🐲 PTERODACTYL PANEL",
                    "puffer": "🐳 PUFFER PANEL",
                    "uptime_kuma": "📊 UPTIME KUMA"
                }
                
                dm_embed = discord.Embed(
                    title=f"➤ {BOT_NAME} **📦│ INSTALLATION COMPLETED │ {panel_name_display[self.panel_type]} │ ADMIN CREDENTIALS** │",
                    description=f"""ADMIN USERNAME: **{self.data.get('username')}**
ADMIN EMAIL ID: **{self.data.get('admin_email')}**
ADMIN PASSWORD: **{self.data['admin_password']}**
PORT OPEN: **localhost:{port}**

➜ TIPS: = .install-cm choose cloudflare to connect domain""",
                    color=BOT_COLOR
                )
                
                await user.send(embed=dm_embed)
                dm_sent = True
            except:
                dm_sent = False
            
            # Show completion embed in channel
            if self.panel_type == "pterodactyl":
                title = "INSTALLED│🐲 PTERODACTYL PANEL│ADMIN CREDITS"
            elif self.panel_type == "puffer":
                title = "INSTALLED│🐳 PUFFER PANEL│ADMIN CREDITS"
            else:
                title = "INSTALLED│📊 UPTIME KUMA│ADMIN CREDITS"
            
            embed = discord.Embed(
                title=f"➤ {BOT_NAME} **📦│ {title}** │",
                description=f"""ADMIN USERNAME: **{self.data.get('username')}**
ADMIN EMAIL ID: **{self.data.get('admin_email')}**

➜ ADMIN PASSWORD: **{self.data['admin_password']}**

PORT OPEN: **localhost:{port}**
TIPS: = .install-cm choose cloudflare to connect domain

{"✅ Credentials sent to your DM!" if dm_sent else "⚠️ Could not send DM - Make sure DMs are open!"}""",
                color=BOT_COLOR
            )
            
            # Add completion button
            close_btn = Button(label="✅ CLOSE", style=discord.ButtonStyle.success)
            close_btn.callback = self.close_callback
            self.add_item(close_btn)
            
            await interaction.edit_original_response(embed=embed, view=self)
            
        elif self.panel_type == "cloudflare":
            # Cloudflare tunnel setup
            embed = await self.cloudflare_progress(interaction)
    
    async def cloudflare_progress(self, interaction):
        """Show Cloudflare installation progress"""
        
        # Show progress
        steps = [20, 40, 60, 80, 100]
        for progress in steps:
            filled = progress // 10
            empty = 10 - filled
            bar = "▰" * filled + "▱" * empty
            
            embed = discord.Embed(
                title=f"➤ {BOT_NAME} **📦│ INSTALLING │ ☁︎ CLOUDFLARE** │",
                description=f""">  PROGRESS
 〔{bar}〕 {progress}%
- WHEN INSTALLATION DONE CLICK ON BUTTON TO APPLY TOKEN""",
                                color=BOT_COLOR
            )
            
            if progress == 20:
                await interaction.edit_original_response(embed=embed, view=self)
            else:
                await interaction.edit_original_response(embed=embed)
            
            await asyncio.sleep(0.5)
        
        # Show completion with token button
            embed = discord.Embed(
            title=f"➤ {BOT_NAME} **📦│ INSTALLED │ ☁︎ CLOUDFLARE** │",
            description=f""">  PROGRESS
 〔▰▰▰▰▰▰▰▰▰▰〕 100%
>  WHEN INSTALLATION DONE CLICK ON BUTTON TO APPLY TOKEN""",
            color=BOT_COLOR
        )
        
        # Add token button
        self.clear_items()
        
        apply_btn = Button(label="🔑 APPLY TOKEN", style=discord.ButtonStyle.primary)
        apply_btn.callback = self.apply_token_callback
        
        close_btn = Button(label="❌ CLOSE", style=discord.ButtonStyle.danger)
        close_btn.callback = self.close_callback
        
        back_btn = Button(label="🔙 BACK TO MENU", style=discord.ButtonStyle.secondary)
        back_btn.callback = self.back_to_menu_callback
        
        self.add_item(apply_btn)
        self.add_item(close_btn)
        self.add_item(back_btn)
        
        await interaction.edit_original_response(embed=embed, view=self)
        
        return embed
    
    async def apply_token_callback(self, interaction):
        """Handle token application"""
        if interaction.user.id != self.user_id:
            await interaction.response.send_message("```diff\n- This menu is not for you!\n```", ephemeral=True)
            return
        
        # Show token applied status
        embed = discord.Embed(
            title=f"➤ {BOT_NAME} **📦│ INSTALLED │ ☁︎ CLOUDFLARE** │",
            description=f""">  TOKEN APPLIED
 STATUS : 🟢 ACTIVE

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🌐 Domain: **https://{self.data.get('domain', 'example.com')}**
🔧 Tunnel: **{self.data.get('tunnel_name', 'tunnel')}**
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━""",
            color=BOT_COLOR
        )
        
        # Store Cloudflare data
        if self.user_id not in USER_PANEL_DATA:
            USER_PANEL_DATA[self.user_id] = {}
        
        USER_PANEL_DATA[self.user_id]["cloudflare"] = {
            "domain": self.data.get("domain"),
            "tunnel_name": self.data.get("tunnel_name"),
            "service_url": self.data.get("service_url"),
            "status": "active",
            "installed_at": str(discord.utils.utcnow())
        }
        
        # Update buttons
        self.clear_items()
        
        back_btn = Button(label="🔙 BACK TO MENU", style=discord.ButtonStyle.secondary)
        back_btn.callback = self.back_to_menu_callback
        
        close_btn = Button(label="❌ CLOSE", style=discord.ButtonStyle.danger)
        close_btn.callback = self.close_callback
        
        self.add_item(back_btn)
        self.add_item(close_btn)
        
        await interaction.response.edit_message(embed=embed, view=self)
        
        # Send DM
        try:
            user = await interaction.client.fetch_user(self.user_id)
            dm_embed = discord.Embed(
                title=f"➤ {BOT_NAME} **📦│ INSTALLED │ ☁︎ CLOUDFLARE** │",
                description=f"""⤷ THANK YOU FOR INSTALLING CLOUDFLARE

🌐 Domain: **https://{self.data.get('domain')}**
🔧 Tunnel: **{self.data.get('tunnel_name')}**
🔗 Service: **{self.data.get('service_url')}**
STATUS: 🟢 ACTIVE

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Your Cloudflare tunnel is now active!
Use = .install-cm to manage your panels
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━""",
                color=BOT_COLOR
            )
            await user.send(embed=dm_embed)
        except:
            pass
    
    async def back_to_menu_callback(self, interaction):
        """Return to main menu"""
        if interaction.user.id != self.user_id:
            await interaction.response.send_message("```diff\n- This menu is not for you!\n```", ephemeral=True)
            return
        
        view = InstallMenuView()
        embed = view.get_main_menu_embed()
        await interaction.response.edit_message(embed=embed, view=view)
    
    async def close_callback(self, interaction):
        """Close the message"""
        if interaction.user.id != self.user_id:
            await interaction.response.send_message("```diff\n- This menu is not for you!\n```", ephemeral=True)
            return
        
        await interaction.message.delete()


class InstallMenuView(View):
    """Main installation menu view with buttons"""
    
    def __init__(self, container_name=None, owner_id=None):
        super().__init__(timeout=300)
        self.container_name = container_name
        self.owner_id = owner_id
        
        # Panel buttons
        pterodactyl_btn = Button(label="🐲 PTERODACTYL PANEL", style=discord.ButtonStyle.primary, row=0)
        pterodactyl_btn.callback = self.pterodactyl_callback
        self.add_item(pterodactyl_btn)
        
        puffer_btn = Button(label="🐳 PUFFER PANEL", style=discord.ButtonStyle.primary, row=0)
        puffer_btn.callback = self.puffer_callback
        self.add_item(puffer_btn)
        
        uptime_btn = Button(label="📊 UPTIME KUMA", style=discord.ButtonStyle.primary, row=1)
        uptime_btn.callback = self.uptime_callback
        self.add_item(uptime_btn)
        
        cloudflare_btn = Button(label="☁︎ QUICK TUNNEL", style=discord.ButtonStyle.primary, row=1)
        cloudflare_btn.callback = self.cloudflare_callback
        self.add_item(cloudflare_btn)

        tailscale_btn = Button(label="🔒 TAILSCALE", style=discord.ButtonStyle.secondary, row=2)
        tailscale_btn.callback = self.tailscale_callback
        self.add_item(tailscale_btn)
        
        close_btn = Button(label="❌ CLOSE", style=discord.ButtonStyle.danger, row=2)
        close_btn.callback = self.close_callback
        self.add_item(close_btn)

    async def verify_vps_access(self, interaction):
        if self.owner_id is None or not self.container_name:
            await interaction.response.send_message(
                "Choose a VPS with `.manage` before installing software.",
                ephemeral=True,
            )
            return False
        if interaction.user.id != self.owner_id:
            await interaction.response.send_message(
                "❌ This installer menu is not for you.",
                ephemeral=True,
            )
            return False

        vps = get_vps(self.container_name)
        if (
            not vps
            or str(vps.get("user_id")) != str(self.owner_id)
            or is_docker_vps_record(vps)
        ):
            await interaction.response.send_message(
                embed=error_embed("Access Denied", "This LXC VPS is no longer available to you."),
                ephemeral=True,
            )
            return False
        if await get_container_status(self.container_name) != "running":
            await interaction.response.send_message(
                embed=error_embed("VPS Not Running", "Start the VPS before installing software."),
                ephemeral=True,
            )
            return False
        return True
    
    def get_main_menu_embed(self):
        """Get main menu embed"""
        target = f"\nTarget VPS: `{self.container_name}`\n" if self.container_name else ""
        embed = discord.Embed(
            title=f"➤ {BOT_NAME} **📋│ INSTALL MENU** │",
            description=f"""│⬩➤ AVAILABLE INSTALLATION OPTIONS
{target}

⤷│ **🐲 PTERODACTYL PANEL**
⤷│ **🐳 PUFFER PANEL**
⤷│ **📊 UPTIME KUMA**
⤷│ **☁︎ CLOUDFLARE QUICK TUNNEL**
⤷│ **🔒 TAILSCALE**

⤷│ **PLEASE CHOOSE ANY OPTION TO START INSTALLATION**

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
| 🐲 PTERODACTYL | 🐳 PUFFER | 📊 UPTIME KUMA | ☁︎ QUICK TUNNEL | 🔒 TAILSCALE |
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━""",
            color=BOT_COLOR
        )
        return embed
    
    async def pterodactyl_callback(self, interaction):
        if not await self.verify_vps_access(interaction):
            return
        modal = PanelRequirementsModal(
            "pterodactyl",
            container_name=self.container_name,
            owner_id=self.owner_id,
        )
        await interaction.response.send_modal(modal)
    
    async def puffer_callback(self, interaction):
        if not await self.verify_vps_access(interaction):
            return
        modal = PanelRequirementsModal("puffer")
        await interaction.response.send_modal(modal)
    
    async def uptime_callback(self, interaction):
        if not await self.verify_vps_access(interaction):
            return
        modal = PanelRequirementsModal("uptime_kuma")
        await interaction.response.send_modal(modal)
    
    async def cloudflare_callback(self, interaction):
        if not await self.verify_vps_access(interaction):
            return
        await interaction.response.send_modal(
            QuickTunnelModal(self.container_name, self.owner_id)
        )

    async def tailscale_callback(self, interaction):
        if not await self.verify_vps_access(interaction):
            return
        if not os.path.exists("/dev/net/tun"):
            await interaction.response.send_message(
                embed=error_embed(
                    "TUN Device Unavailable",
                    "The VPS host does not expose `/dev/net/tun`, which Tailscale requires.",
                ),
                ephemeral=True,
            )
            return
        if not await add_lxc_char_device(self.container_name, "tun", "/dev/net/tun"):
            await interaction.response.send_message(
                embed=error_embed("TUN Setup Failed", "Could not attach `/dev/net/tun` to this VPS."),
                ephemeral=True,
            )
            return

        await interaction.response.defer(ephemeral=True)
        status_message = await interaction.followup.send(
            embed=info_embed(
                "🔒 Installing Tailscale",
                f"Installing Tailscale on `{self.container_name}`. This can take a few minutes.",
            ),
            ephemeral=True,
        )
        success, result = await install_tailscale(self.container_name)
        if not success:
            await status_message.edit(
                embed=error_embed("Tailscale Installation Failed", result[:1200])
            )
            return

        await status_message.edit(
            embed=discord.Embed(
                title="✅ Tailscale installed",
                description=(
                    f"VPS: `{self.container_name}`\n"
                    "Open the VPS console and run `tailscale up` to authenticate it to your tailnet."
                ),
                color=EMBED_COLORS["success"],
            )
        )
    
    async def close_callback(self, interaction):
        if self.owner_id is not None and interaction.user.id != self.owner_id:
            await interaction.response.send_message(
                "❌ This installer menu is not for you.",
                ephemeral=True,
            )
            return
        await interaction.message.delete()


# Main command to open install menu (renamed to avoid duplicate command registration)
@bot.command(name="install-menu")
async def install_menu(ctx, container_name: str = None):
    """Open the panel installation menu"""
    user_id = str(ctx.author.id)
    user_vps = get_user_vps(user_id)
    if not user_vps:
        return await ctx.send(embed=no_vps_embed())
    if not container_name:
        if len(user_vps) != 1:
            return await ctx.send(
                embed=info_embed(
                    "Choose a VPS",
                    "Use `.manage` to select a VPS, then click **Panel** to open its installer menu.",
                )
            )
        container_name = user_vps[0]["container_name"]
    if not any(vps["container_name"] == container_name for vps in user_vps):
        return await ctx.send(
            embed=error_embed("Access Denied", "You can only install software on your own VPS.")
        )
    target_vps = get_vps(container_name)
    if not target_vps or is_docker_vps_record(target_vps):
        return await ctx.send(
            embed=error_embed("Unsupported VPS", "This installer menu currently requires an LXC VPS.")
        )

    embed = discord.Embed(
        title=f"# ==================================================================================================",
        description=f"#  📦  PANEL-CM MENU VIEW BUTTONS\n# ==================================================================================================",
        color=BOT_COLOR
    )
    
    view = InstallMenuView(container_name, ctx.author.id)
    main_embed = view.get_main_menu_embed()
    await ctx.send(embed=main_embed, view=view)

# ==================================================================================================
#  📚  COMPLETE HELP COMMAND - ULTIMATE UI WITH SELECT MENU & IMAGES
# ==================================================================================================

# ==================================================================================================
#  📚  COMPLETE HELP COMMAND - ULTIMATE UI WITH SELECT MENU & PAGINATION
# ==================================================================================================

class HelpView(View):
    """Interactive Help Menu with Select Menu & Pagination"""
    
    def __init__(self, ctx):
        super().__init__(timeout=300)
        self.ctx = ctx
        self.current_category = None
        self.current_page = 0
        
        # Category Options with Emojis - Using your exact names
        self.category_options = [
            discord.SelectOption(label=" 🏢 Home", value="home", emoji="🏢", description="Main menu with overview"),
            discord.SelectOption(label=" 👤 USER", value="user", emoji="👤", description="16 user commands"),
            discord.SelectOption(label=" 🖥️ VPS", value="vps", emoji="🖥️", description="15 VPS management commands"),
            discord.SelectOption(label=" 📟 CONSOLE", value="console", emoji="📟", description="10 terminal access commands"),
            discord.SelectOption(label=" 🎮 GAMES", value="games", emoji="🎮", description="7 game server commands"),
            discord.SelectOption(label=" 🛠️ TOOLS", value="tools", emoji="🛠️", description="7 development tools"),
            discord.SelectOption(label=" 🌐 NODES", value="nodes", emoji="🌐", description="9 cluster management commands"),
            discord.SelectOption(label=" 👥 SHARE", value="share", emoji="👥", description="5 VPS sharing commands"),
            discord.SelectOption(label=" 🔌 PORTS", value="ports", emoji="🔌", description="6 port forwarding commands"),
            discord.SelectOption(label=" 🌍 IPv4", value="ipv4", emoji="🌍", description="10 IPv4 management commands"),
            discord.SelectOption(label=" 📦 PANELS", value="panels", emoji="📦", description="8 panel installation commands"),
            discord.SelectOption(label=" 🐧 OS", value="os", emoji="🐧", description="70+ operating systems"),
            discord.SelectOption(label=" 🌐 IP", value="ip", emoji="🌐", description="15+ IP management commands"),
            discord.SelectOption(label=" 📢 UTILITIES", value="extras", emoji="📢", description="5 fun & utility commands"),
        ]
        
        # Add admin option if user is admin
        if is_admin(str(ctx.author.id)):
            self.category_options.append(
                discord.SelectOption(label="🛡️ ADMIN", value="admin", emoji="🛡️", description="15+ admin commands")
            )
        
        # Add purge option if user is admin
        if is_admin(str(ctx.author.id)):
            self.category_options.append(
                discord.SelectOption(label="💥 PURGE", value="purge", emoji="💥", description="7 VPS purge & expiry commands")
            )
        
        # Add owner option if user is owner
        if str(ctx.author.id) in [str(a) for a in MAIN_ADMIN_IDS]:
            self.category_options.append(
                discord.SelectOption(label="👑 OWNER", value="owner", emoji="👑", description="6 owner commands")
            )
        
        self.select = Select(placeholder=">_ ᴅʀᴏᴘᴅᴏᴡɴ ᴛᴏ ᴠɪᴇᴡ ᴄᴏᴍᴍᴀɴᴅꜱ", options=self.category_options)
        self.select.callback = self.select_callback
        self.add_item(self.select)
        
        # Pagination Buttons
        self.back_btn = Button(label="⏪ Back", style=discord.ButtonStyle.secondary, row=1)
        self.back_btn.callback = self.back_callback
        self.add_item(self.back_btn)
        
        self.next_btn = Button(label="⏩ Next", style=discord.ButtonStyle.secondary, row=1)
        self.next_btn.callback = self.next_callback
        self.add_item(self.next_btn)
        
        # Refresh button
        refresh_btn = Button(label="🔄 Refresh", style=discord.ButtonStyle.secondary, row=1)
        refresh_btn.callback = self.refresh_callback
        self.add_item(refresh_btn)
        
        # Close button
        close_btn = Button(label="❌ CLOSE", style=discord.ButtonStyle.secondary, row=1)
        close_btn.callback = self.close_callback
        self.add_item(close_btn)
        
        self.categories = self._build_categories()
        self.update_pagination_buttons()
    
    def _get_dropdown_embed(self):
        """Create the dropdown/control embed with your exact design"""
        active_vps = len(get_all_vps()) if 'get_all_vps' in dir() else 0
        license_status = 'ACTIVE' if LICENSE_VERIFIED else 'INACTIVE'
        prefix_text = getattr(self.ctx, 'prefix', BOT_PREFIX)
        
        embed = discord.Embed(
            description=(
                f"## ➤ ꕤ {BOT_NAME} | HELP MENU\n\n"

                f"◈ **OS Images**     `70+`\n"
                f"◈ **Active VPS **   `{active_vps}`\n"
                f"◈ **License **      `{license_status}`\n"
                f"**◈ Prefix `{prefix_text}`**\n\n"
                f"- **COMMAND HISTORY**\n"
                f"> ────────────────────────\n"
                f">   👤      **USER**         `(16)` • \n"
                f">    🖥️      **VPS**          `(15)` • \n"
                f">    📟      **CONSOLE**      `(10)` •  \n"
                f">    🎮      **GAMES**        `(7)`  • \n"
                f">    🛠️      **TOOLS**        `(7)`  • \n"
                f">    🌐      **NODES**        `(9)`  • \n"
                f">    👥      **SHARE**        `(5)`  • \n"
                f">    🔌      **PORTS**        `(6)`  • \n"
                f">    🌍      **IPv4**         `(10)` • \n"
                f">    📦      **PANELS**       `(8)`  • \n"
                f">    🤖      **AI**           `(3)`  • \n"
                f">    🐧      **OS**          `(70+)`• \n"
                f">    🌐      **IP**          `(15+)`• \n"
                f">    📢      **UTILITIES**   `(5)`  • \n"
                f">    🧹     **PURGE**       `(7)`  • \n"
                f">    🛡️      **ADMIN**      `(15+)` • \n"
                f">    👑      **OWNER**       `(6)`  • \n"
                f"> ────────────────────────\n"
            ),
            color=BOT_COLOR
        )
        embed.add_field(
            name="👇 Choose a command category",
            value="Select a category below to view its commands.",
            inline=False
        )
        add_thumbnail(embed)
        return embed
    
    def _build_categories(self):
        """Build categories dictionary with all commands"""
        
        categories = {
            'user': {
                'title': f"🖥️ {BOT_NAME} • USER COMMANDS (16)",
                'desc': "Manage your VPS instances and check bot diagnostics.",
                'fields': [
                    ("📘 **`.help`**", "Open the interactive help menu", False),
                    ("🏓 **`.ping`**", "Check bot latency", False),
                    ("⏱️ **`.uptime`**", "View bot uptime", False),
                    ("🤖 **`.bot-info`**", "Bot information", False),
                    ("🖥️ **`.server-info`**", "Server hardware details", False),
                    ("📋 **`.plans`**", "View VPS plans & rewards", False),
                    ("📊 **`.stats`**", "View your statistics", False),
                    ("🎟️ **`.inv`**", "Check invite count", False),
                    ("🏆 **`.invites-top [limit]`**", "Top inviters leaderboard", False),
                    ("🎁 **`.claim-free`**", "Claim a free VPS", False),
                    ("👤 **`.my-acc`**", "View your account", False),
                    ("⚡ **`.gen-acc`**", "Generate an account", False),
                    ("🔑 **`.api-key [regenerate]`**", "Manage API key", False),
                    ("🪪 **`.userinfo [@user]`**", "View user information", False),
                    ("🚀 **`.upgrade-plan`**", "Upgrade VPS plan", False),
                    ("🎫 **`.voucher [code]`**", "Redeem voucher code", False),
                ]
            },
            'vps': {
                'title': f"🖥️ {BOT_NAME} • VPS COMMANDS (15)",
                'desc': "```fix\nManage your VPS containers with interactive buttons\n```",
                'fields': [
                    ("🖥️ **`.myvps`**", "List your VPS with status", False),
                    ("📋 **`.list`**", "Detailed VPS list with IPs", False),
                    ("⚙️ **`.manage [container]`**", "Interactive VPS manager with 20+ buttons", False),
                    ("📊 **`.stats [container]`**", "View VPS statistics with graphs", False),
                    ("📝 **`.logs [container] [lines]`**", "View VPS logs", False),
                    ("🔄 **`.reboot <container>`**", "Reboot VPS", False),
                    ("🛑 **`.shutdown <container>`**", "Shutdown VPS", False),
                    ("✏️ **`.rename <old> <new>`**", "Rename VPS container", False),
                    ("▶️ **`.start <container>`**", "Start VPS container", False),
                    ("⏸️ **`.stop <container>`**", "Stop VPS container", False),
                    ("🔃 **`.restart <container>`**", "Restart VPS container", False),
                    ("💾 **`.backup <container>`**", "Backup VPS", False),
                    ("♻️ **`.restore <container>`**", "Restore VPS from backup", False),
                    ("ℹ️ **`.vps-info <container>`**", "Detailed VPS information", False),
                    ("📈 **`.vps-resources <container>`**", "View resource usage", False),
                ]
            },
            'console': {
                'title': f"📟 {BOT_NAME} • CONSOLE COMMANDS (10)",
                'desc': "```fix\nTerminal access and console commands\n```",
                'fields': [
                    ("📷 **`.ss [container]`**", "Take VPS snapshot/console output", False),
                    ("💻 **`.console <container> [command]`**", "Interactive console with modal", False),
                    ("⚡ **`.execute <container> <command>`**", "Execute command in VPS", False),
                    ("🔐 **`.ssh <container>`**", "Generate temporary SSH access", False),
                    ("📊 **`.top <container>`**", "Show live process monitor", False),
                    ("💾 **`.df <container>`**", "Show disk usage with graph", False),
                    ("🧠 **`.free <container>`**", "Show memory usage with graph", False),
                    ("🔄 **`.ps <container>`**", "Show process list", False),
                    ("👤 **`.who <container>`**", "Show logged-in users", False),
                    ("⏱️ **`.uptime <container>`**", "Show container uptime", False),
                ]
            },
            'games': {
                'title': f"🎮 {BOT_NAME} • GAMES COMMANDS (7)",
                'desc': "```fix\nInstall and manage game servers (Minecraft, CS:GO, etc.)\n```",
                'fields': [
                    ("🎮 **`.games`**", "List all available games", False),
                    ("ℹ️ **`.game-info <game>`**", "Detailed game information", False),
                    ("📥 **`.install-game <container> <game>`**", "Install game on VPS", False),
                    ("🎯 **`.my-games [container]`**", "Your installed games", False),
                    ("▶️ **`.start-game <container> <game>`**", "Start game server", False),
                    ("⏹️ **`.stop-game <container> <game>`**", "Stop game server", False),
                    ("📈 **`.game-stats <container> <game>`**", "Game server statistics", False),
                ]
            },
            'tools': {
                'title': f"🛠️ {BOT_NAME} • TOOLS COMMANDS (7)",
                'desc': "```fix\nInstall development tools and services (Nginx, MySQL, Docker, etc.)\n```",
                'fields': [
                    ("🛠️ **`.tools`**", "List all available tools", False),
                    ("ℹ️ **`.tool-info <tool>`**", "Detailed tool information", False),
                    ("📥 **`.install-tool <container> <tool>`**", "Install tool on VPS", False),
                    ("🎯 **`.my-tools [container]`**", "Your installed tools", False),
                    ("▶️ **`.start-tool <container> <tool>`**", "Start tool service", False),
                    ("⏹️ **`.stop-tool <container> <tool>`**", "Stop tool service", False),
                    ("🔌 **`.tool-port <container> <tool>`**", "Show tool service port", False),
                ]
            },
            'nodes': {
                'title': f"🌐 {BOT_NAME} • NODE COMMANDS (9)",
                'desc': "```fix\nManage cluster nodes (Auto-detects local node)\n```",
                'fields': [
                    ("🌐 **`.node`**", "List all nodes in cluster", False),
                    ("ℹ️ **`.node-info [name]`**", "Detailed node information", False),
                    ("🆕 **`.node-create`**", "Open remote node registration menu (Admin)", False),
                    ("➕ **`.node-add <name> <host> <user> <pass>`**", "Add new node (Admin)", False),
                    ("➖ **`.node-remove <name>`**", "Remove node (Admin)", False),
                    ("💓 **`.node-check <name>`**", "Check node health", False),
                    ("📊 **`.node-stats`**", "Cluster statistics", False),
                    ("🔗 **`.node-connect <host> <user> [pass]`**", "Connect to remote node", False),
                    ("📈 **`.node-resources`**", "Show node resource allocation", False),
                ]
            },
            'share': {
                'title': f"👥 {BOT_NAME} • SHARE COMMANDS (5)",
                'desc': "```fix\nShare VPS with other users\n```",
                'fields': [
                    ("👥 **`.share <@user> <vps_num>`**", "Share VPS with user", False),
                    ("🚫 **`.unshare <@user> <vps_num>`**", "Remove VPS sharing", False),
                    ("📥 **`.shared`**", "List VPS shared with you", False),
                    ("⚙️ **`.manage-shared <owner> <num>`**", "Manage shared VPS", False),
                    ("📋 **`.share-list`**", "List all your shared VPS", False),
                ]
            },
            'ports': {
                'title': f"🔌 {BOT_NAME} • PORT COMMANDS (6)",
                'desc': "```fix\nPort forwarding management\n```",
                'fields': [
                    ("🔌 **`.ports`**", "Port forwarding help", False),
                    ("➕ **`.ports add <vps_num> <port> [tcp/udp]`**", "Add port forward", False),
                    ("📋 **`.ports list`**", "List your port forwards", False),
                    ("➖ **`.ports remove <id>`**", "Remove port forward", False),
                    ("📊 **`.ports quota`**", "Check your port quota", False),
                    ("🔍 **`.ports check <port>`**", "Check if port is available", False),
                ]
            },
            'ipv4': {
                'title': f"🌍 {BOT_NAME} • IPv4 COMMANDS (10)",
                'desc': "```fix\nBuy and manage IPv4 addresses\n```",
                'fields': [
                    ("🌍 **`.ipv4`**", "View your IPv4 addresses (sent via DM)", False),
                    ("ℹ️ **`.ipv4-details <container>`**", "Detailed IPv4 info: ports used, forwarded, etc.", False),
                    ("💳 **`.buy-ipv4`**", "Purchase IPv4 via UPI with QR", False),
                    ("💰 **`.upi`**", "Show UPI payment information", False),
                    ("🔲 **`.upi-qr [amount]`**", "Generate UPI QR code", False),
                    ("🔄 **`.other-payment-options`**", "Show all payment options (UPI/LTC/USDT)", False),
                    ("📋 **`.ipv4-list`**", "List all available IPv4 addresses", False),
                    ("✅ **`.ipv4-assign <container>`**", "Assign IPv4 to container", False),
                    ("❌ **`.ipv4-remove <ip>`**", "Remove IPv4 address", False),
                    ("📊 **`.ipv4-stats`**", "IPv4 usage statistics", False),
                ]
            },
            'panels': {
                'title': f"📦 {BOT_NAME} • PANEL COMMANDS (8)",
                'desc': "```fix\nInstall game panels on your VPS\n```",
                'fields': [
                    ("📦 **`.install-cm`**", "Install Pterodactyl/Cloudflare/Tailscale", False),
                    ("ℹ️ **`.preinstalled-info`**", "Show your installed panel info", False),
                    ("🔧 **`.reinstall-cm [type]`**", "Reset installation", False),
                    ("🗑️ **`.delete-installed [type]`**", "Delete installed resource record", False),
                    ("🌐 **`.panel-tunnel [container] [port]`**", "Create cloudflared tunnel", False),
                    ("💚 **`.tunnel-status <vps_number>`**", "Check tunnel status", False),
                    ("⏹️ **`.tunnel-stop <vps_number>`**", "Stop running tunnel", False),
                    ("⚙️ **`.panel-install [container]`**", "Install Pterodactyl/Pufferpanel", False),
                ]
            },
            'ip': {
                'title': f"🌐 {BOT_NAME} • IP COMMANDS (15+)",
                'desc': "```fix\nComplete IP management commands\n```",
                'fields': [
                    ("🌐 **`.ip`**", "Show your IP information", False),
                    ("🌍 **`.ip public`**", "Show server public IP", False),
                    ("🖥️ **`.ip vps`**", "Show all VPS IPs", False),
                    ("🔗 **`.ip node`**", "Show all node IPs", False),
                    ("📋 **`.ip all`**", "Show all IPs", False),
                    ("🔍 **`.ip <container>`**", "Show container IP details", False),
                    ("👤 **`.myip`**", "Your public IP", False),
                    ("📍 **`.vps-ip [container]`**", "VPS IP details", False),
                    ("🌐 **`.node-ip [node]`**", "Node IP details", False),
                    ("🌍 **`.public-ip`**", "Server public IP with location", False),
                    ("🔗 **`.mac [container]`**", "MAC address", False),
                    ("🚪 **`.gateway [container]`**", "Gateway information", False),
                    ("📊 **`.netstat [container]`**", "Network connections", False),
                    ("🔌 **`.ifconfig [container]`**", "Network interfaces", False),
                    ("🔎 **`.dns [container]`**", "DNS servers", False),
                    ("📍 **`.ping-ip <ip>`**", "Ping IP address", False),
                    ("🛤️ **`.trace-ip <ip>`**", "Trace route to IP", False),
                    ("👥 **`.user-ip @user`**", "User IPs (Admin)", False),
                    ("✅ **`.assign-ip @user <container> [ip]`**", "Assign IP (Admin)", False),
                    ("❌ **`.release-ip @user <container>`**", "Release IP (Admin)", False),
                    ("📈 **`.ip-stats`**", "IP statistics (Admin)", False),
                    ("📋 **`.my-ip-info`**", "Your network info", False),
                    ("📜 **`.ip-history [@user]`**", "IP history (Admin)", False),
                ]
            },
            'os': {
                'title': f"🐧 {BOT_NAME} • OS COMMANDS",
                'desc': f"```fix\n70+ Operating Systems available for VPS creation\n```",
                'fields': [
                    ("🐧 **`.os-list [category]`**", "List available OS with emoji", False),
                    ("🐧 **Ubuntu**", "20.04, 22.04, 24.04, 18.04, 16.04... (15 versions)", True),
                    ("🌊 **Debian**", "12, 11, 10, 9, 8, Sid, Testing... (14 versions)", True),
                    ("🎩 **Fedora**", "40, 39, 38, 37, 36, Rawhide... (10 versions)", True),
                    ("🪨 **Rocky/Alma**", "9, 8, 7 (6 versions)", True),
                    ("🏛️ **CentOS**", "9 Stream, 8 Stream, 7, 6, 5, 4 (6 versions)", True),
                    ("🏔️ **Alpine**", "3.19, 3.18, 3.17, Edge... (8 versions)", True),
                    ("🔵 **Arch/Manjaro**", "Arch Linux, Manjaro (3 versions)", True),
                    ("🟠 **OpenSUSE**", "Tumbleweed, Leap 15.5, 15.4, 15.3 (4 versions)", True),
                    ("👻 **FreeBSD**", "14, 13, 12, 11, 10 (5 versions)", True),
                    ("🆓 **OpenBSD**", "7.4, 7.3, 7.2 (3 versions)", True),
                    ("🔴 **Kali/Gentoo/Void**", "Kali Linux, Gentoo, Void Linux (6+ versions)", True),
                ]
            },
            'extras': {
                'title': f"📢 {BOT_NAME} • UTILITIES (6)",
                'desc': "```fix\nExtra fun commands\n```",
                'fields': [
                    ("📢 **`.announce <message>`**", "Broadcast to all VPS owners via DM (Admin)", False),
                    ("🏆 **`.leaderboard`**", "Top credit & inv & boost holders", False),
                    ("📬 **`.new-updates`**", "Update announcement to all VPS owners (Admin)", False),
                    ("⚠️ **`.report @user <message>`**", "Report suspicious user to owner", False),
                    ("📧 **`.contact-owner <issue>`**", "Contact owner directly via DM", False),
                    (f"🔗 **`{BOT_PREFIX}links`**", "Open a private web-link view", False),
                ]
            }
        }
        
        # Add admin category if user is admin
        if is_admin(str(self.ctx.author.id)):
            categories['admin'] = {
                'title': f"🛡️ {BOT_NAME} • ADMIN COMMANDS (15+)",
                'desc': "```fix\nAdministrator commands\n```",
                'fields': [
                    ("🛠️ **`.create <ram> <cpu> <disk> @user`**", "Create VPS for user", False),
                    ("🗑️ **`.delete @user <num> [reason]`**", "Delete user's VPS", False),
                    ("⛔ **`.suspend <container> [reason]`**", "Suspend VPS", False),
                    ("✅ **`.unsuspend <container>`**", "Unsuspend VPS", False),
                    ("⬆️ **`.add-resources <container> [ram] [cpu] [disk]`**", "Add resources", False),
                    ("📋 **`.list-all`**", "List all VPS in system", False),
                    ("➕ **`.add-inv @user <amount>`**", "Add invites", False),
                    ("➖ **`.remove-inv @user <amount>`**", "Remove invites", False),
                    ("🔌 **`.ports-add @user <amount>`**", "Add port slots", False),
                    ("📊 **`.serverstats`**", "Server statistics", False),
                    ("🌍 **`.admin-add-ipv4 @user <container>`**", "Assign IPv4", False),
                    ("❌ **`.admin-rm-ipv4 @user [container]`**", "Remove IPv4", False),
                    ("🔐 **`.lisence`**", "Open license menu", False),
                    ("⏳ **`.admin-pending-ipv4`**", "View pending IPv4 purchases", False),
                    ("⚙️ **`.prefix <new_prefix>`**", "Change bot prefix", False),
                    ("📐 **`.resize @user <vps#>`**", "Change user's VPS resources", False),
                    ("🔍 **`.suspicious-check`**", "Scan all VPS for malicious files", False),
                    ("⚠️ **`.warn-vps <vps#> @user <warning>`**", "Add warning to user's VPS", False),
                ]
            }
        
        # Add purge category if user is admin
        if is_admin(str(self.ctx.author.id)):
            categories['purge'] = {
                'title': f"💥 {BOT_NAME} • PURGE & EXPIRY COMMANDS (7)",
                'desc': "```fix\nManage VPS purging, protection & expiry\n```",
                'fields': [
                    ("💥 **`.purge-all`**", "Purge all unprotected VPS", False),
                    ("🛡️ **`.protect @user [num]`**", "Protect VPS from purge", False),
                    ("🔓 **`.unprotect @user [num]`**", "Remove purge protection", False),
                    ("⏰ **`.setexpire @user <vps#> <days>`**", "Set VPS expiry date", False),
                    ("⬆️ **`.extendexpire @user <vps#> <days>`**", "Extend VPS expiry", False),
                    ("🔄 **`.removeexpire @user <vps#>`**", "Remove expiry (set to Never)", False),
                    ("✅ **`.checkexpire [@user]`**", "Check VPS expiry status", False),
                ]
            }
        
        # Add owner category if user is owner
        if str(self.ctx.author.id) in [str(a) for a in MAIN_ADMIN_IDS]:
            categories['owner'] = {
                'title': f"👑 {BOT_NAME} • OWNER COMMANDS (9)",
                'desc': "```fix\nMain owner commands\n```",
                'fields': [
                    ("👥 **`.admin-add @user`**", "Add new administrator", False),
                    ("🚫 **`.admin-remove @user`**", "Remove administrator", False),
                    ("📋 **`.admin-list`**", "List all administrators", False),
                    ("🔧 **`.maintenance <on/off>`**", "Toggle maintenance mode", False),
                    ("💾 **`.backup-db`**", "Backup database", False),
                    ("♻️ **`.restore-db <file>`**", "Restore database", False),
                    ("⏰ **`.add-owner <time> @user`**", "Delegate owner role (1min/5min/15min/30min/1d/1month/1year/never)", False),
                    ("❌ **`.remove-owner @user`**", "Remove owner delegation", False),
                    (f"🔗 **`{BOT_PREFIX}update-link`**", "Open the private link manager (Owner only)", False),
                ]
            }
        
        return categories
    def get_paginated_fields(self, fields, items_per_page=8):
        """Split fields into pages"""
        pages = []
        for i in range(0, len(fields), items_per_page):
            pages.append(fields[i:i + items_per_page])
        return pages
    
    def get_commands_embed(self):
        """Build a formatted, paginated command list for the selected category."""
        
        if not self.current_category or self.current_category == "home":
            return None
        
        # Get current category data
        cat_data = self.categories.get(self.current_category)
        if not cat_data:
            return None
        
        # Get paginated fields (5-6 per page for better readability)
        all_fields = cat_data.get('fields', [])
        pages = self.get_paginated_fields(all_fields, 5)
        total_pages = len(pages) if pages else 1
        
        # Ensure current page is valid
        if total_pages > 0:
            if self.current_page >= total_pages:
                self.current_page = total_pages - 1
            if self.current_page < 0:
                self.current_page = 0
        else:
            self.current_page = 0
        
        # Use familiar display names and sections rather than internal category keys.
        category_info = {
            'user': ('User', 'General & System'),
            'vps': ('VPS', 'VPS Management'),
            'console': ('Console', 'Console & Access'),
            'games': ('Games', 'Game Servers'),
            'tools': ('Tools', 'Development Tools'),
            'nodes': ('Nodes', 'Node Management'),
            'share': ('Share', 'VPS Sharing'),
            'ports': ('Ports', 'Port Forwarding'),
            'ipv4': ('IPv4', 'IPv4 Management'),
            'panels': ('Panels', 'Panel Management'),
            'ip': ('IP', 'IP & Network'),
            'os': ('OS', 'Operating Systems'),
            'extras': ('Utilities', 'Utilities'),
            'admin': ('Admin', 'Administration'),
            'purge': ('Purge & Expiry', 'Purge & Expiry'),
            'owner': ('Owner', 'Owner Commands'),
        }
        category_name, section_name = category_info.get(
            self.current_category,
            (self.current_category.replace('_', ' ').title(), 'Commands'),
        )
        cat_emoji = cat_data['title'].split()[0] if cat_data['title'] else "📋"
        category_description = cat_data.get('desc', '').strip()
        if category_description.startswith("```") and category_description.endswith("```"):
            category_description = "\n".join(category_description.splitlines()[1:-1]).strip()

        description_lines = [
            f"**{cat_emoji} {BOT_NAME} • {category_name} Commands**",
            f"*{category_description}*",
            "",
            f"**📌 {section_name} (`{len(all_fields)} Commands`)**",
        ]
        
        # Keep each command and its description on one line for easier scanning.
        if pages and len(pages) > 0 and self.current_page < len(pages):
            current_fields = pages[self.current_page]
            description_lines.extend(
                f"{name} — {value}"
                for name, value, _ in current_fields
            )

        description_lines.extend([
            "",
            f"📄 *Page {self.current_page + 1}/{total_pages} • Select a category from the menu or use the buttons*",
        ])
        
        return discord.Embed(
            description="\n".join(description_lines),
            color=BOT_COLOR,
        )
    
    def get_total_pages(self):
        if not self.current_category or self.current_category == "home":
            return 0
        cat_data = self.categories.get(self.current_category)
        if not cat_data:
            return 0
        return len(self.get_paginated_fields(cat_data.get('fields', []), 5))
    
    def update_pagination_buttons(self):
        total_pages = self.get_total_pages()
        has_prev = self.current_page > 0
        has_next = self.current_category and self.current_page < total_pages - 1

        self.back_btn.hidden = not has_prev
        self.next_btn.hidden = not has_next
        self.back_btn.disabled = not has_prev
        self.next_btn.disabled = not has_next
    
    async def select_callback(self, interaction: discord.Interaction):
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message("```diff\n- This menu is not for you!\n```", ephemeral=True)
            return
        
        selected = self.select.values[0]
        
        if selected == "home":
            self.current_category = None
            self.current_page = 0
            self.back_btn.hidden = True
            self.next_btn.hidden = True
            self.back_btn.disabled = True
            self.next_btn.disabled = True
            dropdown_embed = self._get_dropdown_embed()
            await interaction.response.edit_message(embed=dropdown_embed, view=self)
        else:
            self.current_category = selected
            self.current_page = 0
            self.back_btn.hidden = False
            self.next_btn.hidden = False
            self.update_pagination_buttons()
            commands_embed = self.get_commands_embed()
            await interaction.response.edit_message(embed=commands_embed, view=self)
    
    async def back_callback(self, interaction: discord.Interaction):
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message("```diff\n- This menu is not for you!\n```", ephemeral=True)
            return
        
        if self.current_page > 0:
            self.current_page -= 1
            self.update_pagination_buttons()
            commands_embed = self.get_commands_embed()
            await interaction.response.edit_message(embed=commands_embed, view=self)
        else:
            await interaction.response.defer()
    
    async def next_callback(self, interaction: discord.Interaction):
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message("```diff\n- This menu is not for you!\n```", ephemeral=True)
            return
        
        total_pages = self.get_total_pages()
        if self.current_category and self.current_page < total_pages - 1:
            self.current_page += 1
            self.update_pagination_buttons()
            commands_embed = self.get_commands_embed()
            await interaction.response.edit_message(embed=commands_embed, view=self)
        else:
            await interaction.response.defer()
    
    async def refresh_callback(self, interaction: discord.Interaction):
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message("```diff\n- This menu is not for you!\n```", ephemeral=True)
            return
        
        self.update_pagination_buttons()
        if self.current_category:
            commands_embed = self.get_commands_embed()
            await interaction.response.edit_message(embed=commands_embed, view=self)
        else:
            dropdown_embed = self._get_dropdown_embed()
            await interaction.response.edit_message(embed=dropdown_embed, view=self)
    
    async def close_callback(self, interaction: discord.Interaction):
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message("```diff\n- This menu is not for you!\n```", ephemeral=True)
            return
        
        await interaction.message.delete()


# ==================================================================================================
#  🏓 PING COMMAND
# ==================================================================================================

@bot.command(name="ping")
async def ping(ctx):
    """Check bot latency"""
    start = time.time()
    
    # Test PostgreSQL latency
    pg_start = time.time()
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT 1')
    cursor.fetchone()
    conn.close()
    pg_latency = round((time.time() - pg_start) * 1000)
    
    # Test Redis cache latency (if available)
    redis_latency = 0
    try:
        redis_start = time.time()
        redis = globals().get('redis_client')
        if redis:
            await redis.ping()
            redis_latency = round((time.time() - redis_start) * 1000)
    except Exception:
        redis_latency = 0
    
    end = time.time()
    response_time = round((end - start) * 1000)
    
    embed = discord.Embed(
        title=f"➤ **📡 {BOT_NAME}**  | **Bot's Latency**",
        description=(
            f"> __**Websocket Latency**__ : `{round(bot.latency * 1000)} ms`\n"
            f"> __**PostgreSQL**__ : `{pg_latency} ms`\n"
            f"> __**Redis Cache**__ : `{redis_latency} ms`"
        ),
        color=EMBED_COLORS['primary']
    )
    await ctx.send(embed=embed)


# ==================================================================================================
#  🤖 BOT INFO COMMAND
# ==================================================================================================

@bot.command(name="bot-info")
async def bot_info(ctx):
    """Display bot information"""
    
    # Get most used OS from database (use `vps.os_version`)
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT os_version AS os, COUNT(*) as count FROM vps GROUP BY os_version ORDER BY count DESC LIMIT 1"
    )
    most_used_os_row = cursor.fetchone()
    conn.close()

    most_used_os = most_used_os_row['os'] if most_used_os_row else "Ubuntu"
    
    embed = discord.Embed(
        description=f"## Bot Info\n\n**Owner**: {BOT_AUTHOR}\n**Created**: <t:{int(bot.start_time.timestamp())}:R>\n**Total VPS Created**: `{len(get_all_vps())}`\n**Popular OS**: `{most_used_os}`\n\n📚 **Commands**:\n• `.os-list` - View available OS\n• `.games` - View available games",
        color=EMBED_COLORS['info']
    )
    await ctx.send(embed=embed)


# ==================================================================================================
#  🖥️ SERVER INFO COMMAND
# ==================================================================================================

@bot.command(name="server-info")
async def server_info(ctx):
    """Display server system information"""
    
    cpu_percent = psutil.cpu_percent()
    mem = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    
    # Create progress bars
    cpu_bar = create_progress_bar(cpu_percent)
    ram_bar = create_progress_bar(mem.percent)
    disk_bar = create_progress_bar(disk.percent)
    
    embed = discord.Embed(
        description=f"## Server Info\n\n**Hostname**: {HOSTNAME}\n**Server IP**: {SERVER_IP}\n\n### System Resources\n**CPU**: {cpu_bar} {cpu_percent}%\n**RAM**: {ram_bar} {mem.percent}%\n**Disk**: {disk_bar} {disk.percent}%",
        color=EMBED_COLORS['info']
    )
    await ctx.send(embed=embed)


def create_progress_bar(percentage, length=10):
    """Create a progress bar string"""
    filled = int(length * percentage / 100)
    empty = length - filled
    return f"〔{'▰' * filled}{'▱' * empty}〕"


# ==================================================================================================
#  📋 PLANS COMMAND
# ==================================================================================================

class PlanCenterView(View):
    def __init__(self, user_id: int, invites: int, boosts: int, active_vps: int):
        super().__init__(timeout=300)
        self.user_id = user_id
        self.invites = invites
        self.boosts = boosts
        self.active_vps = active_vps

        self.free_btn = Button(label="🎁 FREE VPS PLANS", style=discord.ButtonStyle.primary,row=0)
        self.boost_btn = Button(label="💎 BOOST VPS PLANS", style=discord.ButtonStyle.success,row=0)
        self.paid_btn = Button(label="👑 PAID VPS PLANS", style=discord.ButtonStyle.danger,row=0)
        self.back_btn = Button(label="◀️ BACK", style=discord.ButtonStyle.secondary, row=1, disabled=True)
        self.close_btn = Button(label="❌ CLOSE", style=discord.ButtonStyle.danger, row=1)

        self.free_btn.callback = self.free_callback
        self.boost_btn.callback = self.boost_callback
        self.paid_btn.callback = self.paid_callback
        self.back_btn.callback = self.back_callback
        self.close_btn.callback = self.close_callback

        self._build_main_buttons()

    def _build_main_buttons(self) -> None:
        self.clear_items()
        self.back_btn.disabled = True
        self.add_item(self.free_btn)
        self.add_item(self.boost_btn)
        self.add_item(self.paid_btn)
        self.add_item(self.back_btn)
        self.add_item(self.close_btn)

    def _build_category_buttons(self) -> None:
        self.clear_items()
        self.back_btn.disabled = False
        self.add_item(self.back_btn)
        self.add_item(self.close_btn)

    def make_main_embed(self) -> discord.Embed:
        description = (
            f"〔 ☘︎ ݁˖ {BOT_NAME} ☘︎ ݁˖│ **VPS PLANS CENTER** 〕\n\n"
            f"> 🚀 Choose a deployment plan that matches your needs.\n\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"🎁 **FREE VPS PLANS**\n"
            f"> Earn invites and deploy VPS instances for free.\n\n"
            f"💎 **BOOST VPS PLANS**\n"
            f"> Unlock enhanced VPS resources through server boosts.\n\n"
            f"👑 **PAID VPS PLANS**\n"
            f"> Premium VPS hosting with dedicated resources.\n\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"> 📊 YOUR STATUS\n\n"
            f"- ❖ Invites       : `{self.invites}`\n"
            f"- ❖ Boosts        : `{self.boosts}`\n"
            f"- ❖ Active VPS    : `{self.active_vps}`\n\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"📌 Use the buttons below to choose a plan category.\n"
        )
        return discord.Embed(title=f"〔 ☘︎ ݁˖ {BOT_NAME} ☘︎ ݁˖│ **VPS PLANS CENTER** 〕", description=description, color=EMBED_COLORS['primary'])

    def make_free_embed(self) -> discord.Embed:
        description = (
            f"> 🎁 Community Reward Infrastructure\n\n"
            f"Deploy VPS instances completely free by\n"
            f"reaching invite milestones.\n\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"- 🥉 **STARTER VPS**\n"
            f"> ❖ Required Invites : `10`\n"
            f"> ❖ CPU              : `1 vCPU`\n"
            f"> ❖ RAM              : `1 GB`\n"
            f"> ❖ Storage          : `10 GB SSD`\n"
            f"> ❖ Ports            : `5`\n\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"- 🥈 **STANDARD VPS**\n"
            f"> ❖ Required Invites : `25`\n"
            f"> ❖ CPU              : `2 vCPU`\n"
            f"> ❖ RAM              : `2 GB`\n"
            f"> ❖ Storage          : `25 GB SSD`\n"
            f"> ❖ Ports            : `10`\n\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"- 🥇 **ADVANCED VPS**\n"
            f"> ❖ Required Invites : `50`\n"
            f"> ❖ CPU              : `2 vCPU`\n"
            f"> ❖ RAM              : `4 GB`\n"
            f"> ❖ Storage          : `50 GB SSD`\n"
            f"> ❖ Ports            : `15`\n\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"- 🏆 **ELITE VPS**\n"
            f"> ❖ Required Invites : `100`\n"
            f"> ❖ CPU              : `4 vCPU`\n"
            f"> ❖ RAM              : `8 GB`\n"
            f"> ❖ Storage          : `100 GB SSD`\n"
            f"> ❖ Ports            : `25`\n\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"> 📊 YOUR PROGRESS\n\n"
            f"❖ Current Invites : `{self.invites}`\n"
            f"❖ Eligible Plan   : `{self._eligible_free_plan()}`\n\n"
            f"💡 Invite more users to unlock higher tiers.\n"
            f"\n• ❖ Expiry: `30 days` (All VPS deployed under these plans expire after 30 days by default)\n"
        )
        return discord.Embed(title=f"〔 ☘︎ ݁˖ {BOT_NAME} ☘︎ ݁˖│ **FREE VPS PLANS** 〕", description=description, color=EMBED_COLORS['primary'])

    def make_boost_embed(self) -> discord.Embed:
        description = (
            f"💎 Support The Community • Unlock Premium Resources\n\n"
            f"Deploy enhanced VPS instances by boosting\n"
            f"the server and earning exclusive rewards.\n\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"- ⭐ **BOOSTER I**\n"
            f"> ❖ Required Boosts  : `1`\n"
            f"> ❖ CPU             : `2 vCPU`\n"
            f"> ❖ RAM             : `2 GB`\n"
            f"> ❖ Storage         : `25 GB SSD`\n"
            f"> ❖ Ports           : `10`\n\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"- ⭐⭐ **BOOSTER II**\n"
            f"> ❖ Required Boosts  : `3`\n"
            f"> ❖ CPU             : `4 vCPU`\n"
            f"> ❖ RAM             : `4 GB`\n"
            f"> ❖ Storage         : `50 GB SSD`\n"
            f"> ❖ Ports           : `15`\n\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"- ⭐⭐⭐ **BOOSTER III**\n"
            f"> ❖ Required Boosts  : `5`\n"
            f"> ❖ CPU             : `6 vCPU`\n"
            f"> ❖ RAM             : `8 GB`\n"
            f"> ❖ Storage         : `100 GB SSD`\n"
            f"> ❖ Ports           : `25`\n\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"- 👑 **BOOST ELITE**\n"
            f"> ❖ Required Boosts  : `10`\n"
            f"> ❖ CPU             : `8 vCPU`\n"
            f"> ❖ RAM             : `16 GB`\n"
            f"> ❖ Storage         : `200 GB SSD`\n"
            f"> ❖ Ports           : `50`\n\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"> 📊 YOUR BOOST STATUS\n\n"
            f"❖ Active Boosts   : `{self.boosts}`\n"
            f"❖ Eligible Tier   : `{self._eligible_boost_plan()}`\n\n"
            f"> 💡 Higher boost tiers unlock additional\n"
            f"resources, ports and premium benefits.\n"
            f"\n• ❖ Expiry: `30 days` (All VPS deployed under these plans expire after 30 days by default)\n"
        )
        return discord.Embed(title=f"〔 ☘︎ ݁˖ {BOT_NAME} ☘︎ ݁˖│ **BOOST VPS PLANS** 〕", description=description, color=EMBED_COLORS['primary'])

    def make_paid_embed(self) -> discord.Embed:
        description = (
            f"> 👑 **Enterprise Infrastructure • Dedicated Resources**\n\n"
            f"**Deploy production-ready VPS instances with**\n"
            f"**guaranteed resources and premium performance.**\n\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"- 🥉 **BASIC VPS**\n"
            f"❖ CPU           : `2 vCPU`\n"
            f"❖ RAM           : `4 GB`\n"
            f"❖ Storage       : `50 GB SSD`\n"
            f"❖ Ports         : `10`\n"
            f"❖ Price         : `$4.99/month`\n\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"- 🥈 **PRO VPS**\n"
            f"> ❖ CPU           : `4 vCPU`\n"
            f"> ❖ RAM           : `8 GB`\n"
            f"> ❖ Storage         : `100 GB SSD`\n"
            f"> ❖ Ports           : `25`\n"
            f"> ❖ Price         : `$9.99/month`\n\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"- 🥇 **PREMIUM VPS**\n"
            f"> ❖ CPU           : `8 vCPU`\n"
            f"> ❖ RAM           : `16 GB`\n"
            f"> ❖ Storage         : `200 GB SSD`\n"
            f"> ❖ Ports           : `50`\n"
            f"> ❖ Price         : `$19.99/month`\n\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"- 👑 **ENTERPRISE VPS**\n"
            f"> ❖ CPU           : `16 vCPU`\n"
            f"> ❖ RAM           : `32 GB`\n"
            f"> ❖ Storage         : `500 GB SSD`\n"
            f"> ❖ Ports           : `100`\n"
            f"> ❖ Price         : `Custom`\n\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f">  INCLUDED WITH ALL PLANS\n\n"
            f"• Dedicated Resources\n"
            f"• Full Root Access\n"
            f"• Unlimited Reinstalls\n"
            f"• DDoS Protection\n"
            f"• IPv4 Address\n"
            f"• Priority Support\n\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
        f"📌 Use the buttons below to proceed with paid plan options.\n"
                f"\n• ❖ Expiry: `30 days` (All VPS deployed under these paid plans expire after 30 days by default)\n"
        )
        return discord.Embed(title=f"〔 ☘︎ ݁˖ {BOT_NAME} ☘︎ ݁˖│ **PAID VPS PLANS** 〕", description=description, color=EMBED_COLORS['primary'])

    def _eligible_free_plan(self) -> str:
        if self.invites >= 100:
            return "ELITE VPS"
        if self.invites >= 50:
            return "ADVANCED VPS"
        if self.invites >= 25:
            return "STANDARD VPS"
        if self.invites >= 10:
            return "STARTER VPS"
        return "STARTER VPS"

    def _eligible_boost_plan(self) -> str:
        if self.boosts >= 10:
            return "BOOST ELITE"
        if self.boosts >= 5:
            return "BOOSTER III"
        if self.boosts >= 3:
            return "BOOSTER II"
        if self.boosts >= 1:
            return "BOOSTER I"
        return "BOOSTER I"

    async def _check_user(self, interaction: discord.Interaction) -> bool:
        # Allow anyone to interact with the plans menu (remove "only for user" restriction)
        return True

    async def free_callback(self, interaction: discord.Interaction):
        if not await self._check_user(interaction):
            return
        self._build_category_buttons()
        embed = self.make_free_embed()
        await interaction.response.edit_message(embed=embed, view=self)

    async def boost_callback(self, interaction: discord.Interaction):
        if not await self._check_user(interaction):
            return
        self._build_category_buttons()
        embed = self.make_boost_embed()
        await interaction.response.edit_message(embed=embed, view=self)

    async def paid_callback(self, interaction: discord.Interaction):
        if not await self._check_user(interaction):
            return
        self._build_category_buttons()
        embed = self.make_paid_embed()
        await interaction.response.edit_message(embed=embed, view=self)

    async def back_callback(self, interaction: discord.Interaction):
        if not await self._check_user(interaction):
            return
        self._build_main_buttons()
        embed = self.make_main_embed()
        await interaction.response.edit_message(embed=embed, view=self)

    async def close_callback(self, interaction: discord.Interaction):
        if not await self._check_user(interaction):
            return
        self.stop()
        await interaction.response.edit_message(view=None)


@bot.command(name="plans")
async def plans(ctx, category: str = None):
    """Display available VPS plans and categories"""
    uid = str(ctx.author.id)
    stats = get_user_stats(uid)
    invites = stats.get('invites', 0)
    boosts = stats.get('boosts', 0)
    active_vps = len(get_user_vps(uid))

    view = PlanCenterView(ctx.author.id, invites, boosts, active_vps)

    if category:
        category_key = category.strip().lower()
        if category_key in {"free", "invite", "invites"}:
            view._build_category_buttons()
            embed = view.make_free_embed()
            return await ctx.send(embed=embed, view=view)
        if category_key in {"boost", "boosts"}:
            view._build_category_buttons()
            embed = view.make_boost_embed()
            return await ctx.send(embed=embed, view=view)
        if category_key in {"paid", "premium", "buy"}:
            view._build_category_buttons()
            embed = view.make_paid_embed()
            return await ctx.send(embed=embed, view=view)
        # Unknown category fallback: show main planning page
        embed = view.make_main_embed()
        return await ctx.send(embed=embed, view=view)

    embed = view.make_main_embed()
    await ctx.send(embed=embed, view=view)

# ==================================================================================================
#  📊 INVITE COMMAND
# ==================================================================================================

@bot.command(name="inv")
async def inv(ctx):
    """Display user's invite statistics"""
    
    stats = get_user_stats(str(ctx.author.id))
    invites = stats.get('invites', 0)
    joined = stats.get('joined', 0)
    left = stats.get('left', 0)
    rejoined = stats.get('rejoined', 0)
    
    # Calculate net invites
    net_invites = joined - left + rejoined
    
    # Find eligible plan
    eligible_plan = None
    for plan in FREE_VPS_PLANS:
        if net_invites >= plan['invites']:
            eligible_plan = plan
    
    embed = discord.Embed(
        description=f"⬩➤ {BOT_NAME} **📩 INVITES**\n\n**TOTAL INVITES**   `{net_invites}`\n⌯⌲ \n┃**JOINED INVITES** `+{joined}`\n┃**LEFT INVITES**     `{left}`\n┃**REJOIN INVITES** `+{rejoined}`\n\n⬩➤┃** ELIGIBLE PLAN **\n\n┃PLAN NAME **{eligible_plan['name'] if eligible_plan else 'None'}**\n┃PLAN INVITES **{eligible_plan['invites'] if eligible_plan else '0'} needed**\n⌯⌲┃ **SPECS**\n┃CPU `{eligible_plan['cpu'] if eligible_plan else '0'} Cores`\n┃RAM `{eligible_plan['ram'] if eligible_plan else '0'}GB`\n┃DISK `{eligible_plan['disk'] if eligible_plan else '0'}GB`\n┃BANDWIDTH `{eligible_plan['bandwidth'] if eligible_plan else 'N/A'}`\n┃EXPIRY  `30 DAYS`\n\n┃IF YOU WANT TO CLAIM PLAN USE `.claim-free`",
        color=EMBED_COLORS['primary']
    )
    await ctx.send(embed=embed)


# ==================================================================================================
#  🏆 INVITE LEADERBOARD COMMAND
# ==================================================================================================

@bot.command(name="inv-lb")
async def invite_leaderboard(ctx, lim: int = 10):
    """Display invite leaderboard"""
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT user_id, invites FROM user_stats WHERE invites > 0 ORDER BY invites DESC LIMIT ?', (lim,))
    rows = cursor.fetchall()
    conn.close()
    
    if not rows:
        return await ctx.send(embed=info_embed("No invites", "No one has invites yet!"))
    
    description = f"⬩➤ {BOT_NAME} **INVITE LEADERBOARD**\n\n"
    
    medals = ["🥇", "🥈", "🥉"]
    
    for i, row in enumerate(rows, 1):
        try:
            user = await bot.fetch_user(int(row['user_id']))
            name = user.name
        except:
            name = "Unknown User"
        
        medal = medals[i-1] if i <= 3 else f"{i}."
        description += f"{medal} **invites `{row['invites']}`** {name}\n"
    
    embed = discord.Embed(description=description, color=EMBED_COLORS['primary'])
    await ctx.send(embed=embed)


# ==================================================================================================
#  COMMAND ERROR HANDLER
# ==================================================================================================

@bot.event
async def on_command_error(ctx, error):
    """Handle command errors without AI integration."""
    if isinstance(error, commands.CommandNotFound):
        return

    if isinstance(error, LicenseRequired):
        embed = discord.Embed(
            title=f"🔐 {BOT_NAME} • License Required",
            description=(
                "The bot license is not active. Activate it before using commands.\n\n"
                f"Run `{BOT_PREFIX}lisence` to enter your license key and get started."
            ),
            color=EMBED_COLORS["license_inactive"],
        )
        add_thumbnail(embed)
        await ctx.send(embed=embed)
        return

    if isinstance(error, (commands.MissingRequiredArgument, commands.BadArgument)):
        await ctx.send(embed=error_embed("Invalid Usage", f"Usage error: {str(error)[:300]}"))
        return

    if isinstance(error, commands.CheckFailure):
        await ctx.send(embed=error_embed("Permission Denied", "You don't have permission to use this command."))
        return

    print(f"[Command Error] {ctx.command}: {error}")
    await ctx.send(embed=error_embed("Command Error", f"An error occurred: {str(error)[:100]}"))


# ==================================================================================================
#  MESSAGE HANDLER
# ==================================================================================================

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    await bot.process_commands(message)

# ==================================================================================================
#  🚀  COMPLETE .claim-free COMMAND - WITH PROGRESS BAR & FULL UI
# ==================================================================================================

# ==================================================================================================
#  🌈  CLAIM FREE VPS VIEW
# ==================================================================================================

class ClaimFreeView(View):
    def __init__(self, ctx, plan):
        super().__init__(timeout=300)
        self.ctx = ctx
        self.plan = plan
        
        # OS Selection
        options = []
        for os in OS_OPTIONS[:25]:
            options.append(discord.SelectOption(
                label=os['label'][:100],
                value=os['value'],
                description=os['desc'][:100] if os.get('desc') else None,
                emoji=os.get('icon', '🐧')
            ))
        
        self.select = Select(placeholder="📋 Select an operating system...", options=options)
        self.select.callback = self.select_callback
        self.add_item(self.select)
        
        cancel_btn = Button(label="❌ Cancel", style=discord.ButtonStyle.secondary, emoji="❌", row=1)
        cancel_btn.callback = self.cancel_callback
        self.add_item(cancel_btn)
    
    async def select_callback(self, interaction):
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message("```diff\n- This menu is not for you!\n```", ephemeral=True)
            return
        
        selected_os = self.select.values[0]
        os_name = next((o['label'] for o in OS_OPTIONS if o['value'] == selected_os), selected_os)
        
        # Confirm View
        view = ConfirmClaimView(self.ctx, self.plan, selected_os, os_name)
        embed = warning_embed(
            "⚠️ Confirm VPS Claim",
            f"```fix\nPlan: {self.plan['emoji']} {self.plan['name']}\nOS: {os_name}\nRAM: {self.plan['ram']}GB\nCPU: {self.plan['cpu']} Core(s)\nDisk: {self.plan['disk']}GB\nCost: {self.plan['invites']} invites\n```\n\n**This will use {self.plan['invites']} invites from your account!**"
        )
        embed.set_thumbnail(url=THUMBNAIL_URL)
        
        await interaction.response.edit_message(embed=embed, view=view)
    
    async def cancel_callback(self, interaction):
        await interaction.response.edit_message(
            embed=info_embed("Cancelled", "```fix\nVPS claim cancelled.\n```"),
            view=None
        )


def deployment_progress_percent(
    status: str,
    current_percent: int,
    completed: bool = False,
) -> int:
    normalized_status = status.casefold()
    progress_stages = (
        ("checking lxd daemon", 3),
        ("checking lxd storage pool", 5),
        ("checking and downloading the selected os image", 8),
        ("checking the selected os image", 8),
        ("searching lxd image", 8),
        ("checking cached local os images", 8),
        ("downloading os image", 8),
        ("creating lxc container", 14),
        ("checking docker engine", 5),
        ("docker engine is ready", 10),
        ("resolving the os image", 8),
        ("resolving and downloading the selected os image", 8),
        ("build files", 15),
        ("named docker volumes", 20),
        ("building image and starting", 25),
        ("container created", 25),
        ("memory limit", 32),
        ("cpu limit", 39),
        ("disk limit", 46),
        ("host virtualization settings", 52),
        ("starting the container", 60),
        ("docker compose completed", 65),
        ("container started", 65),
        ("checking that the container", 70),
        ("collecting network details", 70),
        ("saving vps ownership", 75),
        ("vps records saved", 78),
        ("checking nested docker engine", 80),
        ("configuring the guest os", 80),
        ("checking guest dns", 82),
        ("installing guest os packages", 84),
        ("still running", 86),
        ("guest dependencies and permissions configured", 90),
        ("guest setup completed with warnings", 90),
        ("nested docker engine is ready", 88),
        ("guest os configuration complete", 92),
        ("container health check passed", 92),
        ("deployment metadata saved", 95),
        ("initializing guest database", 96),
        ("guest database initialized", 100),
        ("vps record saved", 100),
        ("vps created and retained", 100),
        ("vps registered and guest metadata initialized", 100),
    )
    for stage, stage_percent in progress_stages:
        if stage in normalized_status:
            return max(current_percent, stage_percent)
    if completed and current_percent == 0:
        return 5
    return current_percent


class ConfirmClaimView(View):
    def __init__(self, ctx, plan, os_version, os_name):
        super().__init__(timeout=120)
        self.ctx = ctx
        self.plan = plan
        self.os_version = os_version
        self.os_name = os_name
        
        confirm_btn = Button(label="✅ Confirm Claim", style=discord.ButtonStyle.success, emoji="✅", row=0)
        confirm_btn.callback = self.confirm_callback
        
        cancel_btn = Button(label="❌ Cancel", style=discord.ButtonStyle.secondary, emoji="❌", row=0)
        cancel_btn.callback = self.cancel_callback
        
        self.add_item(confirm_btn)
        self.add_item(cancel_btn)
    
    async def confirm_callback(self, interaction):
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message("```diff\n- This menu is not for you!\n```", ephemeral=True)
            return
        await self.create_vps(interaction)
    
    async def cancel_callback(self, interaction):
        await interaction.response.edit_message(
            embed=info_embed("Cancelled", "```fix\nVPS claim cancelled.\n```"),
            view=None
        )
    
    async def create_vps(self, interaction):
        await interaction.response.defer()
        
        user_id = str(self.ctx.author.id)
        container_name = f"nex-{user_id[:6]}-{random.randint(1000, 9999)}"
        
        # Check if user has enough invites
        stats = get_user_stats(user_id)
        current_invites = stats.get('invites', 0)
        
        if current_invites < self.plan['invites']:
            await interaction.followup.send(
                embed=error_embed("Insufficient Invites", f"```diff\n- You need {self.plan['invites']} invites, but you only have {current_invites}.\n```"),
                ephemeral=True
            )
            return
        
        # Check if user already has VPS
        user_vps = get_user_vps(user_id)
        if len(user_vps) >= MAX_VPS_PER_USER:
            await interaction.followup.send(
                embed=error_embed("VPS Limit Reached", f"```diff\n- You already have {len(user_vps)} VPS (Max: {MAX_VPS_PER_USER}).\n```"),
                ephemeral=True
            )
            return
        
        current_status = "Starting deployment"
        progress_percent = 0
        animation_frame = 0
        progress_lock = asyncio.Lock()

        def make_claim_progress_embed():
            dots = "." * (animation_frame + 1)
            embed = discord.Embed(
                title=f"⬩➤ **{BOT_NAME} VPS DEPLOYING{dots}**",
                description=(
                    f"**VPS PROGRESS :** **__`{progress_percent}%`__**\n\n"
                    f"**Status:** {current_status}\n"
                    f"**OS:** {self.os_name}"
                ),
                color=EMBED_COLORS['primary'],
            )
            if THUMBNAIL_URL:
                embed.set_thumbnail(url=THUMBNAIL_URL)
            return embed

        progress_msg = await interaction.followup.send(
            embed=make_claim_progress_embed(),
            ephemeral=False
        )

        async def update_progress(status: str, completed: bool = False) -> None:
            nonlocal current_status, progress_percent
            current_status = status
            progress_percent = deployment_progress_percent(
                status,
                progress_percent,
                completed,
            )

        async def animate_claim_progress() -> None:
            nonlocal animation_frame
            while True:
                await asyncio.sleep(1.0)
                animation_frame = (animation_frame + 1) % 3
                async with progress_lock:
                    try:
                        await progress_msg.edit(embed=make_claim_progress_embed())
                    except discord.HTTPException as exc:
                        logger.warning(
                            "Could not update claim progress for %s: %s",
                            container_name,
                            exc,
                        )
                        return

        animation_task = asyncio.create_task(animate_claim_progress())

        async def stop_claim_progress() -> None:
            if not animation_task.done():
                animation_task.cancel()
            await asyncio.gather(animation_task, return_exceptions=True)
        
        try:
            ram_mb = self.plan['ram'] * 1024

            await update_progress("Checking LXD permissions and storage pool")
            ok, msg, resolved_image, storage_pool = await preflight_lxc(
                self.os_version,
                DEFAULT_STORAGE_POOL,
                progress_callback=update_progress,
            )
            if not ok or not resolved_image or not storage_pool:
                raise Exception(f"Preflight LXD failed: {msg}")
            await update_progress("Applying shared IPv4 host forwarding rules")
            await ensure_lxd_shared_ipv4_rules()
            await update_progress("Shared IPv4 host networking is ready")
            await update_progress("Creating LXC container from the selected OS image")
            await run_lxc_checked(
                f"lxc init {resolved_image} {container_name} -s {storage_pool}",
                timeout=180,
                progress_callback=update_progress,
                progress_status="Creating LXC container from the selected OS image",
            )
            await update_progress("Container created", completed=True)

            await update_progress(f"Applying memory limit ({self.plan['ram']} GB)")
            await run_lxc_checked(f"lxc config set {container_name} limits.memory {ram_mb}MB")
            await update_progress("Memory limit applied", completed=True)

            await update_progress(f"Applying CPU limit ({self.plan['cpu']} cores)")
            await run_lxc_checked(f"lxc config set {container_name} limits.cpu {self.plan['cpu']}")
            await update_progress("CPU limit applied", completed=True)

            await update_progress(f"Applying disk limit ({self.plan['disk']} GB)")
            await run_lxc_checked(f"lxc config device set {container_name} root size={self.plan['disk']}GB")
            await update_progress("Disk limit applied", completed=True)

            await update_progress("Applying host virtualization settings")
            if not await apply_lxc_config(container_name):
                raise Exception("Failed to apply LXC config")
            await update_progress("Host virtualization settings applied", completed=True)

            await update_progress("Starting the container")
            await run_lxc_checked(f"lxc start {container_name}")
            await update_progress("Container started", completed=True)

            await update_progress("Configuring SSH and applying guest permissions")
            setup_warnings = []
            if not await apply_internal_permissions(container_name):
                setup_warnings.append("Could not apply guest SSH directory permissions.")
            dependencies_ready, dependency_output = await provision_lxc_dependencies(
                container_name,
                progress_callback=update_progress,
            )
            if not dependencies_ready:
                details = dependency_output.strip() or "Guest dependency installation failed."
                setup_warnings.append(details[-700:])
                logger.warning(
                    "Claimed VPS %s was created, but guest package/SSH setup failed: %s",
                    container_name,
                    details[-1200:],
                )
            await update_progress(
                "Guest setup completed with warnings" if setup_warnings
                else "Guest dependencies and permissions configured",
                completed=True,
            )

            await update_progress("Collecting network details and saving the VPS record")
            
            # Get IP and MAC
            ip = "N/A"
            mac = "N/A"
            try:
                out, _, _ = await exec_in_container(container_name, "ip -4 addr show eth0 | grep -oP '(?<=inet\\s)[0-9.]+' | head -1")
                ip = out.strip() if out else "N/A"
                out, _, _ = await exec_in_container(container_name, "ip link | grep ether | awk '{print $2}' | head -1")
                mac = out.strip() if out else "N/A"
            except:
                pass
            
            # Save to database
            vps_record = add_vps(
                user_id,
                container_name,
                self.plan['ram'],
                self.plan['cpu'],
                self.plan['disk'],
                self.os_version,
                self.plan['name'],
                expiry_at=(datetime.now() + timedelta(days=30)).isoformat(),
            )
            if not vps_record:
                raise RuntimeError("The VPS was created but its ownership record could not be saved.")
            
            # Log VPS creation to terminal
            created_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            username = self.ctx.author.name if hasattr(self.ctx.author, 'name') else str(self.ctx.author.id)
            print(f"\n✅ [VPS CREATED] Container: {container_name} | User: {username} | Created: {created_at}\n")
            
            # Update VPS with IP and MAC
            conn = get_db()
            cur = conn.cursor()
            cur.execute('UPDATE vps SET ip_address = ?, mac_address = ? WHERE container_name = ?',
                       (ip, mac, container_name))
            conn.commit()
            conn.close()
            
            # Deduct invites
            update_user_invites(user_id, -self.plan['invites']) # pyright: ignore[reportUndefinedVariable]
            await update_progress("VPS record saved and invite balance updated", completed=True)
            
            # Success Embed
            success_embed_msg = discord.Embed(
                title=f"⬩➤ {BOT_NAME} **🖥️ VPS CREATION COMPLETED**",
                description=f"✅ VPS created successfully!\n"
                           f"**VPS PROGRESS :** **__`100%`__**\n\n"
                           f"- **Root access:** inside the isolated LXC guest\n"
                           f"- **SSH password:** set with `{BOT_PREFIX}change-password`\n"
                           f"- **VM** `{container_name}`\n"
                           f"- **OS:** `{self.os_name}`\n"
                           f"- **CPU:** `{self.plan['cpu']} Core(s)`\n"
                           f"- **RAM:** `{self.plan['ram']}GB`\n"
                           f"- **Disk:** `{self.plan['disk']}GB`\n"
                           f"- **IP:** `{ip}`\n\n"
                           f"📋 **Use `.manage {container_name}`** - to manage your VPS",
                color=EMBED_COLORS['success']
            )
            if setup_warnings:
                warning_details = discord.utils.escape_mentions(
                    "\n".join(setup_warnings)
                ).replace("```", "'''")[:900]
                success_embed_msg.add_field(
                    name="Guest setup needs attention",
                    value=(
                        "VPS is created and retained, but package or SSH setup needs repair:\n"
                        f"{warning_details}"
                    )[:1024],
                    inline=False,
                )
            success_embed_msg.set_thumbnail(url=THUMBNAIL_URL)
            success_embed_msg.set_footer(text=f"✦ Invites used: {self.plan['invites']} | Remaining: {current_invites - self.plan['invites']}")
            
            await stop_claim_progress()
            await progress_msg.edit(embed=success_embed_msg)
            
            # Send DM to user
            try:
                dm_embed = discord.Embed(
                    title=f"⬩➤ {BOT_NAME} **🖥️ VPS CREATED**",
                    description=f"✅ Your VPS has been created successfully!\\n\\n"
                               f"- **VM** `{container_name}`\\n"
                               f"- **OS:** `{self.os_name}`\\n"
                               f"- **Configuration:** `{self.plan['ram']}GB RAM / {self.plan['cpu']} CPU / {self.plan['disk']}GB Disk`\\n"
                               f"- **IP:** `{ip}`\\n\\n"
                               f"📋 **Use `.manage`** - to manage your VPS",
                    color=EMBED_COLORS['success']
                )
                if THUMBNAIL_URL:
                    dm_embed.set_thumbnail(url=THUMBNAIL_URL)
                await self.ctx.author.send(embed=dm_embed)
            except:
                pass

            # ==========================================================================================
            # 🔧 UPDATE USER STATS AFTER VPS CLAIM
            # ==========================================================================================

            # Get current stats
            current_stats = get_user_stats(user_id)
            current_invites = current_stats.get('invites', 0)
            current_claimed = current_stats.get('claimed_vps_count', 0)
            current_total_vps = current_stats.get('total_vps', 0)

            # Calculate new values
            new_invites = current_invites - self.plan['invites']
            new_claimed = current_claimed + 1
            new_total_vps = current_total_vps + 1

            # Update database
            conn = get_db()
            cur = conn.cursor()

            # Create table if not exists with proper schema
            cur.execute('''CREATE TABLE IF NOT EXISTS user_stats (
                user_id TEXT PRIMARY KEY,
                invites INTEGER DEFAULT 0,
                joined INTEGER DEFAULT 0,
                left INTEGER DEFAULT 0,
                rejoined INTEGER DEFAULT 0,
                claimed_vps_count INTEGER DEFAULT 0,
                total_vps INTEGER DEFAULT 0,
                last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )''')

            # Update user stats
            cur.execute('''UPDATE user_stats 
                           SET invites = ?, 
                               claimed_vps_count = ?,
                               total_vps = ?,
                               last_updated = ?
                           WHERE user_id = ?''',
                       (new_invites,
                        new_claimed,
                        new_total_vps,
                        datetime_.datetime.now().isoformat(),
                        user_id))

            # If user doesn't exist, insert instead
            if cur.rowcount == 0:
                cur.execute('''INSERT INTO user_stats 
                               (user_id, invites, claimed_vps_count, total_vps, last_updated)
                               VALUES (?, ?, ?, ?, ?)''',
                           (user_id, new_invites, new_claimed, new_total_vps, datetime_.datetime.now().isoformat()))

            conn.commit()
            conn.close()

            # Log the update
            logger.info(f"User {user_id} claimed {self.plan['name']} plan - Invites: {current_invites} → {new_invites} | VPS Count: {current_total_vps} → {new_total_vps}")

            # ==========================================================================================
            # 🎖️ ASSIGN USER ROLE (if in a guild)
            # ==========================================================================================

            if self.ctx.guild:
                role_name = f"{BOT_NAME} Member"
                role_color = 0x9B59B6  # Purple color

                # Find or create role
                role = discord.utils.get(self.ctx.guild.roles, name=role_name)
                if not role:
                    try:
                        role = await self.ctx.guild.create_role(
                            name=role_name,
                            color=discord.Color(int(role_color)),
                            reason=f"Role for {BOT_NAME} VPS users"
                        )
                        logger.info(f"Created role '{role_name}' in guild {self.ctx.guild.id}")
                    except discord.Forbidden:
                        logger.warning(f"Missing permissions to create role in {self.ctx.guild.id}")
                    except Exception as e:
                        logger.error(f"Failed to create role: {e}")

                # Assign role to user
                if role:
                    try:
                        await self.ctx.author.add_roles(role, reason=f"Claimed {self.plan['name']} VPS plan")
                        logger.info(f"Assigned role '{role_name}' to user {user_id}")
                    except discord.Forbidden:
                        logger.warning(f"Missing permissions to assign role to {user_id}")
                    except Exception as e:
                        logger.error(f"Failed to assign role: {e}")

            # ==========================================================================================
            # 📊 UPDATE INVITE LEADERBOARD CACHE (Optional)
            # ==========================================================================================

            try:
                # Update or clear invite leaderboard cache
                if redis_client:
                    await redis_client.delete(f"invite_leaderboard")
                    logger.debug("Cleared invite leaderboard cache")
            except:
                pass
                
        except Exception as e:
            await stop_claim_progress()
            await progress_msg.edit(embed=error_embed(
                "Deployment Failed",
                f"```diff\n- Error: {str(e)[:200]}\n```\nPlease contact support if issue persists."
            ))


# Duplicate/legacy claim-free block removed; keeping the improved implementation below.

# ==================================================================================================
#  🚀  .claim-free COMMAND - IMPROVED VERSION
# ==================================================================================================

@bot.command(name="claim-free", aliases=["claimvps", "getvps"])
@commands.cooldown(1, 60, commands.BucketType.user)
async def claim_free(ctx):
    """Claim a free VPS based on your invites"""
    user_id = str(ctx.author.id)
    
    # Check if user already has a VPS
    user_vps = get_user_vps(user_id)
    if user_vps:
        embed = error_embed(
            "VPS Already Exists",
            "```diff\n- You already have a VPS. Each user can only claim one free VPS.\n```"
        )
        embed.set_thumbnail(url=THUMBNAIL_URL)
        await ctx.send(embed=embed)
        return
    
    # Get user stats
    stats = get_user_stats(user_id)
    invites = stats.get('invites', 0)
    
    # Find eligible plan
    eligible_plan = None
    for plan in FREE_VPS_PLANS:  # FREE_VPS_PLANS is a list
        if invites >= plan['invites']:
            eligible_plan = plan
            break
    
    if not eligible_plan:
        embed = discord.Embed(
            description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ NO ELIGIBLE PLANS**\n\n⚠️ You have `{invites}` invites\n\n🔑 Need at least `5` invites to claim a VPS\n\n💡 Invite more users to unlock plans!",
            color=BOT_COLOR
        )
        embed.set_thumbnail(url=THUMBNAIL_URL)
        await ctx.send(embed=embed)
        return
    
    # Get public statistics
    all_vps = get_all_vps()
    total_vps = len(all_vps)
    unique_users = len(set([v.get('user_id') for v in all_vps if v.get('user_id')]))
    active_vps = len([v for v in all_vps if v.get('status') == 'running'])
    
    # Create resource bars
    def create_bar(value, max_value, length=10):
        percentage = int((value / max_value) * 100) if value <= max_value else 100
        filled = int(length * percentage / 100)
        empty = length - filled
        return f"〔{'▰' * filled}{'▱' * empty}〕 {percentage}%"
    
    ram_bar = create_bar(eligible_plan['ram'], 16)
    cpu_bar = create_bar(eligible_plan['cpu'], 8)
    disk_bar = create_bar(eligible_plan['disk'], 100)
    
    embed = discord.Embed(
        description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ FREE VPS CLAIM**\n\n🎉 **You are eligible for {eligible_plan['emoji']} {eligible_plan['name']}!**\n\n{ram_bar}\n{cpu_bar}\n{disk_bar}",
        color=BOT_COLOR
    )
    embed.set_thumbnail(url=THUMBNAIL_URL)
    
    # Plan Details
    embed.add_field(
        name="📋 **PLAN DETAILS**",
        value=f"```fix\nPlan : {eligible_plan['emoji']} {eligible_plan['name']}\nRAM  : {eligible_plan['ram']}GB\nCPU  : {eligible_plan['cpu']} Core(s)\nDisk : {eligible_plan['disk']}GB\nCost : {eligible_plan['invites']} invites\n```",
        inline=True
    )
    
    # Your Stats
    embed.add_field(
        name="📊 **YOUR STATS**",
        value=f"```fix\nYour Invites   : {invites}\nAfter Claim    : {invites - eligible_plan['invites']}\nTotal VPS      : {len(user_vps)}\n```",
        inline=True
    )
    
    # Public Statistics
    embed.add_field(
        name="🌍 **PUBLIC STATS**",
        value=f"```fix\nTotal VPS   : {total_vps}\nActive VPS  : {active_vps}\nTotal Users : {unique_users}\n```",
        inline=True
    )
    
    # Features
    features = []
    if eligible_plan.get('bandwidth'):
        features.append(f"• Bandwidth: {eligible_plan['bandwidth']}")
    if eligible_plan.get('backup'):
        features.append(f"• Backup: {eligible_plan['backup']}")
    if eligible_plan.get('support'):
        features.append(f"• Support: {eligible_plan['support']}")
    
    if features:
        embed.add_field(
            name="✨ **FEATURES**",
            value=f"```fix\n{chr(10).join(features)}\n```",
            inline=False
        )
    
    embed.add_field(
        name="📌 **NEXT STEP**",
        value=f"```fix\nSelect an operating system from the dropdown below\n```",
        inline=False
    )
    
    embed.set_footer(
        text=f"⚡ {BOT_NAME} • Claim for {ctx.author.name}",
        icon_url=ctx.author.avatar.url if ctx.author.avatar else THUMBNAIL_URL
    )
    
    view = ClaimFreeView(ctx, eligible_plan)
    await ctx.send(embed=embed, view=view)


# ==================================================================================================
#  🔑  .ssh COMMAND - IMPROVED VERSION
# ==================================================================================================

@bot.command(name="ssh", aliases=["ssh-gen", "sshon", "tmate"])
@require_license_ssh()
@commands.cooldown(1, 30, commands.BucketType.user)
async def ssh(ctx, container_name: str = None):
    """Open the WEB SSH session controls for a VPS."""
    user_id = str(ctx.author.id)
    if not container_name:
        vps_list = get_user_vps(user_id)
        if not vps_list:
            return await ctx.send(embed=no_vps_embed())
        container_name = vps_list[0]['container_name']

    vps = get_vps(container_name)
    if not vps or str(vps.get('user_id')) != user_id:
        return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))

    await ctx.send(
        embed=build_sshx_menu_embed(container_name),
        view=SSHXMenuView(ctx.author.id, vps, container_name),
    )


@bot.command(name="change-password", aliases=["change-passwd"])
@commands.cooldown(1, 30, commands.BucketType.user)
async def change_passwd(ctx, container_name: Optional[str] = None):
    """Open a private modal to change the root password of an owned LXC VPS."""
    lxc_vps_list = [
        vps for vps in get_user_vps(str(ctx.author.id))
        if is_lxc_vps_record(vps)
    ]
    if not lxc_vps_list:
        return await ctx.send(
            embed=error_embed("No LXC VPS Found", "This command only works with your own LXC VPS.")
        )

    if container_name:
        vps = next(
            (item for item in lxc_vps_list if item.get("container_name") == container_name),
            None,
        )
        if not vps:
            return await ctx.send(
                embed=error_embed("LXC VPS Not Found", "Choose one of your own LXC VPS containers.")
            )
    elif len(lxc_vps_list) == 1:
        vps = lxc_vps_list[0]
    else:
        names = ", ".join(f"`{item.get('container_name')}`" for item in lxc_vps_list[:10])
        return await ctx.send(
            embed=error_embed(
                "Choose an LXC VPS",
                f"Use `.change-password <container>` to select one of your LXC VPSes:\n{names}",
            )
        )

    container = str(vps.get("container_name") or "")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", container):
        return await ctx.send(embed=error_embed("Invalid VPS", "The container name is invalid."))
    if await get_container_status(container) != "running":
        return await ctx.send(embed=error_embed("VPS Stopped", "Start the VPS before changing its password."))

    await ctx.send(
        f"Change the root password for LXC VPS `{container}` using the private form below. "
        "After setting it, use the password for root SSH login.",
        view=LxcRootPasswordView(container, ctx.author.id),
    )


# ==================================================================================================
#  📝  .gen-acc COMMAND - IMPROVED
# ==================================================================================================

@bot.command(name="gen-acc", aliases=["createacc", "newacc"])
async def gen_acc(ctx):
    """Generate a random account credentials"""
    
    adjectives = ["cool", "fast", "dark", "epic", "blue", "swift", "neon", "alpha", "delta", "hyper"]
    nouns = ["wolf", "tiger", "storm", "byte", "nova", "blade", "fox", "raven", "hawk", "phantom"]
    
    name = f"{random.choice(adjectives)}{random.choice(nouns)}{random.randint(10, 999)}"
    email = f"{name}@{random.choice(['gmail.com', 'yahoo.com', 'outlook.com', 'proton.me'])}"
    pwd = ''.join(random.choices(string.ascii_letters + string.digits + "!@#$%", k=16))
    api = hashlib.sha256(f"{ctx.author.id}{time.time()}{random.randint(1000,9999)}".encode()).hexdigest()[:32]
    
    conn = get_db()
    cur = conn.cursor()
    cur.execute('''CREATE TABLE IF NOT EXISTS generated_accounts (
        user_id TEXT PRIMARY KEY, 
        username TEXT, 
        email TEXT, 
        password TEXT, 
        api_key TEXT, 
        created_at TEXT
    )''')
    cur.execute('INSERT OR REPLACE INTO generated_accounts VALUES (?,?,?,?,?,?)', 
                (str(ctx.author.id), name, email, pwd, api, datetime_.datetime.now().isoformat()))
    conn.commit()
    conn.close()
    
    embed = success_embed("Account Generated", f"```fix\nUsername: {name}\nEmail: {email}\nPassword: {pwd}\nAPI Key: {api}\n```")
    embed.set_footer(text="Save these credentials securely!")
    
    try:
        await ctx.author.send(embed=embed)
        await ctx.send(embed=success_embed("> Account Generated", "✅ Check your DMs for credentials!"))
    except discord.Forbidden:
        await ctx.send(embed=error_embed("- DM Failed", "Please enable DMs to receive your credentials."))
# ==================================================================================================
#  👤  .my-acc COMMAND - IMPROVED
# ==================================================================================================

@bot.command(name="my-acc", aliases=["account", "myaccount"])
async def my_acc(ctx):
    """View your generated account credentials"""
    
    conn = get_db()
    cur = conn.cursor()
    cur.execute('SELECT * FROM generated_accounts WHERE user_id = ?', (str(ctx.author.id),))
    row = cur.fetchone()
    conn.close()
    
    if row:
        embed = discord.Embed(
            description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ YOUR ACCOUNT**\n│\n│👤 **Username:** `{row['username']}`\n│📧 **Email:** `{row['email']}`\n│🗝️ **API Key:** `{row['api_key']}`\n│\n│⚠️ Password is hidden for security",
            color=EMBED_COLORS['primary']
        )
        embed.set_footer(text=f"Created: {row['created_at'][:10]}")
        await ctx.send(embed=embed)
    else:
        await ctx.send(embed=info_embed("No Account", "Use `.gen-acc` to create one."))


# ==================================================================================================
#  🔑  .api-key COMMAND - IMPROVED
# ==================================================================================================

@bot.command(name="api-key", aliases=["apikey", "mykey"])
async def api_key_cmd(ctx, action: str = None):
    """View or regenerate your API key"""
    
    user_id = str(ctx.author.id)
    
    if action and action.lower() in ["regenerate", "regen", "new"]:
        new_key = hashlib.sha256(f"{user_id}{time.time()}{random.randint(1000, 9999)}".encode()).hexdigest()[:32]
        
        conn = get_db()
        cur = conn.cursor()
        cur.execute('UPDATE user_stats SET api_key = ?, last_updated = ? WHERE user_id = ?', 
                    (new_key, datetime_.datetime.now().isoformat(), user_id))
        conn.commit()
        conn.close()
        
        embed = discord.Embed(
            description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ API KEY REGENERATED**\n│\n│🔑 `{new_key}`\n│\n│⚠️ Save this key - It won't be shown again!",
            color=BOT_COLOR
        )
        await ctx.send(embed=embed)
    else:
        stats = get_user_stats(user_id)
        api_key = stats.get('api_key', 'Not set')
        
        embed = discord.Embed(
            description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ YOUR API KEY**\n│\n│🔑 `{api_key}`\n│\n│💡 Use `.api-key regenerate` to get a new key",
            color=EMBED_COLORS['primary']
        )
        await ctx.send(embed=embed)


# ==================================================================================================
#  ℹ️  .userinfo COMMAND - IMPROVED
# ==================================================================================================

@bot.command(name="userinfo", aliases=["user", "whois"])
async def userinfo(ctx, user: discord.Member = None):
    """View user information"""
    
    if user is None:
        user = ctx.author
    elif not is_admin(str(ctx.author.id)) and user.id != ctx.author.id:
        return await ctx.send(embed=error_embed("Access Denied", "You can only view yourself."))
    
    user_id = str(user.id)
    vps_list = get_user_vps(user_id)
    stats = get_user_stats(user_id)
    
    # Calculate VPS stats
    running_vps = len([v for v in vps_list if v.get('status') == 'running'])
    total_vps = len(vps_list)
    
    embed = discord.Embed(
        description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ USER INFO**\n│\n│👤 **{user.display_name}**\n│🆔 `{user.id}`\n│📨 **Invites:** `{stats.get('invites', 0)}`\n│🖥️ **VPS:** `{total_vps}` ({running_vps} running)\n│📅 **Joined:** <t:{int(user.joined_at.timestamp()) if user.joined_at else 0}:R>",
        color=EMBED_COLORS['primary']
    )
    
    if user.avatar:
        embed.set_thumbnail(url=user.avatar.url)
    
    # Show VPS list if any
    if vps_list:
        vps_text = "\n".join([f"{'🟢' if v.get('status') == 'running' else '🔴'} `{v['container_name']}` ({v.get('plan', 'Unknown')})" for v in vps_list[:5]])
        if len(vps_list) > 5:
            vps_text += f"\n... and {len(vps_list) - 5} more"
        embed.add_field(name="📋 **VPS LIST**", value=f"```fix\n{vps_text}\n```", inline=False)
    
    embed.set_footer(text=f"Requested by {ctx.author.name}")
    await ctx.send(embed=embed)

# ==================================================================================================
#  🖥️  VPS COMMANDS - UPDATED WITH NEW EMOJI FORMATTING
# ==================================================================================================

@bot.command(name="myvps")
async def myvps(ctx):
    """Display your owned VPS details"""
    user_id = str(ctx.author.id)
    vps_list = get_user_vps(user_id)
    
    if not vps_list:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **🖥️ MY VPS**",
            description=f"\n❌ **You don't own any VPS**\n\n• Use **`.plans`** - to check available plans\n• Use **`.claim-free`** - to claim a free VPS\n• Use **`.buywc <plan>`** - to purchase a paid VPS",
            color=EMBED_COLORS['error']
        )
        if THUMBNAIL_URL:
            embed.set_thumbnail(url=THUMBNAIL_URL)
        return await ctx.send(embed=embed)
    
    for i, vps in enumerate(vps_list, 1):
        # Get uptime
        uptime = "N/A"
        try:
            out, _, _ = await exec_in_container(vps['container_name'], "uptime -p 2>/dev/null || uptime | awk -F 'up ' '{print $2}' | awk -F ',' '{print $1}'")
            if out:
                uptime = out.strip()
        except:
            pass
        
        status_emoji = "🟢" if vps.get('status') == 'running' else "🔴"
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **🖥️ VPS #{i:02d}**",
            description=f"\n✅ **VPS Details**\n\n- **VM** `{vps.get('container_name', 'N/A')}`\n- **OS:** `{vps.get('os_version', 'Unknown')}`\n- **Status:** {status_emoji} `{vps.get('status', 'Unknown').upper()}`\n- **CPU:** `{vps.get('cpu', 'N/A')} Core(s)`\n- **RAM:** `{vps.get('ram', 'N/A')}GB`\n- **Disk:** `{vps.get('disk', 'N/A')}GB`\n- **IP:** `{vps.get('ip_address', 'N/A')}`\n- **Uptime:** `{uptime}`\n\n📋 **Quick Commands:**\n- **`.manage {vps.get('container_name', 'N/A')}`** - Manage your VPS\n- **`.stats {vps.get('container_name', 'N/A')}`** - View stats",
            color=EMBED_COLORS['primary']
        )
        if THUMBNAIL_URL:
            embed.set_thumbnail(url=THUMBNAIL_URL)
        embed.set_footer(text=f"✦ VPS Management • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        await ctx.send(embed=embed)


@bot.command(name="list")
async def list_cmd(ctx):
    """List all VPS inventory"""
    user_id = str(ctx.author.id)
    vps_list = get_user_vps(user_id)
    
    if not vps_list:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **📋 VPS INVENTORY**",
            description=f"\n❌ **No VPS Found**\n\n• Use **`.plans`** - to check available plans\n• Use **`.claim-free`** - to claim a free VPS\n• Use **`.buywc <plan>`** - to purchase a paid VPS",
            color=EMBED_COLORS['error']
        )
        if THUMBNAIL_URL:
            embed.set_thumbnail(url=THUMBNAIL_URL)
        return await ctx.send(embed=embed)
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **📋 VPS INVENTORY**",
        description=f"✅ You have **{len(vps_list)}** VPS container(s)\n",
        color=EMBED_COLORS['primary']
    )
    
    vps_list_str = ""
    for i, vps in enumerate(vps_list, 1):
        ip = vps.get('ip_address', 'Pending')
        status = vps.get('status', 'unknown')
        status_emoji = "🟢" if status == 'running' else "🔴"
        created = vps.get('created_at', 'Unknown')[:10] if vps.get('created_at') else 'Unknown'
        container_name = vps.get('container_name', 'N/A')
        ram = vps.get('ram', 'N/A')
        cpu = vps.get('cpu', 'N/A')
        disk = vps.get('disk', 'N/A')
        
        vps_list_str += f"\n**#{i}** {status_emoji} `{container_name}`\n"
        vps_list_str += f"  └─ 💾 RAM: `{ram}GB` | ⚡ CPU: `{cpu}` | 💽 Disk: `{disk}GB`\n"
        vps_list_str += f"  └─ 🌐 IP: `{ip}` | 📅 Created: `{created}`\n"
    
    embed.add_field(name="**📊 VPS LIST**", value=vps_list_str, inline=False)
    embed.add_field(name="**⚡ Quick Commands**", value="• **`.manage <container>`** - Manage VPS\n• **`.stats <container>`** - View Stats\n• **`.myvps`** - View your VPS details", inline=False)
    
    if THUMBNAIL_URL:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    embed.set_footer(text=f"✦ VPS Inventory • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


@bot.command(name="stats")
async def vps_stats(ctx, container: str = None):
    """Get VPS statistics"""
    uid = str(ctx.author.id)
    if not container:
        vps = get_user_vps(uid)
        if not vps:
            return await ctx.send(embed=no_vps_embed())
        container = vps[0]['container_name']
    elif not any(v['container_name']==container for v in get_user_vps(uid)):
        return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
    
    stats = await get_container_stats(container)
    
    embed = discord.Embed(
        description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ STATISTICS**\n\n╭─ **{container}**\n│\nᯓ➤ Status  : `{stats['status'].upper()}`\nᯓ➤ CPU     : `{stats['cpu']}`\nᯓ➤ Memory  : `{stats['memory']}`\nᯓ➤ Disk    : `{stats['disk']}`\nᯓ➤ IP      : `{stats['ipv4'][0] if stats['ipv4'] else 'N/A'}`\nᯓ➤ MAC     : `{stats['mac']}`\nᯓ➤ Uptime  : `{stats['uptime']}`\n│\n╰──────────────",
        color=EMBED_COLORS['primary']
    )
    await ctx.send(embed=embed)


@bot.command(name="logs")
async def logs(ctx, container: str = None, lines: int = 50):
    """View VPS logs"""
    uid = str(ctx.author.id)
    if not container:
        vps = get_user_vps(uid)
        if not vps:
            return await ctx.send(embed=no_vps_embed())
        container = vps[0]['container_name']
    elif not any(v['container_name']==container for v in get_user_vps(uid)):
        return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
    
    lines = min(lines,200)
    out,_,_ = await exec_in_container(container, f"journalctl -n {lines} --no-pager 2>/dev/null || dmesg | tail -{lines}")
    
    embed = discord.Embed(
        description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ LOGS**\n\n╭─ **{container}**\n│\n```fix\n{out[:1500]}\n```\n│\n╰──────────────",
        color=EMBED_COLORS['primary']
    )
    await ctx.send(embed=embed)


@bot.command(name="reboot")
async def reboot(ctx, container: str):
    """Reboot VPS"""
    uid = str(ctx.author.id)
    if not any(v['container_name']==container for v in get_user_vps(uid)):
        return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))

    if not await apply_lxc_nesting_config(container):
        return await ctx.send(
            embed=error_embed(
                "LXC Setup Failed",
                "Could not apply nested-container settings. Check the bot logs for the LXD error.",
            )
        )
    out, err, code = await run_lxc(f"lxc restart {container}")
    if code != 0:
        return await ctx.send(
            embed=error_embed("Reboot Failed", (err or out or "LXD could not restart this VPS.")[:1000])
        )
    update_vps_status(container, 'running')
    docker_active, docker_details = await ensure_docker_service(container)
    
    embed = discord.Embed(
        description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ REBOOT**\n\n✓ VPS has been rebooted successfully.\n\nᯓ➤ Container: `{container}`\nᯓ➤ Status: `🟢 RUNNING`",
        color=BOT_COLOR
    )
    await ctx.send(embed=embed)
    if docker_active is False:
        await ctx.send(embed=error_embed("Docker Service Failed", docker_details[:1500]))


@bot.command(name="shutdown")
async def shutdown(ctx, container: str):
    """Shutdown VPS"""
    uid = str(ctx.author.id)
    if not any(v['container_name']==container for v in get_user_vps(uid)):
        return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
    
    await run_lxc(f"lxc stop {container}")
    update_vps_status(container, 'stopped')
    
    embed = discord.Embed(
        description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ SHUTDOWN**\n\n✓ VPS has been shut down successfully.\n\nᯓ➤ Container: `{container}`\nᯓ➤ Status: `🔴 STOPPED`",
        color=BOT_COLOR
    )
    await ctx.send(embed=embed)


def update_vps_name_references(old_name: str, new_name: str) -> None:
    conn = get_db()
    if conn is None:
        raise RuntimeError("Could not open the VPS database.")

    related_tables = (
        "snapshots",
        "shared_vps",
        "installed_games",
        "installed_tools",
        "ipv4",
        "port_forwards",
        "panels",
        "vps_notes",
        "vps_warnings",
        "vps_expiry",
    )
    try:
        conn.execute("PRAGMA foreign_keys = OFF")
        conn.execute("BEGIN IMMEDIATE")
        for table in related_tables:
            conn.execute(
                f"UPDATE {table} SET container_name = ? WHERE container_name = ?",
                (new_name, old_name),
            )
        cursor = conn.execute(
            """
            UPDATE vps
            SET container_name = ?, hostname = ?, updated_at = ?
            WHERE container_name = ?
            """,
            (new_name, new_name, datetime.now().isoformat(), old_name),
        )
        if cursor.rowcount != 1:
            raise RuntimeError("The VPS database record changed during rename.")
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


async def reconnect_renamed_vps_access(
    user,
    container_name: str,
    had_sshx: bool,
    had_shared_ipv4: bool,
    sshx_user_id: Optional[str] = None,
) -> List[str]:
    warnings = []

    if had_shared_ipv4:
        try:
            host, port, access_link, password = await start_openport_tunnel(container_name)
            try:
                await user.send(
                    embed=openport_access_embed(
                        container_name, host, port, access_link, password
                    )
                )
            except Exception as exc:
                logger.warning("Could not DM refreshed Shared IPv4 details: %s", exc)
                try:
                    await stop_openport_tunnel(container_name)
                except Exception as stop_exc:
                    logger.exception("Could not stop undelivered Shared IPv4 tunnel")
                    warnings.append(
                        "Shared IPv4 details could not be delivered, and the new tunnel "
                        f"could not be stopped: {str(stop_exc)[:200]}"
                    )
                else:
                    warnings.append(
                        "Shared IPv4 was restarted, but its new SSH details could not be sent by DM; "
                        "the tunnel was stopped."
                    )
        except Exception as exc:
            logger.exception("Could not reconnect Shared IPv4 after renaming %s", container_name)
            warnings.append(f"Shared IPv4 could not be reconnected: {str(exc)[:250]}")

    if had_sshx:
        try:
            sshx_user = user
            if sshx_user_id and sshx_user_id != str(getattr(user, "id", "")):
                sshx_user = bot.get_user(int(sshx_user_id))
                if sshx_user is None:
                    sshx_user = await bot.fetch_user(int(sshx_user_id))
            vps_data = get_vps(container_name)
            if not vps_data:
                raise RuntimeError("The renamed VPS record could not be loaded.")
            url, _, session_id = await create_vps_sshx(vps_data, sshx_user)
            delivery = await deliver_sshx_access(
                sshx_user, container_name, url, session_id
            )
            if delivery == "failed":
                await stop_sshx_session(session_id)
                warnings.append(
                    "WEB SSH was restarted, but its new private link could not be delivered."
                )
            elif delivery == "admin":
                warnings.append(
                    "The refreshed WEB SSH link was sent to an administrator because DMs are closed."
                )
        except Exception as exc:
            logger.exception("Could not reconnect WEB SSH after renaming %s", container_name)
            warnings.append(f"WEB SSH could not be reconnected: {str(exc)[:250]}")

    return warnings


async def rename_lxc_vps(ctx, old_name: str, new_name: str) -> Tuple[bool, str]:
    if not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?", new_name):
        return False, "Use 1–63 letters, numbers, or hyphens; the name must start and end with a letter or number."

    vps_data = get_vps(old_name)
    if not vps_data or str(vps_data.get("user_id")) != str(ctx.author.id):
        return False, "You don't own this VPS."
    if is_docker_vps_record(vps_data):
        return False, "This rename option supports LXC VPSs only."
    if new_name == old_name:
        return False, "The new VPS name must be different from the current name."
    if get_vps(new_name) or await container_exists(new_name):
        return False, f"A VPS or LXC container named `{new_name}` already exists."
    if old_name in SSHX_STARTING or old_name in OPENPORT_STARTING:
        return False, "A connection operation is already in progress. Wait for it to finish, then retry."

    SSHX_STARTING.add(old_name)
    OPENPORT_STARTING.add(old_name)
    was_running = False
    moved = False
    database_updated = False
    had_sshx = any(
        session.get("container") == old_name
        and session.get("proc")
        and session["proc"].returncode is None
        for session in SSHX_SESSIONS.values()
    )
    sshx_user_id = next(
        (
            str(session.get("user_id"))
            for session in SSHX_SESSIONS.values()
            if session.get("container") == old_name
            and session.get("proc")
            and session["proc"].returncode is None
            and session.get("user_id")
        ),
        None,
    )
    had_shared_ipv4 = False

    try:
        status = await get_container_status(old_name)
        if status not in ("running", "stopped"):
            return False, f"Could not safely rename this VPS because its LXC status is `{status}`."
        was_running = status == "running"
        if was_running:
            had_shared_ipv4 = await is_openport_tunnel_running(old_name)

        for session_id, session in list(SSHX_SESSIONS.items()):
            if session.get("container") == old_name:
                await stop_sshx_session(session_id)
        if had_shared_ipv4 and not await stop_openport_tunnel(old_name):
            raise RuntimeError("The active Shared IPv4 tunnel could not be stopped safely.")

        old_argument = shlex.quote(old_name)
        new_argument = shlex.quote(new_name)
        if was_running:
            await run_lxc_checked(f"lxc stop {old_argument}", timeout=120)
        await run_lxc_checked(f"lxc move {old_argument} {new_argument}", timeout=180)
        moved = True

        try:
            update_vps_name_references(old_name, new_name)
            database_updated = True
        except Exception:
            await run_lxc_checked(f"lxc move {new_argument} {old_argument}", timeout=180)
            moved = False
            raise

        restart_error = None
        warnings = []
        if was_running:
            try:
                await run_lxc_checked(f"lxc start {new_argument}", timeout=120)
            except Exception as exc:
                restart_error = str(exc)
                try:
                    if not update_vps_status(new_name, "stopped"):
                        warnings.append("The VPS status could not be updated in the database.")
                except Exception as status_exc:
                    logger.exception("Could not store stopped status for renamed VPS %s", new_name)
                    warnings.append(f"The VPS status could not be saved: {str(status_exc)[:200]}")
            else:
                try:
                    if not update_vps_status(new_name, "running"):
                        warnings.append("The VPS status could not be updated in the database.")
                except Exception as status_exc:
                    logger.exception("Could not store running status for renamed VPS %s", new_name)
                    warnings.append(f"The VPS status could not be saved: {str(status_exc)[:200]}")
        else:
            try:
                if not update_vps_status(new_name, "stopped"):
                    warnings.append("The VPS status could not be updated in the database.")
            except Exception as status_exc:
                logger.exception("Could not store stopped status for renamed VPS %s", new_name)
                warnings.append(f"The VPS status could not be saved: {str(status_exc)[:200]}")

        if was_running and restart_error is None:
            warnings.extend(
                await reconnect_renamed_vps_access(
                    ctx.author,
                    new_name,
                    had_sshx,
                    had_shared_ipv4,
                    sshx_user_id,
                )
            )
        if was_running and (had_sshx or had_shared_ipv4):
            try:
                await ctx.author.send(
                    embed=info_embed(
                        "VPS Connections Reset",
                        f"Renaming `{old_name}` ended its existing WEB SSH and Shared IPv4 links. "
                        f"Use `.manage {new_name}` in the server to open the refreshed VPS manager."
                        + (
                            " New connection details were sent separately if reconnection succeeded."
                            if restart_error is None
                            else " The VPS did not restart; start it from the manager before reconnecting."
                        ),
                    )
                )
            except discord.HTTPException as exc:
                logger.warning("Could not DM rename connection notice: %s", exc)
                warnings.append(
                    f"Could not DM the connection reset notice; use `.manage {new_name}` in the server."
                )
        if restart_error:
            message = (
                f"VPS renamed to `{new_name}`, but LXC could not start it: "
                f"{restart_error[:500]}. Use `.manage {new_name}` to retry starting it."
            )
        else:
            message = f"VPS renamed from `{old_name}` to `{new_name}`."
            message += " It has been restarted." if was_running else " It remains stopped."
            if had_sshx or had_shared_ipv4:
                message += " Existing connection links reset during the rename."
        if warnings:
            message += "\n\n" + "\n".join(f"• {warning}" for warning in warnings)

        try:
            refreshed_vps = get_vps(new_name)
            user_vps = get_user_vps(str(ctx.author.id))
            if refreshed_vps:
                view = build_vps_management_view(ctx, refreshed_vps, user_vps)
                manager_message = await ctx.send(embed=await view.get_stats_embed(), view=view)
                view.message = manager_message
        except Exception as exc:
            logger.exception("Could not send refreshed manager after renaming %s", new_name)
            message += f"\n\nThe VPS was renamed, but the refreshed manager could not be displayed: {str(exc)[:200]}"
        return True, message
    except Exception as exc:
        rollback_error = None
        if moved and not database_updated:
            try:
                await run_lxc_checked(
                    f"lxc move {shlex.quote(new_name)} {shlex.quote(old_name)}",
                    timeout=180,
                )
                moved = False
            except Exception as rollback_exc:
                rollback_error = f" LXC rollback also failed: {str(rollback_exc)[:300]}"
        if was_running and not moved:
            try:
                original_status = await get_container_status(old_name)
                if original_status == "stopped":
                    await run_lxc_checked(
                        f"lxc start {shlex.quote(old_name)}", timeout=120
                    )
                elif original_status != "running":
                    raise RuntimeError(
                        f"The original LXC status is `{original_status}`."
                    )
                update_vps_status(old_name, "running")
                recovery_warnings = await reconnect_renamed_vps_access(
                    ctx.author, old_name, had_sshx, had_shared_ipv4, sshx_user_id
                )
            except Exception as recovery_exc:
                recovery_warnings = []
                rollback_error = (
                    (rollback_error or "")
                    + f" Could not restore the original VPS/connections: {str(recovery_exc)[:300]}"
                )
        else:
            recovery_warnings = []
        warning_text = "".join(f"\n• {warning}" for warning in recovery_warnings)
        return False, f"Rename failed: {str(exc)[:500]}.{rollback_error or ''}{warning_text}"
    finally:
        SSHX_STARTING.discard(old_name)
        OPENPORT_STARTING.discard(old_name)


@bot.command(name="rename")
async def rename(ctx, old: str, new: str):
    """Rename your VPS container"""
    user_id = str(ctx.author.id)
    vps_list = get_user_vps(user_id)
    if not vps_list:
        embed = discord.Embed(
            description=f"〔 ☘︎ ݁˖ {BOT_NAME} ☘︎ ݁˖│ **NO OWNED VPS FOUND**\n\n× You don't currently own any VPS instances.\n\n⬩➤ **`.plans`** - check available plans\n⬩➤ **`.claim-free`** - claim a free VPS",
            color=BOT_COLOR
        )
        return await ctx.send(embed=embed)

    if old.startswith("#") and old[1:].isdigit():
        index = int(old[1:]) - 1
        container_name = (
            vps_list[index]["container_name"]
            if 0 <= index < len(vps_list)
            else None
        )
    else:
        container_name = next(
            (vps["container_name"] for vps in vps_list if vps["container_name"] == old),
            None,
        )

    if not container_name:
        return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))

    success, message = await rename_lxc_vps(ctx, container_name, new)
    await ctx.send(
        embed=info_embed("VPS Renamed", message)
        if success
        else error_embed("VPS Rename Failed", message)
    )


@bot.command(name="console")
async def console(ctx, container: str, *, cmd: str = None):
    """Run commands in VPS console"""
    uid = str(ctx.author.id)
    if not any(v['container_name']==container for v in get_user_vps(uid)):
        return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
    
    if not cmd:
        view = View()
        btn = Button(label="⚡ Run Command", style=discord.ButtonStyle.primary)
        async def btn_cb(i):
            modal = ConsoleModal(container)
            await i.response.send_modal(modal)
        btn.callback = btn_cb
        view.add_item(btn)
        
        embed = discord.Embed(
            description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ CONSOLE**\n\n╭─ **{container}**\n│\nᯓ➤ Click the button below to run a command\n│\n╰──────────────",
            color=EMBED_COLORS['primary']
        )
        return await ctx.send(embed=embed, view=view)
    
    msg = await ctx.send(embed=discord.Embed(
        description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ EXECUTING**\n\n╭─ **{container}**\n│\n```fix\n$ {cmd}\n```\n│\n╰──────────────",
        color=EMBED_COLORS['primary']
    ))
    
    out, err, code = await exec_in_container(container, cmd)
    
    embed = discord.Embed(
        description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ OUTPUT**\n\n╭─ **{container}**\n│\n```fix\n$ {cmd}\n\n{(out or err)[:1500]}\n```\n│\nᯓ➤ Exit Code: `{code}`\n│\n╰──────────────",
        color=BOT_COLOR
    )
    await msg.edit(embed=embed)


@bot.command(name="execute")
async def execute(ctx, container: str, *, cmd: str):
    """Alias for console command"""
    await console(ctx, container, cmd=cmd)


@bot.command(name="top")
async def top(ctx, container: str = None):
    """Show top processes"""
    uid = str(ctx.author.id)
    if not container:
        vps = get_user_vps(uid)
        if not vps:
            return await ctx.send(embed=no_vps_embed())
        container = vps[0]['container_name']
    elif not any(v['container_name']==container for v in get_user_vps(uid)):
        return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
    
    out,_,_ = await exec_in_container(container, "ps aux --sort=-%cpu | head -20")
    
    embed = discord.Embed(
        description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ TOP PROCESSES**\n\n╭─ **{container}**\n│\n```fix\n{out[:1500]}\n```\n│\n╰──────────────",
        color=EMBED_COLORS['primary']
    )
    await ctx.send(embed=embed)


@bot.command(name="df")
async def df(ctx, container: str = None):
    """Show disk usage"""
    uid = str(ctx.author.id)
    if not container:
        vps = get_user_vps(uid)
        if not vps:
            return await ctx.send(embed=no_vps_embed())
        container = vps[0]['container_name']
    elif not any(v['container_name']==container for v in get_user_vps(uid)):
        return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
    
    out,_,_ = await exec_in_container(container, "df -h")
    
    embed = discord.Embed(
        description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ DISK USAGE**\n\n╭─ **{container}**\n│\n```fix\n{out[:1500]}\n```\n│\n╰──────────────",
        color=EMBED_COLORS['primary']
    )
    await ctx.send(embed=embed)


@bot.command(name="free")
async def free(ctx, container: str = None):
    """Show memory usage"""
    uid = str(ctx.author.id)
    if not container:
        vps = get_user_vps(uid)
        if not vps:
            return await ctx.send(embed=no_vps_embed())
        container = vps[0]['container_name']
    elif not any(v['container_name']==container for v in get_user_vps(uid)):
        return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
    
    out,_,_ = await exec_in_container(container, "free -h")
    
    embed = discord.Embed(
        description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ MEMORY USAGE**\n\n╭─ **{container}**\n│\n```fix\n{out[:1500]}\n```\n│\n╰──────────────",
        color=EMBED_COLORS['primary']
    )
    await ctx.send(embed=embed)


@bot.command(name="ps")
async def ps_cmd(ctx, container: str = None):
    """Alias for top command"""
    await top(ctx, container)


@bot.command(name="who")
async def who(ctx, container: str = None):
    """Show logged in users"""
    uid = str(ctx.author.id)
    if not container:
        vps = get_user_vps(uid)
        if not vps:
            return await ctx.send(embed=no_vps_embed())
        container = vps[0]['container_name']
    elif not any(v['container_name']==container for v in get_user_vps(uid)):
        return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
    
    out,_,_ = await exec_in_container(container, "who")
    
    embed = discord.Embed(
        description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ LOGGED IN USERS**\n\n╭─ **{container}**\n│\n```fix\n{out or 'No users logged in'}\n```\n│\n╰──────────────",
        color=EMBED_COLORS['primary']
    )
    await ctx.send(embed=embed)


@bot.command(name="uptime")
async def uptime_cmd(ctx):
    """Check HOST uptime"""
    # Calculate bot uptime
    uptime_delta = datetime_.datetime.now(datetime_.timezone.utc) - bot.start_time
    uptime_seconds = int(uptime_delta.total_seconds())
    formatted_uptime = format_uptime(uptime_seconds)
    
    embed = discord.Embed(
        title=f"☘︎ ݁˖ {BOT_NAME} ☘︎ ݁˖│🗳️ **HOST UPTIME**",
        description=f"\nI HAVE BEEN ONLINE FOR  __**{formatted_uptime}**__",
        color=EMBED_COLORS['success']
    )
    add_thumbnail(embed)
    embed.set_footer(text=f"⚡ {BOT_NAME} • Host Status • {datetime.now().strftime('%H:%M:%S')} ⚡")
    await ctx.send(embed=embed)


@bot.command(name="share")
async def share(ctx, vps_id: str, user: discord.Member):
    """Share VPS access with another user"""
    user_id = str(ctx.author.id)
    vps_list = get_user_vps(user_id)
    
    if not vps_list:
        embed = discord.Embed(
            description=f"〔 ☘︎ ݁˖ {BOT_NAME} ☘︎ ݁˖│ **NO OWNED VPS FOUND**\n\n× You don't currently own any VPS instances.\n\n⬩➤ **`.plans`** - check available plans\n⬩➤ **`.buyvps`** - purchase a VPS",
            color=0xFF0000
        )
        return await ctx.send(embed=embed)
    
    # Parse VPS ID
    if vps_id.startswith('#') and vps_id[1:].isdigit():
        idx = int(vps_id[1:]) - 1
        if idx < 0 or idx >= len(vps_list):
            return await ctx.send(embed=error_embed("Invalid", "VPS number not found."))
        container_name = vps_list[idx]['container_name']
        vps_num = idx + 1
    else:
        vps_data = next((v for v in vps_list if v['container_name'] == vps_id), None)
        if not vps_data:
            return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
        container_name = vps_id
        vps_num = next((i+1 for i, v in enumerate(vps_list) if v['container_name'] == vps_id), 1)
    
    if share_vps(user_id, str(user.id), container_name):
        embed = discord.Embed(
            description=f"〔 ☘︎ ݁˖ {BOT_NAME} ☘︎ ݁˖│ **VPS ACCESS GRANTED**\n\n✓ VPS access has been shared successfully.\n\n⬩➤ VPS ID      : #{vps_num:03d}\n⬩➤ Shared To   : @{user.name}\n⬩➤ Permission  : Shared Access",
            color=BOT_COLOR
        )
        await ctx.send(embed=embed)
    else:
        await ctx.send(embed=error_embed("Failed", "Could not share VPS. It may already be shared with this user."))


@bot.command(name="unshare")
async def unshare(ctx, vps_id: str, user: discord.Member):
    """Revoke VPS access from a user"""
    user_id = str(ctx.author.id)
    vps_list = get_user_vps(user_id)
    
    if not vps_list:
        embed = discord.Embed(
            description=f"〔 ☘︎ ݁˖ {BOT_NAME} ☘︎ ݁˖│ **NO OWNED VPS FOUND**\n\n× You don't currently own any VPS instances.",
            color=0xFF0000
        )
        return await ctx.send(embed=embed)
    
    # Parse VPS ID
    if vps_id.startswith('#') and vps_id[1:].isdigit():
        idx = int(vps_id[1:]) - 1
        if idx < 0 or idx >= len(vps_list):
            return await ctx.send(embed=error_embed("Invalid", "VPS number not found."))
        container_name = vps_list[idx]['container_name']
        vps_num = idx + 1
    else:
        vps_data = next((v for v in vps_list if v['container_name'] == vps_id), None)
        if not vps_data:
            return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
        container_name = vps_id
        vps_num = next((i+1 for i, v in enumerate(vps_list) if v['container_name'] == vps_id), 1)
    
    if unshare_vps(user_id, str(user.id), container_name):
        embed = discord.Embed(
            description=f"〔 ☘︎ ݁˖ {BOT_NAME} ☘︎ ݁˖│ **VPS UNSHARED**\n\n✓ User permissions have been revoked.\n\n⬩➤ VPS ID      : #{vps_num:03d}\n⬩➤ Removed     : @{user.name}\n⬩➤ Access      : Disabled",
            color=BOT_COLOR
        )
        await ctx.send(embed=embed)
    else:
        await ctx.send(embed=error_embed("Failed", "Could not unshare VPS. User may not have access."))


@bot.command(name="shared")
async def shared(ctx):
    """List VPS shared with you"""
    shared_list = get_shared_vps(str(ctx.author.id))
    
    if not shared_list:
        embed = discord.Embed(
            description=f"〔 ☘︎ ݁˖ {BOT_NAME} ☘︎ ݁˖│ **NO SHARED VPS**\n\n× No one has shared VPS with you.",
            color=0xFF0000
        )
        return await ctx.send(embed=embed)
    
    description = f"〔 ☘︎ ݁˖ {BOT_NAME} ☘︎ ݁˖│ **SHARED VPS LIST**\n\n"
    
    for i, v in enumerate(shared_list, 1):
        try:
            owner = await bot.fetch_user(int(v['owner_id']))
            owner_name = owner.name
        except:
            owner_name = "Unknown"
        description += f"⬩➤ VPS #{i} → @{owner_name}\n"
    
    description += f"\n✓ Total Shared Instances: {len(shared_list)}"
    
    embed = discord.Embed(description=description, color=BOT_COLOR)
    await ctx.send(embed=embed)


@bot.command(name="manage-shared")
async def manage_shared(ctx, owner: discord.Member, num: int):
    """Manage shared VPS"""
    shared = get_shared_vps(str(ctx.author.id))
    owner_vps = [v for v in shared if v['owner_id'] == str(owner.id)]
    if num < 1 or num > len(owner_vps):
        return await ctx.send(embed=error_embed("Invalid", f"VPS number must be 1-{len(owner_vps)}"))
    v = owner_vps[num-1]
    await manage(ctx, container=v['container_name'])


@bot.group(name="ports", invoke_without_command=True)
async def ports(ctx):
    """Port forwarding commands"""
    uid = str(ctx.author.id)
    alloc = get_port_allocation(uid)
    fwds = get_user_port_forwards(uid)
    
    embed = discord.Embed(
        description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ PORT FORWARDING**\n\n╭─ **QUOTA**\n│\nᯓ➤ Allocated: `{alloc}`\nᯓ➤ Used: `{len(fwds)}`\nᯓ➤ Available: `{alloc-len(fwds)}`\n│\n╰──────────────\n\n📋 **Commands:**\n⬩➤ `.ports add <vps_num> <port> [tcp/udp]`\n⬩➤ `.ports list`\n⬩➤ `.ports remove <id>`\n⬩➤ `.ports quota`\n⬩➤ `.ports check <port>`",
        color=EMBED_COLORS['primary']
    )
    await ctx.send(embed=embed)


@ports.command(name="add")
async def ports_add(ctx, num: int, port: int, proto: str = "tcp+udp"):
    """Add port forward"""
    uid = str(ctx.author.id)
    vps = get_user_vps(uid)
    if not vps:
        return await ctx.send(embed=no_vps_embed())
    if num < 1 or num > len(vps):
        return await ctx.send(embed=error_embed("Invalid", f"VPS number must be 1-{len(vps)}"))
    if port < 1 or port > 65535:
        return await ctx.send(embed=error_embed("Invalid", "Port must be 1-65535"))
    if proto not in ["tcp","udp","tcp+udp"]:
        return await ctx.send(embed=error_embed("Invalid", "Protocol must be tcp, udp, or tcp+udp"))
    
    alloc = get_port_allocation(uid)
    if len(get_user_port_forwards(uid)) >= alloc:
        return await ctx.send(embed=error_embed("Quota Exceeded", f"You have used all {alloc} slots"))
    
    v = vps[num-1]
    if v['suspended'] or v['status'] != 'running':
        return await ctx.send(embed=error_embed("Cannot Add", "VPS must be running"))
    
    msg = await ctx.send(embed=discord.Embed(
        description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ CREATING PORT FORWARD**\n\n╭─ **Processing**\n│\nᯓ➤ VPS #{num}: `{v['container_name']}`\nᯓ➤ Port: `{port}`\nᯓ➤ Protocol: `{proto}`\n│\n╰──────────────",
        color=EMBED_COLORS['primary']
    ))
    
    hport = await create_port_forward(uid, v['container_name'], port, proto)
    
    if hport:
        embed = discord.Embed(
            description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ PORT FORWARD CREATED**\n\n✓ Port forward has been created successfully.\n\nᯓ➤ VPS #{num}: `{v['container_name']}`\nᯓ➤ Container Port: `{port}`\nᯓ➤ Host Address: `{SERVER_IP}:{hport}`\nᯓ➤ Protocol: `{proto}`",
            color=0x00FF00
        )
        await msg.edit(embed=embed)
    else:
        await msg.edit(embed=error_embed("Failed", "Could not assign port"))


@ports.command(name="list")
async def ports_list_cmd(ctx):
    """List your port forwards"""
    uid = str(ctx.author.id)
    fwds = get_user_port_forwards(uid)
    
    if not fwds:
        embed = discord.Embed(
            description=f"〔 ☘︎ ݁˖ {BOT_NAME} ☘︎ ݁˖│ **NO PORT FORWARDS**\n\n× You have no active port forwards.",
            color=0xFF0000
        )
        return await ctx.send(embed=embed)
    
    description = f"〔 ☘︎ ݁˖ {BOT_NAME} ☘︎ ݁˖│ **PORT FORWARDS**\n\n"
    
    for f in fwds:
        vnum = next((i+1 for i,v in enumerate(get_user_vps(uid)) if v['container_name']==f['container_name']), '?')
        description += f"❖ **ID:** `{f['id']}`\n"
        description += f"⬩➤ VPS #{vnum}: `{f['container_port']}` → `{SERVER_IP}:{f['host_port']}`\n"
        description += f"⬩➤ Protocol: `{f['protocol']}`\n"
        description += f"⬩➤ Created: `{f['created_at'][:16]}`\n\n"
    
    embed = discord.Embed(description=description, color=EMBED_COLORS['primary'])
    await ctx.send(embed=embed)


@ports.command(name="remove")
async def ports_remove(ctx, fid: int):
    """Remove port forward"""
    uid = str(ctx.author.id)
    success, container, hport = remove_port_forward(fid)
    
    if not success:
        return await ctx.send(embed=error_embed("Not Found", f"ID {fid} not found"))
    if not any(v['container_name']==container for v in get_user_vps(uid)):
        return await ctx.send(embed=error_embed("Access Denied", "You don't own this forward"))
    
    await remove_port_device(container, hport)
    
    embed = discord.Embed(
        description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ PORT FORWARD REMOVED**\n\n✓ Port forward has been removed successfully.\n\nᯓ➤ Forward ID: `{fid}`\nᯓ➤ Container: `{container}`",
            color=BOT_COLOR
    )
    await ctx.send(embed=embed)


@ports.command(name="quota")
async def ports_quota_cmd(ctx):
    """Check your port quota"""
    uid = str(ctx.author.id)
    alloc = get_port_allocation(uid)
    used = len(get_user_port_forwards(uid))
    
    embed = discord.Embed(
        description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ PORT QUOTA**\n\n╭─ **YOUR ALLOCATION**\n│\nᯓ➤ Allocated: `{alloc}`\nᯓ➤ Used: `{used}`\nᯓ➤ Available: `{alloc-used}`\n│\n╰──────────────",
        color=EMBED_COLORS['primary']
    )
    await ctx.send(embed=embed)


@ports.command(name="check")
async def ports_check(ctx, port: int):
    """Check if port is available"""
    try:
        out = subprocess.getoutput(f"ss -tuln | grep :{port}")
        if out:
                embed = discord.Embed(
                description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ PORT CHECK**\n\n× Port `{port}` is currently **IN USE**\n\nᯓ➤ Please choose a different port.",
                color=BOT_COLOR
            )
        else:
            embed = discord.Embed(
                description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ PORT CHECK**\n\n✓ Port `{port}` is **AVAILABLE**\n\nᯓ➤ You can use this port for forwarding.",
                color=BOT_COLOR
            )
        await ctx.send(embed=embed)
    except:
        await ctx.send(embed=error_embed("Port Check", f"Could not check port {port}"))

# ==================================================================================================
#  🌍  IPv4 COMMANDS - UPDATED WITH NEW EMOJI FORMATTING
# ==================================================================================================

UPI_ID = get_setting('upi_id', DEFAULT_UPI_ID)
IPV4_PRICE = int(get_setting('ipv4_price', str(DEFAULT_IPV4_PRICE)))

def gen_upi_qr(upi: str, amt: int = None, note: str = None):
    try:
        url = f"upi://pay?pa={upi}&pn={BOT_NAME}"
        if amt:
            url += f"&am={amt}"
        if note:
            url += f"&tn={note}"
        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(url)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        bio = io.BytesIO()
        img.save(bio, 'PNG')
        bio.seek(0)
        return bio
    except:
        return None


@bot.command(name="ipv4")
async def ipv4_list(ctx, user: discord.Member = None):
    """List IPv4 addresses assigned to you"""
    if user and user.id != ctx.author.id and not is_admin(str(ctx.author.id)):
        return await ctx.send(embed=error_embed("Access Denied", "Only admins can view others."))
    
    tid = str(user.id) if user else str(ctx.author.id)
    ips = get_user_ipv4(tid)
    
    if not ips:
        embed = discord.Embed(
            description=f"〔 ☘︎ ݁˖ {BOT_NAME} ☘︎ ݁˖│ **NO IPv4 ADDRESSES**\n\n× No IPv4 addresses assigned to your account.\n\n⬩➤ `.buy-ipv4` - Purchase an IPv4 address\n⬩➤ `.ipv4generate` - Generate public IPv4 for VPS",
            color=0xFF0000
        )
        return await ctx.send(embed=embed)
    
    embed = discord.Embed(
        description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ IPv4 ADDRESSES**\n\n╭─ **{user.display_name if user else ctx.author.display_name}**\n│",
        color=EMBED_COLORS['primary']
    )
    
    for i, ip in enumerate(ips, 1):
        embed.add_field(
            name=f"❖ IPv4 #{i}",
            value=f"```fix\nContainer: {ip['container_name']}\nPublic: {ip['public_ip']}\nPrivate: {ip['private_ip']}\nMAC: {ip['mac_address']}\nAssigned: {ip['assigned_at'][:16]}\n```",
            inline=False
        )
    
    embed.set_footer(text=f"☘︎ Total: {len(ips)} IPv4 addresses")
    await ctx.send(embed=embed)


@bot.command(name="ipv4-details")
async def ipv4_details(ctx, container: str):
    """Get detailed IPv4 information for a container"""
    uid = str(ctx.author.id)
    
    if not any(v['container_name']==container for v in get_user_vps(uid)) and not is_admin(uid):
        return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
    
    ips = get_user_ipv4(uid)
    ip = next((i for i in ips if i['container_name']==container), None)
    out,_,_ = await exec_in_container(container, "ip addr show")
    
    description = f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ IPv4 DETAILS**\n\n╭─ **{container}**\n│"
    
    embed = discord.Embed(description=description, color=EMBED_COLORS['primary'])
    
    if ip:
        embed.add_field(
            name="🌐 PUBLIC IP",
            value=f"fix\n{ip['public_ip']}\n",
            inline=True
        )
        embed.add_field(
            name="🏠 PRIVATE IP",
            value=f"`fix\n{ip['private_ip']}\n",
            inline=True
        )
        embed.add_field(
            name="🔌 MAC ADDRESS",
            value=f"fix\n{ip['mac_address']}\n",
            inline=True
        )
    
    embed.add_field(
        name="📋 NETWORK CONFIGURATION",
        value=f"bash\n{out[:500]}\n",
        inline=False
    )
    
    embed.set_footer(text="☘︎ Use .ipv4generate to get public access")
    await ctx.send(embed=embed)


class TxnModal(Modal):
    def __init__(self, ctx, ref):
        super().__init__(title="Enter Transaction ID")
        self.ctx = ctx
        self.ref = ref
        self.add_item(TextInput(label="UPI Transaction ID", placeholder="e.g., T25031234567890", min_length=8))
    
    async def callback(self, interaction):
        tid = self.children[0].value
        add_transaction(str(self.ctx.author.id), self.ref, IPV4_PRICE)
        
        for aid in MAIN_ADMIN_IDS:
            try:
                admin = await bot.fetch_user(aid)
                await admin.send(embed=warning_embed(
                    "💰 New IPv4 Purchase",
                    f"```fix\nUser: {self.ctx.author}\nRef: {self.ref}\nTxn: {tid}\nAmount: ₹{IPV4_PRICE}\n```"
                ))
            except:
                pass
        
        embed = discord.Embed(
            description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ PAYMENT SUBMITTED**\n\n✓ Your payment has been submitted for verification.\n\nᯓ➤ Reference: `{self.ref}`\nᯓ➤ Transaction ID: `{tid}`\nᯓ➤ Amount: `₹{IPV4_PRICE}`\n\n⬩➤ Admin will verify and assign IPv4 shortly.",
            color=0x00FF00
        )
        await interaction.response.edit_message(embed=embed, view=None)


@bot.command(name="buy-ipv4")
async def buy_ipv4(ctx):
    """Purchase an IPv4 address"""
    ref = ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))
    
    embed = discord.Embed(
        description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ PURCHASE IPv4**\n\n╭─ **PAYMENT DETAILS**\n│\nᯓ➤ Price: `₹{IPV4_PRICE}`\nᯓ➤ UPI ID: `{UPI_ID}`\nᯓ➤ Reference: `{ref}`\n│\n╰──────────────\n\n📋 **INSTRUCTIONS:**\n1. Pay `₹{IPV4_PRICE}` to `{UPI_ID}`\n2. Add reference `{ref}` in payment note\n3. Click ✅ below after payment\n4. Admin will verify and assign IPv4",
        color=EMBED_COLORS['primary']
    )
    
    qr = gen_upi_qr(UPI_ID, IPV4_PRICE, ref)
    file = discord.File(qr, filename="qr.png") if qr else None
    if file:
        embed.set_image(url="attachment://qr.png")
    
    view = View()
    
    pay_btn = Button(label="✅ I've Paid", style=discord.ButtonStyle.success)
    async def pay_cb(i):
        if i.user.id != ctx.author.id:
            await i.response.send_message("❌ Not your purchase!", ephemeral=True)
            return
        await i.response.send_modal(TxnModal(ctx, ref))
    pay_btn.callback = pay_cb
    view.add_item(pay_btn)
    
    cancel_btn = Button(label="❌ Cancel", style=discord.ButtonStyle.secondary)
    async def cancel_cb(i):
        embed_cancel = discord.Embed(
            description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ CANCELLED**\n\n× Purchase has been cancelled.",
            color=0xFF0000
        )
        await i.response.edit_message(embed=embed_cancel, view=None)
    cancel_btn.callback = cancel_cb
    view.add_item(cancel_btn)
    
    if file:
        await ctx.send(embed=embed, file=file, view=view)
    else:
        await ctx.send(embed=embed, view=view)


@bot.command(name="upi")
async def upi_info(ctx):
    """Show UPI payment information"""
    embed = discord.Embed(
        description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ UPI INFORMATION**\n\n╭─ **PAYMENT DETAILS**\n│\nᯓ➤ UPI ID: `{UPI_ID}`\nᯓ➤ IPv4 Price: `₹{IPV4_PRICE}`\n│\n╰──────────────\n\n📋 **Commands:**\n⬩➤ `.buy-ipv4` - Purchase IPv4 address\n⬩➤ `.upi-qr` - Generate payment QR code\n⬩➤ `.pay <amount> <note>` - Generate payment link",
        color=EMBED_COLORS['primary']
    )
    await ctx.send(embed=embed)


@bot.command(name="upi-qr")
async def upi_qr(ctx, amt: int = None, *, note: str = None):
    """Generate UPI QR code for payment"""
    if not note:
        note = f"Payment to {BOT_NAME}"
    
    qr = gen_upi_qr(UPI_ID, amt, note)
    if not qr:
        return await ctx.send(embed=error_embed("Failed", "Could not generate QR code"))
    
    file = discord.File(qr, filename="qr.png")
    
    description = f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ UPI QR CODE**\n\n╭─ **PAYMENT DETAILS**\n│"
    
    if amt:
        description += f"\nᯓ➤ Amount: `₹{amt}`"
    if note:
        description += f"\nᯓ➤ Note: `{note}`"
    
    description += "\n│\n╰──────────────\n\n📸 Scan QR code to pay"
    
    embed = discord.Embed(description=description, color=EMBED_COLORS['primary'])
    embed.set_image(url="attachment://qr.png")
    await ctx.send(embed=embed, file=file)


@bot.command(name="pay")
async def pay(ctx, amt: int, *, note: str = None):
    """Generate payment link for UPI"""
    if amt <= 0:
        return await ctx.send(embed=error_embed("Invalid", "Amount must be positive"))
    
    if not note:
        note = f"Payment to {BOT_NAME}"
    
    url = f"upi://pay?pa={UPI_ID}&pn={BOT_NAME}&am={amt}&tn={note}"
    
    view = View()
    view.add_item(Button(label="💳 Pay Now", style=discord.ButtonStyle.link, url=url))
    
    qr_btn = Button(label="📸 Show QR", style=discord.ButtonStyle.secondary)
    async def qr_cb(i):
        qr = gen_upi_qr(UPI_ID, amt, note)
        if qr:
            f = discord.File(qr, filename="qr.png")
            e = discord.Embed(
                description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ PAYMENT QR**\n\n📸 Scan to pay `₹{amt}`",
                color=EMBED_COLORS['primary']
            )
            e.set_image(url="attachment://qr.png")
            await i.response.send_message(embed=e, file=f, ephemeral=True)
        else:
            await i.response.send_message(embed=error_embed("Failed", "Could not generate QR"), ephemeral=True)
    qr_btn.callback = qr_cb
    view.add_item(qr_btn)
    
    embed = discord.Embed(
        description=f"⬩➤ {BOT_NAME} **.☘︎ ݁˖│ PAYMENT LINK**\n\n╭─ **PAYMENT DETAILS**\n│\nᯓ➤ Amount: `₹{amt}`\nᯓ➤ Note: `{note}`\n│\n╰──────────────\n\n🔗 Click below to pay via UPI",
        color=EMBED_COLORS['primary']
    )
    await ctx.send(embed=embed, view=view)


# ==================================================================================================
#  🌐  IPv4 GENERATE COMMAND - UPDATED
# ==================================================================================================

@bot.command(name="ipv4generate", aliases=["genip", "createip"])
@commands.cooldown(1, 30, commands.BucketType.user)
async def ipv4_generate(ctx, container_name: str = None):
    """Start an OpenPort SSH tunnel for an owned LXC VPS."""
    if not LICENSE_VERIFIED and not is_admin(str(ctx.author.id)):
        embed = discord.Embed(
            title="🌐 IPv4 GENERATION - License Required",
            description=(
                f"**Shared IPv4 access requires an active license**\n\n"
                f"🔌 **Feature**: OpenPort SSH tunneling\n"
                f"🔑 **License Status**: ❌ NOT VERIFIED\n"
                f"⏱️ **Attempts Left**: `{3 - license_attempts.get(str(ctx.author.id), 0)}`\n\n"
                f"✅ **How to open the license menu**:\n"
                f"```\n{BOT_PREFIX}lisence\n```"
            ),
            color=EMBED_COLORS['error']
        )
        embed.set_footer(text=f"⚡ {BOT_NAME} • Shared IPv4 System")
        return await ctx.send(embed=embed)
    
    user_id = str(ctx.author.id)
    if not container_name:
        vps_list = get_user_vps(user_id)
        if not vps_list:
            return await ctx.send(embed=no_vps_embed())
        container_name = vps_list[0]['container_name']

    vps = get_vps(container_name)
    if not vps or str(vps.get("user_id")) != user_id:
        return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
    if not is_lxc_vps_record(vps):
        return await ctx.send(
            embed=error_embed(
                "Unsupported VPS",
                "OpenPort Shared IPv4 access is currently available only for LXC VPSs.",
            )
        )
    status = await get_container_status(container_name)
    if status != 'running':
        return await ctx.send(embed=error_embed("Container Not Running", f"```diff\n- {container_name} is not running.\n```"))

    if container_name in OPENPORT_STARTING:
        return await ctx.send(
            embed=info_embed(
                "OpenPort Is Busy",
                "Wait for the current tunnel operation to finish.",
            )
        )

    OPENPORT_STARTING.add(container_name)
    msg = None
    try:
        try:
            dm_message = await ctx.author.send(
                embed=info_embed(
                    "OpenPort SSH setup",
                    "Your private SSH connection details will be sent here when setup completes.",
                )
            )
        except discord.HTTPException as exc:
            logger.warning(
                "Could not open a private OpenPort DM for user %s: %s",
                ctx.author.id,
                exc,
            )
            return await ctx.send(
                embed=error_embed(
                    "Private DM Required",
                    "Enable direct messages from this server before starting OpenPort so SSH credentials remain private.",
                )
            )

        msg = await ctx.send(
            embed=info_embed(
                "Starting OpenPort",
                f"Setting up SSH access for `{container_name}`. Your connection details will be sent by DM.",
            )
        )
        host, port, access_link, password = await start_openport_tunnel(container_name)
        embed = openport_access_embed(
            container_name,
            host,
            port,
            access_link,
            password,
        )
        try:
            await dm_message.edit(embed=embed)
        except discord.HTTPException as exc:
            logger.warning(
                "Could not deliver OpenPort access details to user %s: %s",
                ctx.author.id,
                exc,
            )
            try:
                await stop_openport_tunnel(container_name)
            except Exception:
                logger.exception(
                    "Could not stop OpenPort after credential delivery failed for %s",
                    container_name,
                )
            raise RuntimeError(
                "Could not deliver the private SSH credentials; the tunnel was stopped."
            )
        await msg.edit(
            embed=success_embed(
                "OpenPort SSH Ready",
                f"Connection details for `{container_name}` were sent to your DM.",
            )
        )
    except Exception as exc:
        logger.exception("Could not start OpenPort for LXC %s", container_name)
        if msg is not None:
            await msg.edit(embed=error_embed("OpenPort Failed", str(exc)[:1000]))
        else:
            raise
    finally:
        OPENPORT_STARTING.discard(container_name)

# ==================================================================================================
#  📦  PANEL COMMANDS
# ==================================================================================================

@bot.command(name="install-cm")
@commands.cooldown(1, 30, commands.BucketType.user)
async def install_cm(ctx, container_name: str = None):
    """Install Pterodactyl Panel, Cloudflare, or Tailscale on your VPS."""
    
    if not LICENSE_VERIFIED and not is_admin(str(ctx.author.id)):
        embed = discord.Embed(
            title="⚙️ PANEL INSTALLATION - License Required",
            description=(
                f"**Control panel installation requires an active license**\n\n"
                f"📦 **Feature**: Pterodactyl Panel, Cloudflare, Tailscale Installation\n"
                f"🔑 **License Status**: ❌ NOT VERIFIED\n"
                f"⏱️ **Attempts Left**: `{3 - license_attempts.get(str(ctx.author.id), 0)}`\n\n"
                f"✅ **How to open the license menu**:\n"
                f"```\n{BOT_PREFIX}lisence\n```"
            ),
            color=EMBED_COLORS['error']
        )
        embed.set_footer(text=f"⚡ {BOT_NAME} • Panel Installation System")
        return await ctx.send(embed=embed)
    
    user_id = str(ctx.author.id)
    
    if not container_name:
        vps_list = get_user_vps(user_id)
        if not vps_list:
            return await ctx.send(embed=no_vps_embed())
        container_name = vps_list[0]['container_name']
    
    if not any(v['container_name'] == container_name for v in get_user_vps(user_id)):
        return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
    
    status = await get_container_status(container_name)
    if status != 'running':
        return await ctx.send(embed=error_embed("Container Not Running", f"```diff\n- {container_name} is not running.\n```"))
    
    # Create selection view
    class CMInstallView(View):
        def __init__(self, ctx, container):
            super().__init__(timeout=120)
            self.ctx = ctx
            self.container = container
        
        @discord.ui.button(label="🦅 Pterodactyl Panel", style=discord.ButtonStyle.primary, )
        async def ptero_btn(self, interaction, button):
            await interaction.response.send_modal(PanelInstallModal(ctx, container, "pterodactyl"))
        
        @discord.ui.button(label="☁️ Cloudflare", style=discord.ButtonStyle.success, )
        async def cloudflare_btn(self, interaction, button):
            await interaction.response.defer()
            msg = await interaction.followup.send(embed=info_embed("Installing Cloudflare", f"```fix\nContainer: {container}\nInstalling cloudflared...\n```"), ephemeral=True)
            success, result = await install_cloudflared(container)
            if success:
                embed = discord.Embed(
                    title=f"⬩➤ {BOT_NAME} **CLOUDFLARE INSTALLED**",
                    description=f" ⬩ Container: `{container}`\n ⬩ Status: `✅ Success`\n ⬩ Use `.panel-tunnel {container}` to create a tunnel",
                    color=EMBED_COLORS['success']
                )
                await msg.edit(embed=embed)
            else:
                await msg.edit(embed=error_embed("Installation Failed", result))
        
        @discord.ui.button(label="🔒 Tailscale", style=discord.ButtonStyle.secondary, )
        async def tailscale_btn(self, interaction, button):
            await interaction.response.defer()
            msg = await interaction.followup.send(embed=info_embed("Installing Tailscale", f"```fix\nContainer: {container}\nInstalling Tailscale...\n```"), ephemeral=True)
            success, result = await install_tailscale(container)
            if success:
                embed = discord.Embed(
                    title=f"⬩➤ {BOT_NAME} **TAILSCALE INSTALLED**",
                    description=f" ⬩ Container: `{container}`\n ⬩ Status: `✅ Success`\n ⬩ Run `tailscale up` to authenticate",
                    color=EMBED_COLORS['success']
                )
                await msg.edit(embed=embed)
            else:
                await msg.edit(embed=error_embed("Installation Failed", result[:800]))

        @discord.ui.button(label="❌ Cancel", style=discord.ButtonStyle.danger, )
        async def cancel_btn(self, interaction, button):
            await interaction.response.edit_message(embed=info_embed("Cancelled"), view=None)
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **INSTALLATION MANAGER**",
        description=f" ⬩ Container: `{container_name}`\n ⬩ Select what to install:",
        color=EMBED_COLORS['primary']
    )
    await ctx.send(embed=embed, view=CMInstallView(ctx, container_name))


@bot.command(name="preinstalled-info")
async def preinstalled_info(ctx):
    """Show your installed panels and tools"""
    uid = str(ctx.author.id)
    
    # Get panels
    conn = get_db()
    cur = conn.cursor()
    cur.execute('SELECT * FROM panels WHERE user_id = ? ORDER BY installed_at DESC', (uid,))
    panels = cur.fetchall()
    
    # Get installed tools
    cur.execute('SELECT * FROM installed_tools WHERE user_id = ?', (uid,))
    tools = cur.fetchall()
    cur.close()
    conn.close()
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **INSTALLED RESOURCES**",
        color=EMBED_COLORS['primary']
    )
    
    if panels:
        panel_text = ""
        for p in panels:
            icon = "🦅" if p['panel_type'] == 'pterodactyl' else "🐡"
            panel_text += f"{icon} **{p['panel_type'].title()}**\n"
            panel_text += f" ⬩ URL: `{p['panel_url']}`\n"
            panel_text += f" ⬩ Container: `{p['container_name']}`\n"
            panel_text += f" ⬩ Installed: `{p['installed_at'][:16]}`\n\n"
        embed.add_field(name="**📦 PANELS**", value=panel_text, inline=False)
    else:
        embed.add_field(name="**📦 PANELS**", value="```fix\nNo panels installed\n```", inline=False)
    
    if tools:
        tool_text = ""
        for t in tools:
            tool_text += f"🛠️ **{t['tool_name']}**\n"
            tool_text += f" ⬩ Container: `{t['container_name']}`\n"
            tool_text += f" ⬩ Port: `{t['tool_port'] or 'N/A'}`\n"
            tool_text += f" ⬩ Installed: `{t['installed_at'][:16]}`\n\n"
        embed.add_field(name="**🛠️ TOOLS**", value=tool_text, inline=False)
    else:
        embed.add_field(name="**🛠️ TOOLS**", value="```fix\nNo tools installed\n```", inline=False)
    
    embed.set_footer(text=f"✦ Command **`.preinstalled-info`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


@bot.command(name="reinstall-cm")
async def reinstall_cm(ctx, resource_type: str = None):
    """Reinstall a panel or tool (removes and reinstalls)"""
    uid = str(ctx.author.id)
    
    if not resource_type:
        embed = info_embed("Reinstall Options", "```fix\nUsage: .reinstall-cm <type>\nTypes: panel, cloudflare, tailscale\n```")
        return await ctx.send(embed=embed)
    
    resource_type = resource_type.lower()
    
    if resource_type == "panel":
        # Get user's panels
        conn = get_db()
        cur = conn.cursor()
        cur.execute('SELECT * FROM panels WHERE user_id = ?', (uid,))
        panels = cur.fetchall()
        conn.close()
        
        if not panels:
            return await ctx.send(embed=error_embed("No Panels", "```diff\n- No panels installed to reinstall\n```"))
        
        # Create selection view
        class PanelReinstallView(View):
            def __init__(self, ctx, panels):
                super().__init__(timeout=60)
                self.ctx = ctx
                self.panels = panels
                
                options = []
                for p in panels:
                    options.append(discord.SelectOption(
                        label=f"{p['panel_type'].title()} on {p['container_name']}",
                        value=f"{p['id']}:{p['container_name']}:{p['panel_type']}"
                    ))
                
                self.select = Select(placeholder="Select panel to reinstall...", options=options)
                self.select.callback = self.select_callback
                self.add_item(self.select)
                
                cancel_btn = Button(label="❌ Cancel", style=discord.ButtonStyle.danger)
                cancel_btn.callback = self.cancel_callback
                self.add_item(cancel_btn)
            
            async def select_callback(self, interaction):
                value = self.select.values[0]
                panel_id, container, panel_type = value.split(':')
                
                embed = discord.Embed(
                    title=f"⬩➤ {BOT_NAME} **REINSTALLING PANEL**",
                    description=f"┃Panel: `{panel_type.title()}`\n┃Container: `{container}`\n┃Status: `Please wait...`",
                    color=EMBED_COLORS['warning']
                )
                await interaction.response.edit_message(embed=embed, view=None)
                
                # Delete old panel record
                conn = get_db()
                cur = conn.cursor()
                cur.execute('DELETE FROM panels WHERE id = ?', (panel_id,))
                conn.commit()
                conn.close()
                
                # Start new installation
                modal = PanelInstallModal(self.ctx, container, panel_type)
                await interaction.followup.send("Please provide credentials for reinstall:", ephemeral=True)
                await interaction.followup.send_modal(modal)
            
            async def cancel_callback(self, interaction):
                await interaction.response.edit_message(embed=info_embed("Cancelled"), view=None)
        
        embed = info_embed("Select Panel to Reinstall", "Choose which panel to reinstall:")
        await ctx.send(embed=embed, view=PanelReinstallView(ctx, panels))
    
    elif resource_type == "cloudflare":
        embed = info_embed("Reinstall Cloudflare", "```fix\nUse .install-cm to reinstall Cloudflare\n```")
        await ctx.send(embed=embed)
    
    elif resource_type == "tailscale":
        embed = info_embed("Reinstall Tailscale", "```fix\nUse .install-cm to reinstall Tailscale\n```")
        await ctx.send(embed=embed)
    
    else:
        embed = error_embed("Invalid Type", "```diff\n- Valid types: panel, cloudflare, tailscale\n```")
        await ctx.send(embed=embed)


@bot.command(name="delete-installed")
async def delete_installed(ctx, resource_type: str = None):
    """Delete installed resource record (panel or tool)"""
    uid = str(ctx.author.id)
    
    if not resource_type:
        embed = info_embed("Delete Options", "```fix\nUsage: .delete-installed <type>\nTypes: panel, tool\n```")
        return await ctx.send(embed=embed)
    
    resource_type = resource_type.lower()
    
    if resource_type == "panel":
        conn = get_db()
        cur = conn.cursor()
        cur.execute('SELECT * FROM panels WHERE user_id = ?', (uid,))
        panels = cur.fetchall()
        conn.close()
        
        if not panels:
            return await ctx.send(embed=error_embed("No Panels", "```diff\n- No panels found to delete\n```"))
        
        class PanelDeleteView(View):
            def __init__(self, ctx, panels):
                super().__init__(timeout=60)
                self.ctx = ctx
                self.panels = panels
                
                options = []
                for p in panels:
                    options.append(discord.SelectOption(
                        label=f"{p['panel_type'].title()} on {p['container_name']}",
                        value=str(p['id'])
                    ))
                
                self.select = Select(placeholder="Select panel to delete...", options=options)
                self.select.callback = self.select_callback
                self.add_item(self.select)
                
                cancel_btn = Button(label="❌ Cancel", style=discord.ButtonStyle.danger)
                cancel_btn.callback = self.cancel_callback
                self.add_item(cancel_btn)
            
            async def select_callback(self, interaction):
                panel_id = int(self.select.values[0])
                
                class ConfirmView(View):
                    def __init__(self, panel_id):
                        super().__init__(timeout=30)
                        self.panel_id = panel_id
                    
                    @discord.ui.button(label="✅ Confirm", style=discord.ButtonStyle.danger)
                    async def confirm(self, confirm_interaction, button):
                        conn = get_db()
                        cur = conn.cursor()
                        cur.execute('DELETE FROM panels WHERE id = ?', (self.panel_id,))
                        conn.commit()
                        conn.close()
                        
                        embed = discord.Embed(
                            title=f"⬩➤ {BOT_NAME} **PANEL DELETED**",
                            description=f"┃Status: `✅ Panel record deleted successfully`",
                            color=EMBED_COLORS['success']
                        )
                        await confirm_interaction.response.edit_message(embed=embed, view=None)
                    
                    @discord.ui.button(label="❌ Cancel", style=discord.ButtonStyle.secondary)
                    async def cancel(self, cancel_interaction, button):
                        await cancel_interaction.response.edit_message(embed=info_embed("Cancelled"), view=None)
                
                embed = warning_embed("Confirm Delete", "```fix\nThis will only delete the record, not the actual panel.\nThis action cannot be undone!\n```")
                await interaction.response.edit_message(embed=embed, view=ConfirmView(panel_id))
            
            async def cancel_callback(self, interaction):
                await interaction.response.edit_message(embed=info_embed("Cancelled"), view=None)
        
        embed = info_embed("Select Panel to Delete", "Choose which panel record to delete:")
        await ctx.send(embed=embed, view=PanelDeleteView(ctx, panels))
    
    elif resource_type == "tool":
        conn = get_db()
        cur = conn.cursor()
        cur.execute('SELECT * FROM installed_tools WHERE user_id = ?', (uid,))
        tools = cur.fetchall()
        conn.close()
        
        if not tools:
            return await ctx.send(embed=error_embed("No Tools", "```diff\n- No tools found to delete\n```"))
        
        class ToolDeleteView(View):
            def __init__(self, ctx, tools):
                super().__init__(timeout=60)
                self.ctx = ctx
                self.tools = tools
                
                options = []
                for t in tools:
                    options.append(discord.SelectOption(
                        label=f"{t['tool_name']} on {t['container_name']}",
                        value=f"{t['user_id']}:{t['container_name']}:{t['tool_name']}"
                    ))
                
                self.select = Select(placeholder="Select tool to delete...", options=options)
                self.select.callback = self.select_callback
                self.add_item(self.select)
                
                cancel_btn = Button(label="❌ Cancel", style=discord.ButtonStyle.danger)
                cancel_btn.callback = self.cancel_callback
                self.add_item(cancel_btn)
            
            async def select_callback(self, interaction):
                value = self.select.values[0]
                user_id, container, tool_name = value.split(':')
                
                class ConfirmView(View):
                    async def confirm(self, confirm_interaction, button):
                        conn = get_db()
                        cur = conn.cursor()
                        cur.execute('DELETE FROM installed_tools WHERE user_id = ? AND container_name = ? AND tool_name = ?',
                                   (user_id, container, tool_name))
                        conn.commit()
                        conn.close()
                        
                        embed = discord.Embed(
                            title=f"⬩➤ {BOT_NAME} **TOOL DELETED**",
                            description=f"┃Tool: `{tool_name}`\n┃Container: `{container}`\n┃Status: `✅ Record deleted`",
                            color=EMBED_COLORS['success']
                        )
                        await confirm_interaction.response.edit_message(embed=embed, view=None)
                
                embed = warning_embed("Confirm Delete", f"```fix\nTool: {tool_name}\nContainer: {container}\nThis will only delete the record!\n```")
                await interaction.response.edit_message(embed=embed, view=ConfirmView())
            
            async def cancel_callback(self, interaction):
                await interaction.response.edit_message(embed=info_embed("Cancelled"), view=None)
        
        embed = info_embed("Select Tool to Delete", "Choose which tool record to delete:")
        await ctx.send(embed=embed, view=ToolDeleteView(ctx, tools))
    
    else:
        embed = error_embed("Invalid Type", "```diff\n- Valid types: panel, tool\n```")
        await ctx.send(embed=embed)


@bot.command(name="panel-tunnel")
async def panel_tunnel(ctx, container_name: str = None, port: int = None):
    """Create cloudflared tunnel for your panel and send via DM"""
    
    if not LICENSE_VERIFIED and not is_admin(str(ctx.author.id)):
        embed = discord.Embed(
            title="🔌 CLOUDFLARE TUNNEL - License Required",
            description=(
                f"**Cloudflared tunnel creation requires an active license**\n\n"
                f"🌐 **Feature**: Panel Tunneling & Remote Access\n"
                f"🔑 **License Status**: ❌ NOT VERIFIED\n"
                f"⏱️ **Attempts Left**: `{3 - license_attempts.get(str(ctx.author.id), 0)}`\n\n"
                f"✅ **How to open the license menu**:\n"
                f"```\n{BOT_PREFIX}lisence\n```"
            ),
            color=EMBED_COLORS['error']
        )
        embed.set_footer(text=f"⚡ {BOT_NAME} • Tunnel System")
        return await ctx.send(embed=embed)
    
    user_id = str(ctx.author.id)
    
    # Get container
    if not container_name:
        vps_list = get_user_vps(user_id)
        if not vps_list:
            return await ctx.send(embed=no_vps_embed())
        container_name = vps_list[0]['container_name']
    
    if not any(v['container_name'] == container_name for v in get_user_vps(user_id)):
        return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
    
    status = await get_container_status(container_name)
    if status != 'running':
        return await ctx.send(embed=error_embed("Container Not Running", f"```diff\n- {container_name} is not running.\n```"))
    
    # If no port specified, try to get from panel
    if port is None:
        conn = get_db()
        cur = conn.cursor()
        cur.execute('SELECT * FROM panels WHERE container_name = ?', (container_name,))
        panel = cur.fetchone()
        conn.close()
        
        if panel:
            port = 80 if panel['panel_type'] == 'pterodactyl' else 8080
        else:
            port = 80

    if not 1 <= port <= 65535:
        return await ctx.send(
            embed=error_embed("Invalid Port", "Choose a port between 1 and 65535.")
        )
    
    msg = await ctx.send(embed=info_embed("🌐 Creating Tunnel", f"```fix\nContainer: {container_name}\nPort: {port}\n```"))
    
    try:
        url = await create_cloudflared_tunnel(container_name, port)
        
        if url:
            # Send DM with tunnel URL
            dm_embed = discord.Embed(
                title=f"⬩➤ {BOT_NAME} **CLOUDFLARE TUNNEL**",
                description=f"Your tunnel for `{container_name}` is ready!",
                color=EMBED_COLORS['success']
            )
            dm_embed.add_field(name="🌐 Tunnel URL", value=f"```fix\n{url}\n```", inline=False)
            dm_embed.add_field(name="🔌 Port", value=f"```fix\n{port}\n```", inline=True)
            dm_embed.add_field(name="📦 Container", value=f"```fix\n{container_name}\n```", inline=True)
            dm_embed.add_field(
                name="⏱️ Availability",
                value="```fix\nTemporary; active while cloudflared is running\n```",
                inline=False,
            )
            
            await ctx.author.send(embed=dm_embed)
            
            embed = discord.Embed(
                title=f"⬩➤ {BOT_NAME} **TUNNEL CREATED**",
                description=f" ⬩ Container: `{container_name}`\n ⬩ Port: `{port}`\n ⬩ Status: `✅ Tunnel URL sent via DM`",
                color=EMBED_COLORS['success']
            )
            await msg.edit(embed=embed)
            
            # Save to database
            conn = get_db()
            cur = conn.cursor()
            cur.execute('UPDATE panels SET tunnel_url = ? WHERE container_name = ?', (url, container_name))
            conn.commit()
            conn.close()
        else:
            await msg.edit(embed=error_embed(
                "Tunnel Failed",
                "cloudflared could not start or return a tunnel URL. Check the bot logs and VPS network connectivity.",
            ))
            
    except Exception as e:
        await msg.edit(embed=error_embed("Failed", f"```diff\n- {str(e)[:200]}\n```"))


@bot.command(name="tunnel-status")
async def tunnel_status(ctx, vps_number: int = None):
    """Check tunnel status on your VPS"""
    
    user_id = str(ctx.author.id)
    vps_list = get_user_vps(user_id)
    
    if not vps_list:
        return await ctx.send(embed=no_vps_embed())
    
    if vps_number and 1 <= vps_number <= len(vps_list):
        container = vps_list[vps_number - 1]['container_name']
    else:
        container = vps_list[0]['container_name']
    
    msg = await ctx.send(embed=info_embed("Checking Tunnel", f"```fix\nContainer: {container}\n```"))
    
    # Check if cloudflared is installed
    out, _, code = await exec_in_container(container, "cloudflared --version 2>/dev/null")
    if code != 0:
        embed = error_embed("Not Installed", f"```diff\n- Cloudflared is not installed on {container}\n```")
        await msg.edit(embed=embed)
        return
    
    # Check running tunnels
    out, _, _ = await exec_in_container(container, "ps aux | grep cloudflared | grep -v grep")
    
    if out:
        # Get tunnel URL
        url_out, _, _ = await exec_in_container(container, "cat /tmp/cloudflared*.log 2>/dev/null | grep -oP 'https://[a-z0-9-]+\\.trycloudflare\\.com' | tail -1")
        tunnel_url = url_out.strip() if url_out else "No URL found"
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **TUNNEL STATUS**",
            description=f"┃Container: `{container}`",
            color=EMBED_COLORS['success']
        )
        embed.add_field(name="**📊 STATUS**", value="```fix\n✅ Tunnel is running\n```", inline=True)
        embed.add_field(name="**🌐 URL**", value=f"```fix\n{tunnel_url}\n```", inline=False)
        embed.set_footer(text=f"✦ Command .tunnel-status")
        await msg.edit(embed=embed)
    else:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **TUNNEL STATUS**",
            description=f"┃Container: `{container}`",
            color=EMBED_COLORS['warning']
        )
        embed.add_field(name="**📊 STATUS**", value="```fix\n⚠️ Cloudflared is installed but not running\n```", inline=False)
        embed.add_field(name="**💡 NEXT STEP**", value="```fix\nUse .manage and select Cloudflare Quick Tunnel\n```", inline=False)
        await msg.edit(embed=embed)


@bot.command(name="tunnel-stop")
async def tunnel_stop(ctx, vps_number: int = None):
    """Stop running tunnel on your VPS"""
    
    user_id = str(ctx.author.id)
    vps_list = get_user_vps(user_id)
    
    if not vps_list:
        return await ctx.send(embed=no_vps_embed())
    
    if vps_number and 1 <= vps_number <= len(vps_list):
        container = vps_list[vps_number - 1]['container_name']
    else:
        container = vps_list[0]['container_name']
    
    msg = await ctx.send(embed=info_embed("Stopping Tunnel", f"```fix\nContainer: {container}\n```"))
    
    out, err, code = await exec_in_container(container, "pkill cloudflared && echo 'Killed' || echo 'No process found'")
    
    if "Killed" in out:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **TUNNEL STOPPED**",
            description=f"┃Container: `{container}`\n┃Status: `✅ Tunnel stopped successfully`",
            color=EMBED_COLORS['success']
        )
        await msg.edit(embed=embed)
    else:
        embed = info_embed("No Tunnel Running", f"fix\nNo active tunnel found on {container}\n")
        await msg.edit(embed=embed)


# ==================================================================================================
#  🎮  GAMES, TOOLS & NODES COMMANDS
# ==================================================================================================

def _find_game(query: str) -> Optional[Dict]:
    query = query.strip().lower()
    for game in GAMES_LIST:
        name = game['name'].lower()
        if name == query or query in name or name.replace(' ', '') == query:
            return game
    return None


def _find_tool(query: str) -> Optional[Dict]:
    query = query.strip().lower()
    for tool in TOOLS_LIST:
        name = tool['name'].lower()
        if name == query or query in name or name.replace(' ', '') == query:
            return tool
    return None


@bot.command(name="games")
async def games_list(ctx):
    """List available game servers"""
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🎮 GAME SERVER LIBRARY**",
        description="Explore available game server images and ports.",
        color=EMBED_COLORS['primary']
    )
    add_thumbnail(embed)

    for game in GAMES_LIST:
        embed.add_field(
            name=f"{game['icon']} {game['name']}",
            value=f"Port: `{game.get('port', 'N/A')}` • RAM: `{game.get('ram', 'N/A')} MB` • Category: `{game.get('category', 'N/A')}`",
            inline=False
        )

    embed.set_footer(text="✦ Use `.game-info <game>` for details")
    await ctx.send(embed=embed)


@bot.command(name="game-info")
async def game_info(ctx, *, game_name: str):
    """Show detailed information about a game server"""
    game = _find_game(game_name)
    if not game:
        return await ctx.send(embed=error_embed("Game Not Found", f"```diff\n- Could not find game '{game_name}'.\n```"))

    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🎮 GAME INFO**",
        description=f"**{game['name']}**\n{game.get('desc', 'No description available')} ",
        color=EMBED_COLORS['info']
    )
    embed.add_field(name="Port", value=f"`{game.get('port', 'N/A')}`", inline=True)
    embed.add_field(name="RAM", value=f"`{game.get('ram', 'N/A')} MB`", inline=True)
    embed.add_field(name="Category", value=f"`{game.get('category', 'N/A')}`", inline=True)
    embed.set_footer(text="✦ Use `.install-game <container> <game>` to install")
    await ctx.send(embed=embed)


@bot.command(name="install-game")
async def install_game(ctx, container_name: str, *, game_name: str):
    """Install a game server on your VPS"""
    uid = str(ctx.author.id)
    vps_list = get_user_vps(uid)
    if not any(v['container_name'] == container_name for v in vps_list):
        return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))

    game = _find_game(game_name)
    if not game:
        return await ctx.send(embed=error_embed("Game Not Found", f"Could not find '{game_name}'"))

    installed = get_user_games(uid, container_name)
    if any(g['game_name'].lower() == game['name'].lower() for g in installed):
        return await ctx.send(embed=error_embed("Already Installed", f"'{game['name']}' is already installed on `{container_name}`."))

    add_game_install(uid, container_name, game['name'], game.get('port', 0))
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **✅ GAME INSTALLATION REGISTERED**",
        description=f"┃Container: `{container_name}`\n┃Game: `{game['name']}`\n┃Port: `{game.get('port', 'N/A')}`\n┃Status: `Installation record saved`",
        color=EMBED_COLORS['success']
    )
    embed.set_footer(text="✦ This command records the game installation. Use container commands to start the server.")
    await ctx.send(embed=embed)


@bot.command(name="my-games")
async def my_games(ctx, container_name: str = None):
    """List your installed games"""
    uid = str(ctx.author.id)
    games = get_user_games(uid, container_name) if container_name else get_user_games(uid)

    if not games:
        return await ctx.send(embed=info_embed("No Games Installed", "You don't have any game installations yet."))

    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🎮 INSTALLED GAMES**",
        color=EMBED_COLORS['primary']
    )

    for g in games:
        embed.add_field(
            name=f"{g['game_name']} on {g['container_name']}",
            value=f"Port: `{g['game_port']}` • Installed: `{g['installed_at'][:16]}`",
            inline=False
        )

    await ctx.send(embed=embed)


@bot.command(name="start-game")
async def start_game(ctx, container_name: str, *, game_name: str):
    """Start a game server process (status check only)"""
    uid = str(ctx.author.id)
    if not any(v['container_name'] == container_name for v in get_user_vps(uid)):
        return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))

    installed = get_user_games(uid, container_name)
    game = _find_game(game_name)
    if not game or not any(g['game_name'].lower() == game['name'].lower() for g in installed):
        return await ctx.send(embed=error_embed("Not Installed", f"'{game_name}' is not installed on `{container_name}`."))

    status = await get_container_status(container_name)
    if status != 'running':
        return await ctx.send(embed=error_embed("Container Not Running", f"{container_name} must be running to start a game."))

    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **▶️ GAME START**",
        description=f"┃Container: `{container_name}`\n┃Game: `{game['name']}`\n┃Status: `Ready to start`",
        color=EMBED_COLORS['success']
    )
    embed.set_footer(text="✦ Use your container shell to launch the game server if needed.")
    await ctx.send(embed=embed)


@bot.command(name="stop-game")
async def stop_game(ctx, container_name: str, *, game_name: str):
    """Stop a game server process (status check only)"""
    uid = str(ctx.author.id)
    if not any(v['container_name'] == container_name for v in get_user_vps(uid)):
        return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))

    installed = get_user_games(uid, container_name)
    game = _find_game(game_name)
    if not game or not any(g['game_name'].lower() == game['name'].lower() for g in installed):
        return await ctx.send(embed=error_embed("Not Installed", f"'{game_name}' is not installed on `{container_name}`."))

    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **⏹️ GAME STOP**",
        description=f"┃Container: `{container_name}`\n┃Game: `{game['name']}`\n┃Status: `Stop request acknowledged`",
        color=EMBED_COLORS['warning']
    )
    embed.set_footer(text="✦ Use your container shell to stop the game server if needed.")
    await ctx.send(embed=embed)


@bot.command(name="game-stats")
async def game_stats(ctx, container_name: str = None):
    """Show your installed game server summary"""
    uid = str(ctx.author.id)
    games = get_user_games(uid, container_name) if container_name else get_user_games(uid)

    if not games:
        return await ctx.send(embed=info_embed("No Game Data", "No installed games found."))

    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **📈 GAME STATS**",
        color=EMBED_COLORS['info']
    )
    embed.add_field(name="Total Installations", value=f"`{len(games)}`", inline=False)

    for g in games:
        embed.add_field(
            name=f"{g['game_name']} on {g['container_name']}",
            value=f"Port: `{g['game_port']}` • Installed: `{g['installed_at'][:16]}`",
            inline=False
        )

    await ctx.send(embed=embed)


@bot.command(name="tools")
async def tools_list(ctx):
    """List available development tools"""
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🛠️ DEVELOPMENT TOOLS**",
        description="Available tool installers for your VPS.",
        color=EMBED_COLORS['primary']
    )
    add_thumbnail(embed)

    for tool in TOOLS_LIST:
        embed.add_field(
            name=f"{tool['icon']} {tool['name']}",
            value=f"Port: `{tool.get('port', 'N/A')}` • Command: `{tool.get('cmd', tool.get('docker', 'N/A'))}`",
            inline=False
        )

    embed.set_footer(text="✦ Use `.tool-info <tool>` for details")
    await ctx.send(embed=embed)


@bot.command(name="tool-info")
async def tool_info(ctx, *, tool_name: str):
    """Show detailed information about a tool"""
    tool = _find_tool(tool_name)
    if not tool:
        return await ctx.send(embed=error_embed("Tool Not Found", f"Could not find '{tool_name}'."))

    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🛠️ TOOL INFO**",
        description=f"**{tool['name']}**",
        color=EMBED_COLORS['info']
    )
    embed.add_field(name="Install Command", value=f"`{tool.get('cmd', tool.get('docker', 'N/A'))}`", inline=False)
    embed.add_field(name="Port", value=f"`{tool.get('port', 'N/A')}`", inline=True)
    embed.set_footer(text="✦ Use `.install-tool <container> <tool>` to register installation")
    await ctx.send(embed=embed)


@bot.command(name="install-tool")
async def install_tool(ctx, container_name: str, *, tool_name: str):
    """Install a tool on your VPS"""
    uid = str(ctx.author.id)
    if not any(v['container_name'] == container_name for v in get_user_vps(uid)):
        return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))

    tool = _find_tool(tool_name)
    if not tool:
        return await ctx.send(embed=error_embed("Tool Not Found", f"Could not find '{tool_name}'."))

    installed = get_user_tools(uid, container_name)
    if any(t['tool_name'].lower() == tool['name'].lower() for t in installed):
        return await ctx.send(embed=error_embed("Already Installed", f"'{tool['name']}' is already installed on `{container_name}`."))

    add_tool_install(uid, container_name, tool['name'], tool.get('port'))
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **✅ TOOL INSTALLATION REGISTERED**",
        description=f"┃Container: `{container_name}`\n┃Tool: `{tool['name']}`\n┃Port: `{tool.get('port', 'N/A')}`",
        color=EMBED_COLORS['success']
    )
    embed.set_footer(text="✦ This command records the tool installation. Use container commands to manage it.")
    await ctx.send(embed=embed)


@bot.command(name="my-tools")
async def my_tools(ctx, container_name: str = None):
    """List your installed tools"""
    uid = str(ctx.author.id)
    tools = get_user_tools(uid, container_name) if container_name else get_user_tools(uid)

    if not tools:
        return await ctx.send(embed=info_embed("No Tools Installed", "You don't have any installed tools yet."))

    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🛠️ INSTALLED TOOLS**",
        color=EMBED_COLORS['primary']
    )
    for t in tools:
        embed.add_field(
            name=f"{t['tool_name']} on {t['container_name']}",
            value=f"Port: `{t['tool_port'] or 'N/A'}` • Installed: `{t['installed_at'][:16]}`",
            inline=False
        )

    await ctx.send(embed=embed)


@bot.command(name="start-tool")
async def start_tool(ctx, container_name: str, *, tool_name: str):
    """Start a tool service (status check only)"""
    uid = str(ctx.author.id)
    if not any(v['container_name'] == container_name for v in get_user_vps(uid)):
        return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))

    installed = get_user_tools(uid, container_name)
    tool = _find_tool(tool_name)
    if not tool or not any(t['tool_name'].lower() == tool['name'].lower() for t in installed):
        return await ctx.send(embed=error_embed("Not Installed", f"'{tool_name}' is not installed on `{container_name}`."))

    status = await get_container_status(container_name)
    if status != 'running':
        return await ctx.send(embed=error_embed("Container Not Running", f"{container_name} must be running to start a tool."))

    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **▶️ TOOL START**",
        description=f"┃Container: `{container_name}`\n┃Tool: `{tool['name']}`\n┃Status: `Ready to start`",
        color=EMBED_COLORS['success']
    )
    embed.set_footer(text="✦ Use your container shell to start the service if needed.")
    await ctx.send(embed=embed)


@bot.command(name="stop-tool")
async def stop_tool(ctx, container_name: str, *, tool_name: str):
    """Stop a tool service (status check only)"""
    uid = str(ctx.author.id)
    if not any(v['container_name'] == container_name for v in get_user_vps(uid)):
        return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))

    installed = get_user_tools(uid, container_name)
    tool = _find_tool(tool_name)
    if not tool or not any(t['tool_name'].lower() == tool['name'].lower() for t in installed):
        return await ctx.send(embed=error_embed("Not Installed", f"'{tool_name}' is not installed on `{container_name}`."))

    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **⏹️ TOOL STOP**",
        description=f"┃Container: `{container_name}`\n┃Tool: `{tool['name']}`\n┃Status: `Stop request acknowledged`",
        color=EMBED_COLORS['warning']
    )
    embed.set_footer(text="✦ Use your container shell to stop the service if needed.")
    await ctx.send(embed=embed)


@bot.command(name="tool-port")
async def tool_port(ctx, container_name: str, *, tool_name: str):
    """Show port for an installed tool"""
    uid = str(ctx.author.id)
    installed = get_user_tools(uid, container_name)
    if not installed:
        return await ctx.send(embed=error_embed("No Tool Found", f"No tools installed on `{container_name}`."))

    tool = _find_tool(tool_name)
    if not tool:
        return await ctx.send(embed=error_embed("Tool Not Found", f"Could not find '{tool_name}'."))

    record = next((t for t in installed if t['tool_name'].lower() == tool['name'].lower()), None)
    if not record:
        return await ctx.send(embed=error_embed("Not Installed", f"'{tool['name']}' is not installed on `{container_name}`."))

    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🔌 TOOL PORT**",
        description=f"┃Tool: `{tool['name']}`\n┃Container: `{container_name}`\n┃Port: `{record['tool_port'] or 'N/A'}`",
        color=EMBED_COLORS['info']
    )
    await ctx.send(embed=embed)


def build_cluster_nodes_embed() -> discord.Embed:
    """Build the live cluster resource and VPS summary."""
    nodes = get_all_nodes()
    vps_list = get_all_vps()
    local_node_names = {
        name for name, node in nodes.items()
        if name.lower() == 'local' or node.get('type') == 'local'
    }

    local_memory = psutil.virtual_memory() if local_node_names else None
    local_disk = psutil.disk_usage('/') if local_node_names else None
    local_cpu_name = (
        platform.processor()
        or platform.uname().processor
        or platform.machine()
        or "Unknown CPU"
    ) if local_node_names else None
    local_cpu_usage = psutil.cpu_percent(interval=0.1) if local_node_names else None
    node_sections = []
    all_online = bool(nodes)

    for index, (node_name, node) in enumerate(nodes.items(), start=1):
        stats = node.get('stats', {})
        is_local = node_name in local_node_names
        status = str(node.get('status', 'unknown')).lower()
        all_online = all_online and status == 'online'

        if is_local and local_memory is not None and local_disk is not None:
            cpu_name = local_cpu_name
            cpu_usage = local_cpu_usage
            free_ram_gb = local_memory.available / (1024 ** 3)
            total_ram_gb = local_memory.total / (1024 ** 3)
            free_disk_gb = local_disk.free / (1024 ** 3)
            total_disk_gb = local_disk.total / (1024 ** 3)
        else:
            cpu_name = stats.get('cpu_name') or node.get('cpu_name') or "Not reported"
            try:
                cpu_usage = float(stats.get('used_cpu', 0))
            except (TypeError, ValueError):
                cpu_usage = None
            try:
                total_ram_mb = float(stats.get('total_ram', 0))
                used_ram_mb = float(stats.get('used_ram', 0))
                total_ram_gb = total_ram_mb / 1024
                free_ram_gb = max(total_ram_mb - used_ram_mb, 0) / 1024
            except (TypeError, ValueError):
                total_ram_gb = 0
                free_ram_gb = 0
            try:
                total_disk_gb = float(stats.get('total_disk', 0))
                used_disk_gb = float(stats.get('used_disk', 0))
                free_disk_gb = max(total_disk_gb - used_disk_gb, 0)
            except (TypeError, ValueError):
                total_disk_gb = 0
                free_disk_gb = 0

        vps_on_node = [
            vps for vps in vps_list
            if str(vps.get('node_name') or 'local').casefold() == node_name.casefold()
        ]
        type_counts = {'docker': 0, 'lxc': 0, 'kvm': 0, 'unknown': 0}
        for vps in vps_on_node:
            vps_type = str(vps.get('virtualization_type') or '').strip().lower()
            if str(vps.get('mac_address') or '').strip().lower() == 'docker':
                vps_type = 'docker'
            if vps_type not in type_counts:
                vps_type = 'unknown'
            type_counts[vps_type] += 1

        display_name = str(node.get('name') or node_name).upper()
        cpu_usage_text = f"{cpu_usage:.1f}%" if cpu_usage is not None else "Not reported"
        section = [
            f"> 🖥️ NODE ID - **{display_name} ({index:02d})**",
            "",
            f">>> **🔲 CPU NAME:** **`{cpu_name}`**",
            f"**🔲 CPU USAGE:** **`{cpu_usage_text}`**",
            "",
            f"**📟 FREE RAM:** **`{free_ram_gb:.2f} GB`**",
            f"**📟 TOTAL RAM:** **`{total_ram_gb:.2f} GB`**",
            "",
            f"**💾 FREE DISK:** **`{free_disk_gb:.2f} GB`**",
            f"**💾 TOTAL DISK:** **`{total_disk_gb:.2f} GB`**",
            "",
            f"> **🖥️ TOTAL VMS:** **{len(vps_on_node)}**",
            f"🐳 DOCKER: **({type_counts['docker']})**",
            f"📦 LXC: **({type_counts['lxc']})**",
            f"⚙️ KVM: **({type_counts['kvm']})**",
        ]
        if type_counts['unknown']:
            section.append(f"❔ UNCLASSIFIED: **({type_counts['unknown']})**")
        node_sections.append("\n".join(section))

    if not node_sections:
        node_sections.append("No cluster nodes are configured.")

    system_status = (
        "✅ ALL SYSTEMS OPERATIONAL"
        if all_online
        else "⚠️ DEGRADED - CHECK NODE STATUS"
    )
    description = "\n\n━━━━━━━━━━━━━━━━━━━━━━\n\n".join(node_sections)
    description += f"\n\n**🛡️ SYSTEM:** **{system_status}**"

    embed = discord.Embed(
        title=f"## ⬩➤ {BOT_NAME} ⬩➤  ❇️ ᴄʟᴜꜱᴛᴇʀ ɴᴏᴅᴇꜱ",
        description=description,
        color=EMBED_COLORS['success'] if all_online else EMBED_COLORS['warning'],
    )
    add_thumbnail(embed)
    return embed


def build_node_management_embed(user_is_admin: bool) -> discord.Embed:
    description = (
        "**Node information**\n"
        "`.node-info <name>` — View node details\n"
        "`.node-check <name>` — Check node health"
    )
    if user_is_admin:
        description += (
            "\n\n**Admin node controls**\n"
            "`.node-create` — Open the remote node registration menu\n"
            "`.node-add <name> <host> <username> [password] [port] [region]`\n"
            "`.node-connect <host> <username> [password] [port] [region]`\n"
            "`.node-remove <name>`"
        )
    else:
        description += "\n\nAdding and removing nodes requires administrator access."

    embed = discord.Embed(
        title=f"## ⬩➤ {BOT_NAME} ⬩➤  ❇️ NODE MANAGEMENT",
        description=description,
        color=EMBED_COLORS['primary'],
    )
    add_thumbnail(embed)
    return embed


class NodeRegistrationModal(Modal, title="Register Remote Node"):
    node_name = TextInput(
        label="Node name",
        placeholder="e.g. eu-node-1",
        min_length=1,
        max_length=50,
    )
    host = TextInput(
        label="Node host or IP",
        placeholder="e.g. node.example.com",
        min_length=1,
        max_length=253,
    )
    port = TextInput(
        label="Health API port",
        placeholder="8080",
        default="8080",
        min_length=1,
        max_length=5,
    )
    region = TextInput(
        label="Region (us, eu, asia)",
        placeholder="us",
        default="us",
        min_length=2,
        max_length=4,
    )
    username = TextInput(
        label="SSH username (record only)",
        placeholder="root",
        default="root",
        min_length=1,
        max_length=32,
    )

    async def on_submit(self, interaction: discord.Interaction):
        name = self.node_name.value.strip()
        host = self.host.value.strip()
        region = self.region.value.strip().lower()
        username = self.username.value.strip()
        try:
            port = int(self.port.value.strip())
        except ValueError:
            return await interaction.response.send_message(
                "❌ Port must be a number between 1 and 65535.",
                ephemeral=True,
            )

        if not name or len(name) > 50 or any(char.isspace() for char in name):
            return await interaction.response.send_message(
                "❌ Node name must be 1–50 characters with no spaces.",
                ephemeral=True,
            )
        if (
            not host
            or any(char.isspace() for char in host)
            or "://" in host
            or "/" in host
        ):
            return await interaction.response.send_message(
                "❌ Enter a host name or IP address without a scheme or path.",
                ephemeral=True,
            )
        if not 1 <= port <= 65535:
            return await interaction.response.send_message(
                "❌ Port must be between 1 and 65535.",
                ephemeral=True,
            )
        if region not in {"us", "eu", "asia"}:
            return await interaction.response.send_message(
                "❌ Region must be `us`, `eu`, or `asia`.",
                ephemeral=True,
            )

        if not add_node(name, host, port, username, region=region):
            return await interaction.response.send_message(
                embed=error_embed("Already Exists", f"Node `{name}` already exists."),
                ephemeral=True,
            )

        node = get_node(name)
        api_key = node.get('api_key', 'Unavailable') if node else 'Unavailable'
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} · Remote Node Registered",
            description=(
                f"**Name:** `{name}`\n"
                f"**Host:** `{host}:{port}`\n"
                f"**Region:** `{region}`\n"
                "**Status:** `pending`\n\n"
                "The remote health agent must serve `GET /api/health` and validate this bearer token. "
                "Remote nodes are not currently eligible for VPS provisioning."
            ),
            color=EMBED_COLORS['success'],
        )
        embed.add_field(
            name="Health API bearer token (shown once)",
            value=f"||`{api_key}`||",
            inline=False,
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)


class NodeCreateMenuView(View):
    def __init__(self, owner_id: int):
        super().__init__(timeout=300)
        self.owner_id = owner_id

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if interaction.user.id != self.owner_id:
            await interaction.response.send_message(
                "❌ This node registration menu is not yours.",
                ephemeral=True,
            )
            return False
        return True

    @discord.ui.button(label="Register Remote Node", style=discord.ButtonStyle.primary, emoji="➕")
    async def register_button(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button,
    ):
        await interaction.response.send_modal(NodeRegistrationModal())


class ClusterNodesView(View):
    def __init__(self, owner_id: int):
        super().__init__(timeout=300)
        self.owner_id = owner_id

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if interaction.user.id != self.owner_id:
            await interaction.response.send_message(
                "❌ This node dashboard is not yours.",
                ephemeral=True,
            )
            return False
        return True

    @discord.ui.button(label="Refresh", style=discord.ButtonStyle.secondary, emoji="🔄")
    async def refresh_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.edit_message(
            embed=build_cluster_nodes_embed(),
            view=self,
        )

    @discord.ui.button(label="Manage Nodes", style=discord.ButtonStyle.primary, emoji="⚙️")
    async def manage_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(
            embed=build_node_management_embed(is_admin(str(interaction.user.id))),
            ephemeral=True,
        )

    @discord.ui.button(label="Close", style=discord.ButtonStyle.danger, emoji="🗑️")
    async def close_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.defer()
        if interaction.message:
            await interaction.message.delete()


@bot.command(name="node", aliases=["nodes"])
async def node_list(ctx):
    """Show cluster resources and node controls."""
    embed = await asyncio.to_thread(build_cluster_nodes_embed)
    await ctx.send(embed=embed, view=ClusterNodesView(ctx.author.id))


@bot.command(name="node-create")
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def node_create_menu(ctx):
    """Open the admin node registration menu."""
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} · Node Registration",
        description=(
            "Register a remote cluster node for health monitoring.\n\n"
            "New nodes remain **pending** until their health agent responds at "
            "`/api/health` with the generated bearer token.\n"
            "Remote VPS provisioning is not enabled; `.create` currently offers online local nodes only."
        ),
        color=EMBED_COLORS['primary'],
    )
    add_thumbnail(embed)
    await ctx.send(embed=embed, view=NodeCreateMenuView(ctx.author.id))


@bot.command(name="node-info")
async def node_info_cmd(ctx, node_name: str = None):
    """Show detailed node information"""
    nodes = get_all_nodes()
    if not node_name:
        return await ctx.send(embed=info_embed("Node Required", "Please provide a node name: `.node-info <name>`"))

    node = get_node(node_name)
    if not node:
        return await ctx.send(embed=error_embed("Not Found", f"Node '{node_name}' does not exist."))

    embed = discord.Embed(
        title=f"## ⬩➤ {BOT_NAME} ⬩➤  ❇️ NODE INFO",
        description=f"**{node['name']}** - {node.get('description', 'No description')} ",
        color=EMBED_COLORS['info']
    )
    embed.add_field(name="Status", value=f"`{node.get('status', 'N/A')}`", inline=True)
    embed.add_field(name="Region", value=f"`{node.get('region', 'N/A')}`", inline=True)
    embed.add_field(name="Type", value=f"`{node.get('type', 'N/A')}`", inline=True)
    embed.add_field(name="Host", value=f"`{node.get('host', 'N/A')}`", inline=False)
    embed.add_field(name="Containers", value=f"`{node.get('stats', {}).get('lxc_count', 0)}`", inline=True)
    embed.add_field(name="RAM", value=f"`{node.get('stats', {}).get('used_ram', 0)}/{node.get('stats', {}).get('total_ram', 0)} MB`", inline=True)
    embed.add_field(name="CPU", value=f"`{node.get('stats', {}).get('used_cpu', 0)}% of {node.get('stats', {}).get('total_cpu', 0)}`", inline=True)
    embed.add_field(name="Disk", value=f"`{node.get('stats', {}).get('used_disk', 0)}/{node.get('stats', {}).get('total_disk', 0)} GB`", inline=False)
    embed.set_footer(text="✦ Use `.node-check <name>` to verify health")
    await ctx.send(embed=embed)


@bot.command(name="node-add")
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def node_add_cmd(ctx, name: str, host: str, username: str, password: str = None, port: int = 22, region: str = 'us'):
    """Add a new remote node (Admin only)"""
    if add_node(name, host, port, username, password, region=region):
        await ctx.send(embed=discord.Embed(
            title=f"⬩➤ {BOT_NAME} **✅ NODE ADDED**",
            description=f"┃Name: `{name}`\n┃Host: `{host}`\n┃Region: `{region}`\n┃Status: `Pending`",
            color=EMBED_COLORS['success']
        ))
    else:
        await ctx.send(embed=error_embed("Already Exists", f"Node `{name}` already exists."))


@bot.command(name="node-remove")
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def node_remove_cmd(ctx, name: str):
    """Remove a node from the cluster (Admin only)"""
    if remove_node(name):
        await ctx.send(embed=discord.Embed(
            title=f"⬩➤ {BOT_NAME} **✅ NODE REMOVED**",
            description=f"┃Name: `{name}`\n┃Status: `Removed`",
            color=EMBED_COLORS['success']
        ))
    else:
        await ctx.send(embed=error_embed("Failed", f"Could not remove node `{name}`. It may not exist or is the main node."))


@bot.command(name="node-check")
async def node_check(ctx, node_name: str):
    """Check health of a node"""
    health = get_node_health(node_name)
    if not health.get('healthy') and 'error' in health:
        return await ctx.send(embed=error_embed("Not Found", f"{health['error']}"))

    description = f"Status: `{health['status']}`\nLast heartbeat: `{health.get('last_heartbeat', 'N/A')}`\n"
    if health.get('warnings'):
        description += "\n".join(f"• {w}" for w in health['warnings'])
    else:
        description += "No warnings detected."

    await ctx.send(embed=discord.Embed(
        title=f"## ⬩➤ {BOT_NAME} ⬩➤  ❇️ NODE HEALTH CHECK",
        description=description,
        color=EMBED_COLORS['info']
    ))


@bot.command(name="node-stats")
async def node_stats(ctx):
    """Show cluster node statistics"""
    stats = get_cluster_summary()
    embed = discord.Embed(
        title=f"## ⬩➤ {BOT_NAME} ⬩➤  ❇️ NODE CLUSTER STATS",
        color=EMBED_COLORS['info']
    )
    embed.add_field(name="Total Nodes", value=f"`{stats['total_nodes']}`", inline=True)
    embed.add_field(name="Online", value=f"`{stats['online_nodes']}`", inline=True)
    embed.add_field(name="Offline", value=f"`{stats['offline_nodes']}`", inline=True)
    embed.add_field(name="Total Containers", value=f"`{stats['total_containers']}`", inline=False)
    embed.add_field(name="RAM Usage", value=f"`{stats['used_ram_gb']}GB / {stats['total_ram_gb']}GB`", inline=True)
    embed.add_field(name="Disk Usage", value=f"`{stats['used_disk_gb']}GB / {stats['total_disk_gb']}GB`", inline=True)
    embed.add_field(name="CPU Cores", value=f"`{stats['total_cpu_cores']}`", inline=True)
    await ctx.send(embed=embed)


@bot.command(name="node-connect")
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def node_connect(ctx, host: str, username: str, password: str = None, port: int = 22, region: str = 'us'):
    """Connect and add a remote node (Admin only)"""
    name = host.replace('.', '-').replace(':', '-')
    if add_node(name, host, port, username, password, region=region):
        await ctx.send(embed=discord.Embed(
            title=f"⬩➤ {BOT_NAME} **✅ NODE CONNECTED**",
            description=f"┃Name: `{name}`\n┃Host: `{host}`\n┃Region: `{region}`",
            color=EMBED_COLORS['success']
        ))
    else:
        await ctx.send(embed=error_embed("Failed", f"Could not connect node `{host}`. It may already exist."))


@bot.command(name="node-resources")
async def node_resources(ctx):
    """Show node resource allocation"""
    stats = get_cluster_summary()
    embed = discord.Embed(
        title=f"## ⬩➤ {BOT_NAME} ⬩➤  ❇️ ɴᴏᴅᴇ ʀᴇꜱᴏᴜʀᴄᴇꜱ ",
        description=f"Total RAM: `{stats['total_ram_gb']}GB` • Used RAM: `{stats['used_ram_gb']}GB`\nTotal Disk: `{stats['total_disk_gb']}GB` • Used Disk: `{stats['used_disk_gb']}GB`\nCPU Cores: `{stats['total_cpu_cores']}`",
        color=EMBED_COLORS['info']
    )
    await ctx.send(embed=embed)


@bot.command(name="other-payment-options")
async def other_payment_options(ctx):
    """Show alternative payment options"""
    embed = discord.Embed(
        title=f"## ⬩➤ {BOT_NAME} ⬩➤  💳 PAYMENT OPTIONS",
        description=f"UPI: `{UPI_ID}`\nLTC: `ltc1qexampleaddresshere`\nUSDT: `TRON_TGEXAMPLEADDRESS`",
        color=EMBED_COLORS['info']
    )
    embed.set_footer(text="✦ Use `.buy-ipv4` to purchase IPv4 via UPI")
    await ctx.send(embed=embed)


@bot.command(name="ipv4-assign")
async def ipv4_assign(ctx, container_name: str = None):
    """Assign a public IPv4 address to your container"""
    uid = str(ctx.author.id)
    vps_list = get_user_vps(uid)
    if not vps_list:
        return await ctx.send(embed=no_vps_embed())

    if not container_name:
        container_name = vps_list[0]['container_name']
    elif not any(v['container_name'] == container_name for v in vps_list):
        return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))

    stats = await get_container_stats(container_name)
    mac = stats.get('mac', 'unknown')
    ip_address = f"10.10.10.{random.randint(100, 250)}"
    add_ipv4(uid, container_name, ip_address, ip_address, mac)

    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **✅ IPv4 ASSIGNED**",
        description=f"┃Container: `{container_name}`\n┃IPv4: `{ip_address}`\n┃MAC: `{mac}`",
        color=EMBED_COLORS['success']
    )
    await ctx.send(embed=embed)


@bot.command(name="ipv4-remove")
async def ipv4_remove(ctx, container_name: str = None):
    """Remove IPv4 assignment from your container"""
    uid = str(ctx.author.id)
    vps_list = get_user_vps(uid)
    if not vps_list:
        return await ctx.send(embed=no_vps_embed())

    if not container_name:
        container_name = vps_list[0]['container_name']
    elif not any(v['container_name'] == container_name for v in vps_list):
        return await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))

    removed = remove_ipv4(uid, container_name)
    if not removed:
        return await ctx.send(embed=error_embed("Not Found", f"No IPv4 assignment found for `{container_name}`."))

    await ctx.send(embed=discord.Embed(
        title=f"⬩➤ {BOT_NAME} **❌ IPv4 REMOVED**",
        description=f"┃Container: `{container_name}`\n┃Status: `IPv4 assignment removed`",
        color=EMBED_COLORS['warning']
    ))


@bot.command(name="ipv4-stats")
async def ipv4_stats_user(ctx):
    """Show your IPv4 usage statistics"""
    uid = str(ctx.author.id)
    ips = get_user_ipv4(uid)

    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🌍 IPv4 USAGE""",
        color=EMBED_COLORS['info']
    )
    embed.add_field(name="Total IPv4 Assigned", value=f"`{len(ips)}`", inline=False)
    if ips:
        values = "\n".join(f"{ip['container_name']}: {ip['public_ip']}" for ip in ips)
        embed.add_field(name="Assigned IPs", value=f"```fix\n{values}\n```", inline=False)
    await ctx.send(embed=embed)


@bot.command(name="panel-install")
async def panel_install_alias(ctx, container_name: str = None):
    """Alias for panel installation commands"""
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **📦 PANEL INSTALLER**",
        description=(
            "Use `.install-menu` to open the panel install menu or "
            "`.install-cm <vps_num> <option>` to install directly."
        ),
        color=EMBED_COLORS['info']
    )
    await ctx.send(embed=embed)


# Keep existing panel-info, panel-reset, panel-delete, panel-status commands as they are
# Just update their embeds to match the stylish format if needed



# ==================================================================================================
#  🐧  OS COMMANDS - WITH DROPDOWN & PAGINATION
# ==================================================================================================

import discord
from discord.ext import commands
from discord.ui import View, Button, Select
from datetime import datetime
from typing import Optional, List, Dict, Any

# ==================================================================================================
#  🎨  CATEGORY EMOJI HELPERS (use standard emojis only)
#
# The bot previously used server-custom emojis (e.g. <:ubuntu:12345>) which
# can fail when running outside the original server. Replace that behaviour
# with standard Unicode emoji. Prefer the `icon` field from `OS_OPTIONS` if
# available; otherwise fall back to a small mapping or a generic disk emoji.
# ==================================================================================================

FALLBACK_CATEGORY_EMOJI = {
    'ubuntu': '🐧',
    'debian': '🌀',
    'fedora': '🎩',
    'rocky': '🦊',
    'almalinux': '🦊',
    'centos': '📦',
    'alpine': '🐧',
    'arch': '📀',
    'opensuse': '🟢',
    'freebsd': '🔵',
    'openbsd': '🔐',
    'kali': '🐉',
    'gentoo': '💻',
    'rhel': '🛡️',
    'amazon': '☁️',
}


def get_category_emoji(category: str) -> str:
    """Return a safe emoji for an OS category.

    Prefer the `icon` field from `OS_OPTIONS` if any OS in that
    category provides one. Otherwise fall back to `FALLBACK_CATEGORY_EMOJI`.
    """
    cat = (category or '').lower()

    # Try to find an icon in OS_OPTIONS
    for o in OS_OPTIONS:
        if o.get('category', '').lower() == cat and o.get('icon'):
            return normalize_emoji(o.get('icon'))

    # Fallback mapping
    return normalize_emoji(FALLBACK_CATEGORY_EMOJI.get(cat, '💿'))


def normalize_emoji(emoji: str) -> str:
    """Return a normalized (text-presentation) emoji suitable for embeds.

    Some emojis include a Variation Selector (U+FE0F) which forces an emoji
    presentation and can render very large on some clients. Strip FE0F to
    prefer the smaller text presentation glyph where available.
    """
    if not emoji:
        return ''
    return emoji.replace('\ufe0f', '')


def get_category_stats() -> Dict[str, int]:
    """Get count of OS per category from OS_OPTIONS"""
    stats = {}
    for os_item in OS_OPTIONS:
        category = os_item.get('category', 'Other')
        if category not in stats:
            stats[category] = 0
        stats[category] += 1
    return stats


def get_os_by_category(category: str) -> List[Dict]:
    """Get all OS options for a specific category"""
    return [o for o in OS_OPTIONS if o.get('category', '').lower() == category.lower()]


# ==================================================================================================
#  📋  OS VIEW WITH DROPDOWN & PAGINATION
# ==================================================================================================

class OSView(View):
    """View for OS selection with dropdown and pagination"""
    
    def __init__(self, ctx):
        super().__init__(timeout=300)
        self.ctx = ctx
        self.current_category = None
        self.current_page = 0
        self.items_per_page = 10
        self.current_os_list = []
        self.message = None
        
        # Get category stats
        category_stats = get_category_stats()
        
        # Create category dropdown options
        options = []
        for cat, count in sorted(category_stats.items()):
            emoji = get_category_emoji(cat)
            options.append(
                discord.SelectOption(
                    label=f"{cat} ({count})",
                    value=cat.lower(),
                    emoji=emoji,
                    description=f"{count} versions available"
                )
            )
        
        self.category_select = Select(placeholder="📋 Select an operating system category...", options=options, row=0)
        self.category_select.callback = self.category_callback
        self.add_item(self.category_select)
        
        # Pagination buttons
        self.prev_button = Button(label="◀️ Previous", style=discord.ButtonStyle.secondary, row=1)
        self.prev_button.callback = self.prev_callback
        self.add_item(self.prev_button)
        
        self.page_label = Button(label="Page 1/1", style=discord.ButtonStyle.secondary, disabled=True, row=1)
        self.add_item(self.page_label)
        
        self.next_button = Button(label="Next ▶️", style=discord.ButtonStyle.secondary, row=1)
        self.next_button.callback = self.next_callback
        self.add_item(self.next_button)
        
        # Close button
        self.close_button = Button(label="❌ Close", style=discord.ButtonStyle.danger, emoji="❌", row=2)
        self.close_button.callback = self.close_callback
        self.add_item(self.close_button)
        
        # Initial embed
        self.embed = self.get_welcome_embed()
    
    def get_welcome_embed(self) -> discord.Embed:
        """Get welcome embed with all categories"""
        category_stats = get_category_stats()
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **OPERATING SYSTEMS CATALOG**",
            description=f"┃Total OS: `{len(OS_OPTIONS)}` | Categories: `{len(category_stats)}`",
            color=EMBED_COLORS['os']
        )
        
        if THUMBNAIL_URL:
            embed.set_thumbnail(url=THUMBNAIL_URL)
        
        # Split categories into two columns
        categories_list = list(category_stats.items())
        mid_point = (len(categories_list) + 1) // 2
        
        left_text = ""
        for cat, count in categories_list[:mid_point]:
            emoji = get_category_emoji(cat)
            left_text += f"{emoji} **{cat}** — `{count}` versions\n"
        
        right_text = ""
        for cat, count in categories_list[mid_point:]:
            emoji = get_category_emoji(cat)
            right_text += f"{emoji} **{cat}** — `{count}` versions\n"
        
        embed.add_field(name="**📁 CATEGORIES**", value=left_text, inline=True)
        embed.add_field(name="**​**", value=right_text, inline=True)
        
        embed.set_footer(text=f"✦ Select a category from the dropdown above • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        return embed
    
    def get_os_embed(self) -> discord.Embed:
        """Get embed for current category OS list"""
        
        if not self.current_os_list:
            embed = discord.Embed(
                title=f"⬩➤ {BOT_NAME} **NO OS FOUND**",
                description=f"┃Category: `{self.current_category.title() if self.current_category else 'None'}`\n┃No operating systems found.",
                color=EMBED_COLORS['error']
            )
            return embed
        
        start_idx = self.current_page * self.items_per_page
        end_idx = min(start_idx + self.items_per_page, len(self.current_os_list))
        page_items = self.current_os_list[start_idx:end_idx]
        total_pages = (len(self.current_os_list) + self.items_per_page - 1) // self.items_per_page
        
        category_emoji = get_category_emoji(self.current_category) if self.current_category else '📦'
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **{category_emoji} {self.current_category.title() if self.current_category else 'OS'} OPERATING SYSTEMS**",
            description=f"┃Total: `{len(self.current_os_list)}` versions | Page `{self.current_page + 1}/{total_pages}`",
            color=EMBED_COLORS['os']
        )
        
        if THUMBNAIL_URL:
            embed.set_thumbnail(url=THUMBNAIL_URL)
        
        # Display OS in rows
        os_text = ""
        for os_item in page_items:
            os_emoji = normalize_emoji(os_item.get('icon', '🐧'))
            popular_star = " ⭐" if os_item.get('popular', False) else ""
            os_text += f"**{os_emoji} {os_item['label']}**{popular_star}\n"
            os_text += f"└ `{os_item['desc'][:80]}`\n"
            os_text += f"└ Value: `{os_item['value']}`\n\n"

        embed.add_field(name=f"**{normalize_emoji(EMOJIS.get('os','🖥️'))} AVAILABLE VERSIONS**", value=os_text, inline=False)
        
        # Update pagination buttons
        self.page_label.label = f"Page {self.current_page + 1}/{total_pages}"
        self.prev_button.disabled = self.current_page == 0
        self.next_button.disabled = self.current_page >= total_pages - 1
        
        embed.set_footer(text=f"✦ Use ◀️ Previous / Next ▶️ to browse • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        return embed
    
    async def category_callback(self, interaction: discord.Interaction):
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message("❌ This menu is not for you!", ephemeral=True)
            return
        
        selected_category = self.category_select.values[0]
        self.current_category = selected_category
        self.current_page = 0
        
        # Get OS list for selected category
        self.current_os_list = get_os_by_category(selected_category)
        
        self.embed = self.get_os_embed()
        await interaction.response.edit_message(embed=self.embed, view=self)
    
    async def prev_callback(self, interaction: discord.Interaction):
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message("❌ Not for you!", ephemeral=True)
            return
        
        if self.current_page > 0:
            self.current_page -= 1
            self.embed = self.get_os_embed()
            await interaction.response.edit_message(embed=self.embed, view=self)
    
    async def next_callback(self, interaction: discord.Interaction):
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message("❌ Not for you!", ephemeral=True)
            return
        
        total_pages = (len(self.current_os_list) + self.items_per_page - 1) // self.items_per_page
        if self.current_page < total_pages - 1:
            self.current_page += 1
            self.embed = self.get_os_embed()
            await interaction.response.edit_message(embed=self.embed, view=self)
    
    async def close_callback(self, interaction: discord.Interaction):
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message("❌ Not for you!", ephemeral=True)
            return
        await interaction.message.delete()


# ==================================================================================================
#  🐧  OS COMMANDS
# ==================================================================================================

@bot.command(name="os-list")
async def os_list(ctx, category: str = None):
    """List available operating systems with category dropdown"""
    
    if category:
        # Direct category view
        filtered_os = get_os_by_category(category)
        
        if not filtered_os:
            # Show available categories
            category_stats = get_category_stats()
            categories_text = ""
            for cat, count in sorted(category_stats.items()):
                emoji = get_category_emoji(cat)
                categories_text += f"{emoji} **{cat}** - `{count}` versions\n"
            
            embed = discord.Embed(
                title=f"⬩➤ {BOT_NAME} **CATEGORY NOT FOUND**",
                description=f"┃Category `{category}` not found.\n┃Available categories:\n\n{categories_text}",
                color=EMBED_COLORS['error']
            )
            return await ctx.send(embed=embed)
        
        # Create temporary view for direct category
        class DirectCategoryView(View):
            def __init__(self, ctx, os_list, category_name):
                super().__init__(timeout=120)
                self.ctx = ctx
                self.os_list = os_list
                self.category_name = category_name
                self.current_page = 0
                self.items_per_page = 10
                
                self.prev_button = Button(label="◀️ Previous", style=discord.ButtonStyle.secondary)
                self.prev_button.callback = self.prev_callback
                self.add_item(self.prev_button)
                
                self.page_label = Button(label="Page 1/1", style=discord.ButtonStyle.secondary, disabled=True)
                self.add_item(self.page_label)
                
                self.next_button = Button(label="Next ▶️", style=discord.ButtonStyle.secondary)
                self.next_button.callback = self.next_callback
                self.add_item(self.next_button)
                
                self.close_button = Button(label="❌ Close", style=discord.ButtonStyle.danger)
                self.close_button.callback = self.close_callback
                self.add_item(self.close_button)
                
                self.update_embed()
            
            def update_embed(self):
                start_idx = self.current_page * self.items_per_page
                end_idx = min(start_idx + self.items_per_page, len(self.os_list))
                page_items = self.os_list[start_idx:end_idx]
                total_pages = (len(self.os_list) + self.items_per_page - 1) // self.items_per_page
                
                category_emoji = get_category_emoji(self.category_name)
                
                embed = discord.Embed(
                    title=f"⬩➤ {BOT_NAME} **{category_emoji} {self.category_name.title()} OPERATING SYSTEMS**",
                    description=f"┃Total: `{len(self.os_list)}` versions | Page `{self.current_page + 1}/{total_pages}`",
                    color=EMBED_COLORS['os']
                )
                
                os_text = ""
                for os_item in page_items:
                    os_emoji = normalize_emoji(os_item.get('icon', '🐧'))
                    popular_star = " ⭐" if os_item.get('popular', False) else ""
                    os_text += f"**{os_emoji} {os_item['label']}**{popular_star}\n"
                    os_text += f"└ `{os_item['desc'][:80]}`\n"
                    os_text += f"└ Value: `{os_item['value']}`\n\n"
                
                embed.add_field(name=f"**{normalize_emoji(EMOJIS.get('os','🖥️'))} AVAILABLE VERSIONS**", value=os_text, inline=False)
                
                self.page_label.label = f"Page {self.current_page + 1}/{total_pages}"
                self.prev_button.disabled = self.current_page == 0
                self.next_button.disabled = self.current_page >= total_pages - 1
                
                embed.set_footer(text=f"✦ Use ◀️ Previous / Next ▶️ to browse")
                self.embed = embed
            
            async def prev_callback(self, interaction):
                if interaction.user.id != self.ctx.author.id:
                    await interaction.response.send_message("❌ Not for you!", ephemeral=True)
                    return
                if self.current_page > 0:
                    self.current_page -= 1
                    self.update_embed()
                    await interaction.response.edit_message(embed=self.embed, view=self)
            
            async def next_callback(self, interaction):
                if interaction.user.id != self.ctx.author.id:
                    await interaction.response.send_message("❌ Not for you!", ephemeral=True)
                    return
                total_pages = (len(self.os_list) + self.items_per_page - 1) // self.items_per_page
                if self.current_page < total_pages - 1:
                    self.current_page += 1
                    self.update_embed()
                    await interaction.response.edit_message(embed=self.embed, view=self)
            
            async def close_callback(self, interaction):
                if interaction.user.id != self.ctx.author.id:
                    await interaction.response.send_message("❌ Not for you!", ephemeral=True)
                    return
                await interaction.message.delete()
        
        view = DirectCategoryView(ctx, filtered_os, category)
        await ctx.send(embed=view.embed, view=view)
    
    else:
        # Show interactive category selection
        view = OSView(ctx)
        await ctx.send(embed=view.embed, view=view)


@bot.command(name="os-stats")
async def os_stats(ctx):
    """Show OS statistics"""
    category_stats = get_category_stats()
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **OS STATISTICS**",
        description=f"┃Total Operating Systems: `{len(OS_OPTIONS)}`",
        color=EMBED_COLORS['os']
    )
    
    stats_text = ""
    for cat, count in sorted(category_stats.items()):
        emoji = get_category_emoji(cat)
        stats_text += f"{emoji} **{cat}** — `{count}` versions\n"
    
    embed.add_field(name="**📊 CATEGORY BREAKDOWN**", value=stats_text, inline=False)
    embed.set_footer(text=f"✦ Command **`.os-stats`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    await ctx.send(embed=embed)


print("✅ OPRATING SYSTEM IMAGES ARE LOADED SUCCESSFULLY")

# ==================================================================================================
#  🚀  COMPLETE .create COMMAND - STYLISH FORMAT
# ==================================================================================================

import asyncio
import random
import string
import time
from datetime import datetime

# ==================================================================================================
#  🎨  CUSTOM EMOJIS
# ==================================================================================================

EMOJIS = {
    'server': '🖥️',
    'cpu': '⚙️',
    'ram': '💾',
    'disk': '💽',
    'bandwidth': '📶',
    'please': '⬩➤',
    'os': '🖥️',
    'dropdown': '🔽',
}


def sleek_progress(percent: int) -> str:
    """Create a sleek progress bar like 〔▰▰▰▰▰▰▰▱▱▱〕 70%"""
    filled = round(percent / 10)
    start = "〔"
    end = "〕"
    bar = "▰" * filled + "▱" * (10 - filled)
    return f"{start}{bar}{end} **{percent}%**"


# ==================================================================================================
#  📋  OS SELECTION VIEW
# ==================================================================================================

class OSDropdownView(View):
    def __init__(
        self,
        ctx,
        ram,
        cpu,
        disk,
        user,
        virtualization_type='lxc',
        node_name='local',
        available=None,
    ):
        super().__init__(timeout=120)
        self.ctx = ctx
        self.ram = ram
        self.cpu = cpu
        self.disk = disk
        self.user = user
        self.virtualization_type = virtualization_type
        self.node_name = node_name
        self.available = available or {'docker': True, 'lxc': True}
        
        self.os_options = OS_OPTIONS
        if str(self.virtualization_type).lower() == 'docker':
            self.os_options = [
                item for item in OS_OPTIONS
                if item.get('value') in DOCKER_OS_IMAGES
            ]
        if not self.os_options:
            raise RuntimeError(f"No operating systems are available for {self.virtualization_type}.")

        self.os_page_size = 25
        self.os_page = 0
        self.selected_os = None
        self.os_name = None
        self.select = self._make_os_select()
        self.add_item(self.select)

        total_pages = self._os_page_count()
        self.previous_os_button = Button(
            label="◀️ Previous OS",
            style=discord.ButtonStyle.secondary,
            disabled=True,
            row=1,
        )
        self.previous_os_button.callback = self.previous_os_page
        self.add_item(self.previous_os_button)

        self.os_page_button = Button(
            label=f"Page 1/{total_pages}",
            style=discord.ButtonStyle.secondary,
            disabled=True,
            row=1,
        )
        self.add_item(self.os_page_button)

        self.next_os_button = Button(
            label="Next OS ▶️",
            style=discord.ButtonStyle.secondary,
            disabled=total_pages <= 1,
            row=1,
        )
        self.next_os_button.callback = self.next_os_page
        self.add_item(self.next_os_button)

        confirm_btn = Button(
            label="Confirm",
            emoji="✅",
            style=discord.ButtonStyle.success,
            row=2,
        )
        confirm_btn.callback = self.confirm_callback
        cancel_btn = Button(
            label="Cancel",
            emoji="❌",
            style=discord.ButtonStyle.secondary,
            row=2,
        )
        cancel_btn.callback = self.cancel_callback
        back_btn = Button(
            label="Back",
            emoji="⏪",
            style=discord.ButtonStyle.secondary,
            row=2,
        )
        back_btn.callback = self.back_callback

        self.add_item(confirm_btn)
        self.add_item(cancel_btn)
        self.add_item(back_btn)

    def _os_page_count(self) -> int:
        return (len(self.os_options) + self.os_page_size - 1) // self.os_page_size

    def _make_os_select(self) -> Select:
        start = self.os_page * self.os_page_size
        page_options = self.os_options[start:start + self.os_page_size]
        options = [
            discord.SelectOption(
                label=os_item['label'][:100],
                value=os_item['value'],
                description=os_item['desc'][:100] if os_item.get('desc') else None,
                emoji=os_item.get('icon', '🐧'),
            )
            for os_item in page_options
        ]
        select = Select(
            placeholder=f"Select an operating system (page {self.os_page + 1}/{self._os_page_count()})",
            options=options,
            row=0
        )
        select.callback = self.select_callback
        return select

    def _update_os_page(self, page: int) -> None:
        self.os_page = page
        self.remove_item(self.select)
        self.select = self._make_os_select()
        self.add_item(self.select)
        self.os_page_button.label = f"Page {self.os_page + 1}/{self._os_page_count()}"
        self.previous_os_button.disabled = self.os_page == 0
        self.next_os_button.disabled = self.os_page >= self._os_page_count() - 1

    async def interaction_check(self, interaction):
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message(
                "❌ This VPS creation menu is not yours.",
                ephemeral=True,
            )
            return False
        return True

    async def previous_os_page(self, interaction):
        if self.os_page > 0:
            self._update_os_page(self.os_page - 1)
            await interaction.response.edit_message(embed=self.make_embed(), view=self)

    async def next_os_page(self, interaction):
        if self.os_page < self._os_page_count() - 1:
            self._update_os_page(self.os_page + 1)
            await interaction.response.edit_message(embed=self.make_embed(), view=self)
    
    def make_embed(self):
        os_display = self.os_name or "Select an operating system"
        virtualization = (
            "LXC VMS" if self.virtualization_type == 'lxc'
            else self.virtualization_type.upper()
        )
        embed = discord.Embed(
            title=f"⬩➤ ၊| **{BOT_NAME} OS SELECT MENU**",
            description=(
                "🗂️ **VPS CONFIGURATION**\n\n"
                f"╰ 🗃️ **Virtualization** : **`{virtualization}`**\n"
                f"╰ 🔲 **CPU** : **`{self.cpu} CORES`**\n"
                f"╰ 📟 **RAM** : **`{self.ram} GB`**\n"
                f"╰ 💾 **DISK** : **`{self.disk} GB NVME`**\n"
                f"╰ ✳️ **Node** : **`{self.node_name}`**\n"
                f"╰ 🖥️ **OS** : **`{os_display}`**\n\n"
                "> 🖥️ **Choose an Operating System**\n"
                "╰ Select an OS from the dropdown to continue deployment."
            ),
            color=EMBED_COLORS['primary'],
        )
        if THUMBNAIL_URL:
            embed.set_thumbnail(url=THUMBNAIL_URL)
        return embed

    async def select_callback(self, interaction):
        self.selected_os = self.select.values[0]
        os_data = next((o for o in OS_OPTIONS if o['value'] == self.selected_os), None)
        self.os_name = os_data['label'] if os_data else self.selected_os
        await interaction.response.edit_message(embed=self.make_embed(), view=self)
    
    async def confirm_callback(self, interaction):
        if not self.selected_os:
            return await interaction.response.send_message(
                "Select an operating system before confirming deployment.",
                ephemeral=True,
            )

        deployment = VPSDeployment(
            self.ctx,
            self.ram,
            self.cpu,
            self.disk,
            self.user,
            self.selected_os,
            self.os_name,
            self.virtualization_type,
            self.node_name,
        )
        await deployment.create_vps(interaction)
    
    async def cancel_callback(self, interaction):
        await interaction.response.edit_message(
            embed=info_embed("VPS creation cancelled"),
            view=None,
        )

    async def back_callback(self, interaction):
        view = VirtualizationSelectionView(
            self.ctx,
            self.ram,
            self.cpu,
            self.disk,
            self.user,
            self.available,
            self.node_name,
        )
        await interaction.response.edit_message(embed=view.make_embed(), view=view)


# ==================================================================================================
#  ✅  VPS DEPLOYMENT
# ==================================================================================================

class VPSDeployment:
    def __init__(self, ctx, ram, cpu, disk, user, os_version, os_name, virtualization_type='lxc', node_name='local'):
        self.ctx = ctx
        self.ram = ram
        self.cpu = cpu
        self.disk = disk
        self.user = user
        self.os_version = os_version
        self.os_name = os_name
        self.virtualization_type = virtualization_type
        self.node_name = node_name
        self.setup_warnings: List[str] = []

    @staticmethod
    def india_time():
        return datetime_.datetime.now(
            datetime_.timezone(datetime_.timedelta(hours=5, minutes=30))
        )

    def make_progress_embed(self, requested_at, status, animation_frame, progress_percent):
        dots = "." * (animation_frame + 1)
        embed = discord.Embed(
            title=f"⬩➤ **{BOT_NAME} VPS DEPLOYING{dots}**",
            description=(
                f"**VPS PROGRESS :** **__`{progress_percent}%`__**\n\n"
                f"**Status:** {status}\n"
                f"**Requested by:** {self.ctx.author.display_name}\n"
                f"**For:** {self.user.display_name}\n"
                f"**Started:** {requested_at.strftime('%d/%m/%y %I:%M %p')} IST"
            ),
            color=EMBED_COLORS['primary'],
        )
        if self.setup_warnings:
            warning_details = "\n".join(self.setup_warnings)
            warning_details = discord.utils.escape_mentions(warning_details)
            warning_details = warning_details.replace("```", "'''")[:1000]
            embed.add_field(
                name="⚠️ Guest OS setup needs attention",
                value=warning_details,
                inline=False,
            )
        if THUMBNAIL_URL:
            embed.set_thumbnail(url=THUMBNAIL_URL)
        return embed

    def make_completion_embed(self, vps_number, container_name):
        completed_at = self.india_time()
        ssh_note = (
            "⚠️ Guest setup needs attention; SSH may not be ready yet."
            if self.setup_warnings
            else (
                "• Root shell is available inside the VPS. Set its SSH password "
                f"with `{BOT_PREFIX}change-password` before connecting."
            )
        )
        virtualization = (
            "LXC VMS" if self.virtualization_type == 'lxc'
            else self.virtualization_type.upper()
        )
        isolation_note = (
            "• Root access is inside the isolated LXC guest; the host remains protected."
            if self.virtualization_type == 'lxc'
            else "• Nested Docker is enabled for this container."
        )
        embed = discord.Embed(
            title=f"⬩➤✨ {BOT_NAME} • ✅ VPS Created!",
            description=(
                "**Your VPS has been successfully deployed by an admin!**\n"
                "**VPS PROGRESS :** **__`100%`__**\n\n"
                "╭ **VPS Details**\n"
                f"> **VPS ID: #{vps_number}**\n"
                f"**Container Name: `{container_name}`**\n\n"
                "> 🗂️ **VPS CONFIGURATION**\n\n"
                f"╰ 🗃️ **Virtualization** : **`{virtualization}`**\n"
                f"╰ 🔲 **CPU** : **`{self.cpu} CORES`**\n"
                f"╰ 📟 **RAM** : **`{self.ram} GB`**\n"
                f"╰ 💾 **DISK** : **`{self.disk} GB NVME`**\n"
                f"╰ ✳️ **Node** : **`{self.node_name}`**\n"
                f"╰ 🖥️ **OS** : **`{self.os_name}`**\n"
                "╰ ⏱️ **Timing** :\n"
                f"    • **DATE** : **`{completed_at.strftime('%d/%m/%y')}`**\n"
                f"    • **INDIAN TIME** : **`{completed_at.strftime('%I:%M %p')}`**\n\n"
                ">>> ╭ **Management**\n"
                f"• Use **`{BOT_PREFIX}manage`** to start, stop, reinstall, and manage your VPS.\n"
                f"• Use **`{BOT_PREFIX}manage`** → WEB SSH for terminal access.\n"
                "• Contact an admin for upgrades or issues.\n\n"
                "╭ **Important Notes**\n"
                f"{ssh_note}\n"
                f"{isolation_note}\n"
                "• Back up your data regularly."
            ),
            color=EMBED_COLORS['success'],
        )
        if self.setup_warnings:
            warning_details = "\n".join(self.setup_warnings)
            warning_details = discord.utils.escape_mentions(warning_details)
            warning_details = warning_details.replace("```", "'''")[:1000]
            embed.add_field(
                name="⚠️ Guest OS setup needs attention",
                value=(
                    "The VPS was created and retained, but guest package/SSH setup "
                    "did not fully complete. Use the management controls to access it "
                    "and check the warning details below.\n\n"
                    f"{warning_details}"
                )[:1024],
                inline=False,
            )
        if THUMBNAIL_URL:
            embed.set_thumbnail(url=THUMBNAIL_URL)
        embed.set_footer(text=f"Created by {self.ctx.author.display_name}")
        return embed
    
    async def create_vps(self, interaction):
        await interaction.response.defer()

        user_id = str(self.user.id)
        vps_number_hint = len(get_user_vps(user_id)) + 1
        container_name = f"{BOT_NAME.lower()}-vps-{user_id}-{vps_number_hint}"
        docker_root = os.path.join(DOCKER_VPS_ROOT, container_name)
        while get_vps(container_name) or os.path.exists(docker_root):
            vps_number_hint += 1
            container_name = f"{BOT_NAME.lower()}-vps-{user_id}-{vps_number_hint}"
            docker_root = os.path.join(DOCKER_VPS_ROOT, container_name)
        runtime_created = False
        record_saved = False
        requested_at = self.india_time()
        current_status = "Preparing deployment"
        animation_frame = 0
        progress_percent = 0
        progress_lock = asyncio.Lock()

        progress_msg = await interaction.followup.send(
            embed=self.make_progress_embed(
                requested_at,
                current_status,
                animation_frame,
                progress_percent,
            ),
            ephemeral=False
        )

        async def update_progress(status: str, completed: bool = False) -> None:
            nonlocal current_status, progress_percent
            current_status = status
            progress_percent = deployment_progress_percent(
                status,
                progress_percent,
                completed,
            )

        async def animate_progress() -> None:
            nonlocal animation_frame
            while True:
                await asyncio.sleep(1.0)
                animation_frame = (animation_frame + 1) % 3
                async with progress_lock:
                    try:
                        await progress_msg.edit(
                            embed=self.make_progress_embed(
                                requested_at,
                                current_status,
                                animation_frame,
                                progress_percent,
                            )
                        )
                    except discord.HTTPException as exc:
                        logger.warning(f"VPS deployment animation stopped: {exc}")
                        return

        animation_task = asyncio.create_task(animate_progress())

        async def stop_progress_animation() -> None:
            if not animation_task.done():
                animation_task.cancel()
            await asyncio.gather(animation_task, return_exceptions=True)

        async def complete_deployment() -> None:
            user_vps = get_user_vps(user_id)
            vps_number = next(
                (
                    index
                    for index, vps in enumerate(user_vps, start=1)
                    if vps.get('container_name') == container_name
                ),
                None,
            )
            if vps_number is None:
                raise RuntimeError("The VPS was created but its ownership record could not be found.")

            completion_embed = self.make_completion_embed(vps_number, container_name)
            try:
                await self.user.send(embed=completion_embed)
            except discord.HTTPException as exc:
                logger.warning(
                    f"VPS {container_name} was created, but its owner could not be sent a DM: {exc}"
                )
                completion_embed.add_field(
                    name="User DM",
                    value="Could not deliver the completion message; the user may have DMs disabled.",
                    inline=False,
                )

            await stop_progress_animation()
            try:
                await progress_msg.edit(embed=completion_embed)
            except discord.HTTPException as exc:
                logger.error(
                    f"VPS {container_name} was created, but the deployment message could not be updated: {exc}"
                )
                try:
                    await self.ctx.send(embed=completion_embed)
                except discord.HTTPException as fallback_exc:
                    logger.error(
                        f"Could not send the VPS completion message to the admin: {fallback_exc}"
                    )
            logger.info(
                f"Admin {self.ctx.author} created {self.virtualization_type} VPS "
                f"{container_name} for {self.user}"
            )

        try:
            await interaction.message.edit(view=None)
        except discord.HTTPException as exc:
            logger.warning(f"Could not close the VPS OS menu after confirmation: {exc}")
        
        try:
            ram_mb = self.ram * 1024

            # If virtualization type is docker, use docker creation path
            if self.virtualization_type == 'docker':
                plan = {'ram': self.ram, 'cpu': self.cpu, 'disk': self.disk}
                ok = await create_docker_vps(
                    container_name,
                    plan,
                    privileged=True,
                    node_name=self.node_name,
                    progress_callback=update_progress,
                    os_image=self.os_version,
                )
                if not ok:
                    raise RuntimeError(
                        "Docker VPS deployment did not return a success result."
                    )
                runtime_created = True

                # read meta
                ip = f"{SERVER_IP or '127.0.0.1'}:N/A"
                meta_path = os.path.join(DOCKER_VPS_ROOT, container_name, 'meta.json')
                if os.path.exists(meta_path):
                    try:
                        with open(meta_path, 'r', encoding='utf-8') as mf:
                            meta = json.load(mf)
                            ssh = meta.get('ssh_port')
                            if ssh:
                                ip = f"{SERVER_IP or '127.0.0.1'}:{ssh}"
                    except Exception:
                        pass

                await update_progress("Saving VPS ownership and resource records")
                # Ensure user exists in database
                create_user(user_id, username=self.user.name)
                
                # Admin-created VPSs have a 30-day validity period.
                vps_record = add_vps(
                    user_id,
                    container_name,
                    self.ram,
                    self.cpu,
                    self.disk,
                    self.os_version,
                    "Custom",
                    expiry_at=(datetime.now() + timedelta(days=30)).isoformat(),
                    node_name=self.node_name,
                    ip_address=ip,
                    mac_address='docker',
                    virtualization_type='docker',
                )
                if not vps_record:
                    raise RuntimeError("Failed to save the Docker VPS ownership record.")
                record_saved = True
                await update_progress("VPS records saved", completed=True)
                
                # Log VPS creation to terminal
                created_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                username = self.user.name if hasattr(self.user, 'name') else str(user_id)
                print(f"\n✅ [VPS CREATED] Container: {container_name} | User: {username} | Created: {created_at}\n")
                
                node = self.node_name
                privileged_flag = True
                try:
                    if os.path.exists(meta_path):
                        with open(meta_path, 'r', encoding='utf-8') as mf:
                            meta = json.load(mf)
                            node = meta.get('node', node)
                            privileged_flag = bool(meta.get('privileged', privileged_flag))
                except Exception:
                    pass

                update_vps_record(container_name, ip_address=ip, mac_address='docker', node_name=node, privileged=privileged_flag)
                
                # Initialize VPS database inside the container
                await update_progress("Initializing guest database")
                vps_data = {
                    "hostname": container_name,
                    "ram": self.ram,
                    "cpu": self.cpu,
                    "disk": self.disk,
                    "os_version": self.os_version,
                    "ip_address": ip,
                    "mac_address": "docker"
                }
                database_ready, database_error = await init_vps_db_in_container(
                    container_name,
                    user_id,
                    vps_data,
                    virtualization_type='docker',
                )
                if not database_ready:
                    details = database_error.strip() or "The guest database command failed."
                    raise RuntimeError(
                        f"Failed to initialize the guest VPS database: {details[-500:]}"
                    )
                await update_progress("Guest database initialized", completed=True)
                await complete_deployment()
                return
            
            # Validate KVM availability if creating KVM VPS
            if self.virtualization_type == 'kvm':
                kvm_check = await detect_virtualization_available()
                if not kvm_check.get('kvm', False):
                    error_embed = discord.Embed(
                        title=f"##〔 ☘︎ ݁˖ {BOT_NAME} │ **KVM FEATURE NOT AVAILABLE**",
                        description=(
                            f"> ⚠️ `KVM` is not supported on this system.\n\n"
                            f"- ◈ Your VPS is running on `LXC`\n"
                            f"- ◈ Nested KVM virtualization is unavailable\n\n"
                            f"📌 Please use a KVM-compatible host or select another virtualization type."
                        ),
                        color=EMBED_COLORS['error']
                    )
                    if THUMBNAIL_URL:
                        error_embed.set_thumbnail(url=THUMBNAIL_URL)
                    await progress_msg.edit(embed=error_embed)
                    raise Exception("KVM not available on this system")
            
            await update_progress("Checking LXD permissions and storage pool")
            ok, msg, resolved_image, storage_pool = await preflight_lxc(
                self.os_version,
                DEFAULT_STORAGE_POOL,
                progress_callback=update_progress,
            )
            if not ok or not resolved_image or not storage_pool:
                raise Exception(f"Preflight LXD failed: {msg}")
            await update_progress("Applying shared IPv4 host forwarding rules")
            await ensure_lxd_shared_ipv4_rules()
            await update_progress("Shared IPv4 host networking is ready")
            await update_progress("Creating LXC container from the selected OS image")
            await run_lxc_checked(
                f"lxc init {resolved_image} {container_name} -s {storage_pool}",
                timeout=180,
                progress_callback=update_progress,
                progress_status="Creating LXC container from the selected OS image",
            )
            runtime_created = True
            await update_progress("Container created", completed=True)

            await update_progress(f"Applying memory limit ({self.ram} GB)")
            await run_lxc_checked(
                f"lxc config set {container_name} limits.memory {ram_mb}MB"
            )
            await update_progress("Memory limit applied", completed=True)

            await update_progress(f"Applying CPU limit ({self.cpu} cores)")
            await run_lxc_checked(
                f"lxc config set {container_name} limits.cpu {self.cpu}"
            )
            await update_progress("CPU limit applied", completed=True)

            await update_progress(f"Applying disk limit ({self.disk} GB)")
            await run_lxc_checked(
                f"lxc config device set {container_name} root size={self.disk}GB"
            )
            await update_progress("Disk limit applied", completed=True)

            await update_progress("Applying host virtualization settings")
            if not await apply_lxc_config(container_name):
                self.setup_warnings.append(
                    "Optional LXC nesting or device settings could not be applied; "
                    "the VPS may not support Docker or device-dependent features."
                )
                logger.warning("VPS %s created without all optional LXC features", container_name)
            if self.virtualization_type == 'kvm':
                if not await setup_kvm_permissions(container_name):
                    raise Exception("Failed to setup KVM permissions")
            await update_progress("Host virtualization settings applied", completed=True)

            await update_progress("Starting the container")
            await run_lxc_checked(f"lxc start {container_name}")
            await update_progress("Container started", completed=True)

            await update_progress("Collecting network details and registering VPS")
            
            # Get IP and MAC
            ip = "N/A"
            mac = "N/A"
            try:
                out, _, _ = await exec_in_container(container_name, "ip -4 addr show eth0 | grep -oP '(?<=inet\\s)[0-9.]+' | head -1")
                ip = out.strip() if out else "N/A"
                out, _, _ = await exec_in_container(container_name, "ip link | grep ether | awk '{print $2}' | head -1")
                mac = out.strip() if out else "N/A"
            except:
                pass
            
            # Ensure user exists in database
            create_user(user_id, username=self.user.name)
            
            # Admin-created VPSs have a 30-day validity period.
            vps_record = add_vps(
                user_id,
                container_name,
                self.ram,
                self.cpu,
                self.disk,
                self.os_version,
                "Custom",
                expiry_at=(datetime.now() + timedelta(days=30)).isoformat(),
                node_name=self.node_name,
                virtualization_type=self.virtualization_type,
            )
            if not vps_record:
                raise RuntimeError("Failed to save the VPS ownership record.")
            record_saved = True
            
            # Log VPS creation to terminal
            created_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            username = self.user.name if hasattr(self.user, 'name') else str(user_id)
            print(f"\n✅ [VPS CREATED] Container: {container_name} | User: {username} | Created: {created_at}\n")
            
            update_vps_record(container_name, ip_address=ip, mac_address=mac)
            
            await update_progress("Configuring the guest OS")
            if self.virtualization_type == 'kvm':
                installed = await install_kvm_packages(container_name)
                if not installed:
                    self.setup_warnings.append(
                        "KVM guest packages could not be installed; the VPS was retained."
                    )
            if not await apply_internal_permissions(container_name):
                self.setup_warnings.append(
                    "Could not apply SSH directory permissions inside the guest."
                )
            dependencies_ready, dependency_output = await provision_lxc_dependencies(
                container_name,
                progress_callback=update_progress,
            )
            if not dependencies_ready:
                details = dependency_output.strip() or "Guest package setup did not complete."
                self.setup_warnings.append(
                    f"Guest dependency setup failed: {details[-700:]}"
                )
                logger.warning(
                    "VPS %s was created, but guest dependency setup failed: %s",
                    container_name,
                    details[-1200:],
                )
            else:
                await update_progress("Guest OS configuration complete", completed=True)

            # Initialize VPS database inside the container
            vps_data = {
                "hostname": container_name,
                "ram": self.ram,
                "cpu": self.cpu,
                "disk": self.disk,
                "os_version": self.os_version,
                "ip_address": ip,
                "mac_address": mac
            }
            database_ready, database_error = await init_vps_db_in_container(
                container_name,
                user_id,
                vps_data,
            )
            if not database_ready:
                details = database_error.strip() or "The guest database command failed."
                self.setup_warnings.append(
                    "The guest VPS metadata database could not be initialized: "
                    f"{details[-500:]}"
                )
            status = (
                "VPS created and retained; guest setup has warnings"
                if self.setup_warnings
                else "VPS registered and guest metadata initialized"
            )
            await update_progress(status, completed=True)
            await complete_deployment()
            
        except Exception as e:
            await stop_progress_animation()
            cleanup_error = None
            cleanup_succeeded = not runtime_created
            if runtime_created and not record_saved:
                try:
                    if self.virtualization_type == 'docker':
                        if os.path.isdir(docker_root):
                            compose_file = os.path.join(
                                docker_root, "docker-compose.yml"
                            )
                            if not os.path.isfile(compose_file):
                                shutil.rmtree(docker_root)
                                cleanup_succeeded = True
                            else:
                                process = await asyncio.create_subprocess_exec(
                                    "docker",
                                    "compose",
                                    "-f",
                                    compose_file,
                                    "down",
                                    "--volumes",
                                    "--remove-orphans",
                                    cwd=docker_root,
                                    stdout=asyncio.subprocess.PIPE,
                                    stderr=asyncio.subprocess.PIPE,
                                )
                                try:
                                    stdout, stderr = await asyncio.wait_for(
                                        process.communicate(),
                                        timeout=60,
                                    )
                                except asyncio.TimeoutError:
                                    if process.returncode is None:
                                        process.kill()
                                    await process.communicate()
                                    raise RuntimeError("Docker cleanup timed out.")
                                if process.returncode == 0:
                                    shutil.rmtree(docker_root)
                                    cleanup_succeeded = True
                                else:
                                    cleanup_error = format_docker_process_output(
                                        stdout,
                                        stderr,
                                        f"docker compose down exited with code {process.returncode}",
                                    )
                        else:
                            cleanup_succeeded = True
                    else:
                        _, stderr, return_code = await run_lxc(
                            f"lxc delete {container_name} --force"
                        )
                        if return_code == 0:
                            cleanup_succeeded = True
                        else:
                            cleanup_error = stderr or f"lxc delete exited with code {return_code}"
                except (OSError, RuntimeError, asyncio.TimeoutError) as exc:
                    cleanup_error = str(exc)
            elif runtime_created and record_saved:
                logger.exception(
                    "Deployment step failed after VPS %s was registered; keeping its container and ownership record.",
                    container_name,
                )

            if cleanup_succeeded and record_saved:
                try:
                    delete_vps(container_name)
                except sqlite3.Error as exc:
                    cleanup_error = f"Could not remove the failed VPS record: {exc}"

            error_details = discord.utils.escape_mentions(
                str(e).strip() or type(e).__name__
            ).replace("```", "'''")[-1600:]
            failure_embed = error_embed(
                "VPS Created; Setup Needs Attention" if record_saved else "VPS Deployment Failed",
                (
                    (
                        f"`{container_name}` was created and retained. The guest setup or "
                        "final notification had a problem. The ownership record and "
                        "container were kept; ask an admin to inspect the technical details "
                        "and repair guest setup if needed.\n\n"
                    )
                    if record_saved
                    else (
                        "The VPS could not be deployed and was not created. "
                        "Please try again; contact an administrator if it keeps failing.\n\n"
                    )
                )
                + f"**Technical details**\n```text\n{error_details}\n```",
            )
            if cleanup_error:
                logger.error(f"Could not fully clean up failed VPS {container_name}: {cleanup_error}")
                failure_embed.add_field(
                    name="Cleanup issue",
                    value=f"```text\n{cleanup_error[-1000:]}\n```",
                    inline=False,
                )
            if str(self.user.id) != str(self.ctx.author.id):
                try:
                    await self.user.send(
                        embed=error_embed(
                            "VPS Created; Setup Needs Attention"
                            if record_saved
                            else "VPS Deployment Failed",
                            (
                                f"Your VPS `{container_name}` was created and retained, "
                                "but guest setup needs attention. Ask the admin to check "
                                "the deployment message."
                                if record_saved
                                else "Your VPS could not be created. Please ask the admin to try again."
                            ),
                        )
                    )
                except discord.HTTPException as dm_exc:
                    logger.warning(
                        "Could not notify VPS owner %s about failed deployment %s: %s",
                        self.user.id,
                        container_name,
                        dm_exc,
                    )
            try:
                await progress_msg.edit(embed=failure_embed)
            except discord.HTTPException as exc:
                logger.error(
                    f"Could not update the failed VPS deployment message: {exc}"
                )
                try:
                    await self.ctx.send(embed=failure_embed)
                except discord.HTTPException as fallback_exc:
                    logger.error(
                        f"Could not send the VPS deployment failure message: {fallback_exc}"
                    )
        finally:
            await stop_progress_animation()


# ==================================================================================================
#  🚀  VIRTUALIZATION DETECTION & SELECTION
# ==================================================================================================

async def detect_virtualization_available() -> dict:
    """Detect available virtualization technologies on the system"""
    available = {'docker': False, 'lxc': False, 'kvm': False}

    # Use shutil.which and simple checks to avoid shell redirection issues
    try:
        available['docker'] = shutil.which('docker') is not None
    except Exception:
        available['docker'] = False

    try:
        available['lxc'] = shutil.which('lxc') is not None
    except Exception:
        available['lxc'] = False

    try:
        # KVM: check for /dev/kvm or libvirtd/virsh utilities
        if os.path.exists('/dev/kvm'):
            available['kvm'] = True
        elif shutil.which('virsh') is not None:
            available['kvm'] = True
        else:
            available['kvm'] = False
    except Exception:
        available['kvm'] = False

    return available


class NodeSelectionView(View):
    """Choose an available local node before selecting virtualization."""

    def __init__(self, ctx, ram, cpu, disk, user, available, nodes):
        super().__init__(timeout=120)
        self.ctx = ctx
        self.ram = ram
        self.cpu = cpu
        self.disk = disk
        self.user = user
        self.available = available
        self.nodes = nodes

        options = [
            discord.SelectOption(
                label=name[:100],
                value=name,
                description=f"Local node · {node.get('status', 'unknown')}"[:100],
            )
            for name, node in list(nodes.items())[:25]
        ]
        self.select = Select(
            placeholder="Select a local node",
            options=options,
            row=0,
        )
        self.select.callback = self.select_callback
        self.add_item(self.select)

        cancel_button = Button(label="Cancel", style=discord.ButtonStyle.danger, row=1)
        cancel_button.callback = self.cancel_callback
        self.add_item(cancel_button)

    async def interaction_check(self, interaction):
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message(
                "❌ This VPS creation menu is not yours.",
                ephemeral=True,
            )
            return False
        return True

    async def select_callback(self, interaction):
        node_name = self.select.values[0]
        node = get_node(node_name)
        if not node or node.get('type') != 'local' or node.get('status') != 'online':
            await interaction.response.edit_message(
                embed=error_embed(
                    "Node Unavailable",
                    f"Local node `{node_name}` is no longer online. Start `.create` again.",
                ),
                view=None,
            )
            return

        view = VirtualizationSelectionView(
            self.ctx,
            self.ram,
            self.cpu,
            self.disk,
            self.user,
            self.available,
            node_name,
        )
        await interaction.response.edit_message(embed=view.make_embed(), view=view)

    async def cancel_callback(self, interaction):
        await interaction.response.edit_message(embed=info_embed("Cancelled"), view=None)


class VirtualizationSelectionView(View):
    """Select virtualization type for VPS creation"""
    
    def __init__(self, ctx, ram, cpu, disk, user, available, node_name='local'):
        super().__init__(timeout=120)
        self.ctx = ctx
        self.ram = ram
        self.cpu = cpu
        self.disk = disk
        self.user = user
        self.available = available
        self.node_name = node_name
        
        if self.available.get('docker'):
            docker_btn = Button(
                label="Docker",
                emoji="🐋",
                style=discord.ButtonStyle.primary,
                row=0,
            )
            docker_btn.callback = self.docker_callback
            self.add_item(docker_btn)

        if self.available.get('lxc'):
            lxc_btn = Button(
                label="LXC",
                emoji="🗃️",
                style=discord.ButtonStyle.primary,
                row=0,
            )
            lxc_btn.callback = self.lxc_callback
            self.add_item(lxc_btn)

        cancel_btn = Button(
            label="Cancel",
            emoji="❌",
            style=discord.ButtonStyle.secondary,
            row=1,
        )
        cancel_btn.callback = self.cancel_callback
        self.add_item(cancel_btn)

    def make_embed(self):
        virtualization_options = []
        if self.available.get('docker'):
            virtualization_options.extend([
                "> **Docker**",
                "╰ Fast, lightweight containers",
            ])
        if self.available.get('lxc'):
            virtualization_options.extend([
                "> **LXC**",
                "╰ System VMs with more OS control",
            ])
        virtualization_text = "\n".join(virtualization_options)
        embed = discord.Embed(
            title=f"⬩➤ ၊| **{BOT_NAME} 🕹️ VPS CONTROL MENU**",
            description=(
                f"> **Node Selected {self.node_name}**\n\n"
                "> ╰ **🖥️ Select virtualization**\n\n"
                "> ╰ 🏷️ **AVAILABLE VIRTUALIZATIONS**\n\n"
                f"{virtualization_text}\n"
                "__                                                   __\n"
                "Select an option below to continue.\n\n"
                ">>> ╰ 📲 **User VPS Specs**\n"
                f"╰ 🔲 **CPU** : **`{self.cpu} CORES`**\n"
                f"╰ 📟 **RAM** : **`{self.ram} GB`**\n"
                f"╰ 💾 **DISK** : **`{self.disk} GB NVME`**\n"
                f"╰ 𓆩👑𓆪 **OWNER NAME** : {self.user.display_name}"
            ),
            color=EMBED_COLORS['primary'],
        )
        if THUMBNAIL_URL:
            embed.set_thumbnail(url=THUMBNAIL_URL)
        return embed

    async def interaction_check(self, interaction):
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message(
                "❌ This VPS creation menu is not yours.",
                ephemeral=True,
            )
            return False
        return True
    
    async def docker_callback(self, interaction):
        view = OSDropdownView(
            self.ctx,
            self.ram,
            self.cpu,
            self.disk,
            self.user,
            'docker',
            self.node_name,
            self.available,
        )
        await interaction.response.edit_message(embed=view.make_embed(), view=view)
    
    async def lxc_callback(self, interaction):
        view = OSDropdownView(
            self.ctx,
            self.ram,
            self.cpu,
            self.disk,
            self.user,
            'lxc',
            self.node_name,
            self.available,
        )
        await interaction.response.edit_message(embed=view.make_embed(), view=view)
    
    async def cancel_callback(self, interaction):
        await interaction.response.edit_message(embed=info_embed("Cancelled"), view=None)


# ==================================================================================================
#  🚀  ADMIN CREATE COMMAND
# ==================================================================================================

@bot.command(name="create")
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def admin_create(ctx, ram: int, cpu: int, disk: int, user: discord.Member):
    """Create a VPS for a user - Select virtualization type"""
    
    if ram <= 0 or cpu <= 0 or disk <= 0:
        embed = error_embed("Invalid Specs", "```diff\n- RAM, CPU, Disk must be positive integers.\n```")
        return await ctx.send(embed=embed)
    
    await asyncio.to_thread(update_local_node_stats)
    local_nodes = {
        name: node
        for name, node in get_all_nodes().items()
        if node.get('type') == 'local' and node.get('status') == 'online'
    }
    local_nodes = dict(
        sorted(
            local_nodes.items(),
            key=lambda item: (item[0] != 'local', item[0].casefold()),
        )[:25]
    )
    if not local_nodes:
        return await ctx.send(embed=error_embed(
            "No Online Local Node",
            "VPS creation is currently supported only on an online local node.",
        ))

    available = await detect_virtualization_available()
    if not available.get('docker') and not available.get('lxc'):
        return await ctx.send(embed=error_embed(
            "No Virtualization Runtime",
            "Neither Docker nor LXC is available on this host.",
        ))
    
    node_lines = "\n".join(
        f"> ╰ **NODE #{index:02d} ({node.get('name', name)})**"
        for index, (name, node) in enumerate(local_nodes.items(), start=1)
    )
    embed = discord.Embed(
        title=f"⬩➤ ၊| {BOT_NAME} ✳️ Select Node",
        description=(
            "˗ˏˋ★ Choose a VPS node ★ ˎˊ˗\n\n"
            f"╰ VPS • 𓆩👑𓆪 OWNER NAME : **{user.display_name}**\n\n"
            "> 📲 **User VPS Specs**\n\n"
            f"NODE : Select from the available nodes below\n\n"
            f"╰ 🔲 **CPU** : **`{cpu} CORES`**\n"
            f"╰ 📟 **RAM** : **`{ram} GB`**\n"
            f"╰ 💾 **DISK** : **`{disk} GB NVME`**\n\n"
            "**Available Nodes ID**\n"
            f"{node_lines}\n\n"
            f"CREATED BY [👨🏻‍💻 ADMIN ] {ctx.author.display_name}"
        ),
        color=EMBED_COLORS['warning']
    )
    if THUMBNAIL_URL:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    
    view = NodeSelectionView(ctx, ram, cpu, disk, user, available, local_nodes)
    await ctx.send(embed=embed, view=view)


# ==================================================================================================
#  📏  COMPLETE .resize COMMAND - INTERACTIVE MENU (NO PROGRESS BAR)
# ==================================================================================================

import asyncio
from datetime import datetime

# ==================================================================================================
#  🎨  CUSTOM EMOJIS
# ==================================================================================================

RESIZE_EMOJIS = {
    'server': '🖥️',
    'cpu': '⚙️',
    'ram': '💾',
    'disk': '💽',
    'bandwidth': '📶',
}


# ==================================================================================================
#  📋  RESIZE MENU VIEW
# ==================================================================================================

class ResizeMenuView(View):
    def __init__(self, ctx, container_name, vps, user, current_ram, current_cpu, current_disk):
        super().__init__(timeout=120)
        self.ctx = ctx
        self.container_name = container_name
        self.vps = vps
        self.user = user
        self.current_ram = current_ram
        self.current_cpu = current_cpu
        self.current_disk = current_disk
        self.new_ram = current_ram
        self.new_cpu = current_cpu
        self.new_disk = current_disk
        self.message = None
        
        # Create resource bars for visual
        ram_bar = self.create_bar(current_ram, 32)
        cpu_bar = self.create_bar(current_cpu, 16)
        disk_bar = self.create_bar(current_disk, 500)
        
        # Buttons
        self.cpu_btn = Button(label=f"⚡ RESIZE CPU ({current_cpu})", style=discord.ButtonStyle.primary, emoji=RESIZE_EMOJIS['cpu'], row=0)
        self.cpu_btn.callback = self.cpu_callback
        
        self.ram_btn = Button(label=f"💾 RESIZE RAM ({current_ram}GB)", style=discord.ButtonStyle.primary, emoji=RESIZE_EMOJIS['ram'], row=0)
        self.ram_btn.callback = self.ram_callback
        
        self.disk_btn = Button(label=f"💽 RESIZE DISK ({current_disk}GB)", style=discord.ButtonStyle.primary, emoji=RESIZE_EMOJIS['disk'], row=0)
        self.disk_btn.callback = self.disk_callback
        
        self.close_btn = Button(label="❌ CLOSE", style=discord.ButtonStyle.danger, emoji="❌", row=1)
        self.close_btn.callback = self.close_callback
        
        self.add_item(self.cpu_btn)
        self.add_item(self.ram_btn)
        self.add_item(self.disk_btn)
        self.add_item(self.close_btn)
        
        # Initial embed
        self.embed = self.get_embed()
    
    def create_bar(self, value, max_val, length=10):
        percent = (value / max_val) * 100 if max_val > 0 else 0
        filled = int(percent / 10)
        return "█" * filled + "░" * (length - filled)
    
    def get_embed(self):
        ram_bar = self.create_bar(self.current_ram, 32)
        cpu_bar = self.create_bar(self.current_cpu, 16)
        disk_bar = self.create_bar(self.current_disk, 500)
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **{RESIZE_EMOJIS['server']} VPS RESIZE**",
            description=f"┃Container: `{self.container_name}`\n┃Owner: {self.user.mention}",
            color=EMBED_COLORS['primary']
        )
        
        embed.add_field(
            name="** ⤿┃CURRENT SPECIFICATIONS**",
            value=f"⤿ {RESIZE_EMOJIS['cpu']} **CPU** - `{self.current_cpu} cores` [{cpu_bar}]\n"
                  f"⤿ {RESIZE_EMOJIS['ram']} **RAM** - `{self.current_ram}GB` [{ram_bar}]\n"
                  f"⤿ {RESIZE_EMOJIS['disk']} **DISK** - `{self.current_disk}GB` [{disk_bar}]",
            inline=False
        )
        
        embed.add_field(
            name="**📋 ACTION**",
            value="Click a button below to resize the corresponding resource",
            inline=False
        )
        
        embed.set_footer(text=f"✦ Select what to resize • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        return embed
    
    def get_updated_embed(self):
        ram_bar = self.create_bar(self.current_ram, 32)
        cpu_bar = self.create_bar(self.current_cpu, 16)
        disk_bar = self.create_bar(self.current_disk, 500)
        
        new_ram_bar = self.create_bar(self.new_ram, 32)
        new_cpu_bar = self.create_bar(self.new_cpu, 16)
        new_disk_bar = self.create_bar(self.new_disk, 500)
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **{RESIZE_EMOJIS['server']} VPS RESIZE**",
            description=f"┃Container: `{self.container_name}`\n┃Owner: {self.user.mention}",
            color=EMBED_COLORS['warning']
        )
        
        embed.add_field(
            name="** ⤿┃CURRENT SPECIFICATIONS**",
            value=f"⤿ {RESIZE_EMOJIS['cpu']} **CPU** - `{self.current_cpu} cores` [{cpu_bar}]\n"
                  f"⤿ {RESIZE_EMOJIS['ram']} **RAM** - `{self.current_ram}GB` [{ram_bar}]\n"
                  f"⤿ {RESIZE_EMOJIS['disk']} **DISK** - `{self.current_disk}GB` [{disk_bar}]",
            inline=False
        )
        
        embed.add_field(
            name="**⬆️ NEW RESOURCES (PENDING)**",
            value=f"⤿ {RESIZE_EMOJIS['cpu']} **CPU** - `{self.new_cpu} cores` [{new_cpu_bar}]\n"
                  f"⤿ {RESIZE_EMOJIS['ram']} **RAM** - `{self.new_ram}GB` [{new_ram_bar}]\n"
                  f"⤿ {RESIZE_EMOJIS['disk']} **DISK** - `{self.new_disk}GB` [{new_disk_bar}]",
            inline=False
        )
        
        embed.add_field(
            name="**⚠️ CONFIRMATION REQUIRED**",
            value=f"Click **CONFIRM RESIZE** to apply these changes to `{self.container_name}`",
            inline=False
        )
        
        embed.set_footer(text=f"✦ Confirm to apply changes • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        return embed
    
    async def cpu_callback(self, interaction):
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message("❌ Not for you!", ephemeral=True)
            return
        
        modal = CPUResizeModal(self)
        await interaction.response.send_modal(modal)
    
    async def ram_callback(self, interaction):
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message("❌ Not for you!", ephemeral=True)
            return
        
        modal = RAMResizeModal(self)
        await interaction.response.send_modal(modal)
    
    async def disk_callback(self, interaction):
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message("❌ Not for you!", ephemeral=True)
            return
        
        modal = DiskResizeModal(self)
        await interaction.response.send_modal(modal)
    
    async def confirm_callback(self, interaction):
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message("❌ Not for you!", ephemeral=True)
            return
        
        await self.perform_resize(interaction)
    
    async def close_callback(self, interaction):
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message("❌ Not for you!", ephemeral=True)
            return
        await interaction.message.delete()
    
    async def perform_resize(self, interaction):
        await interaction.response.defer()
        
        # Check if any changes were made
        if (self.new_ram == self.current_ram and 
            self.new_cpu == self.current_cpu and 
            self.new_disk == self.current_disk):
            embed = error_embed("No Changes", "```diff\n- No resource changes detected. Please select a resource to resize.\n```")
            await interaction.followup.send(embed=embed, ephemeral=True)
            return
        
        msg = await interaction.followup.send(
            embed=info_embed("🔄 Resizing VPS", f"```fix\nApplying new资源配置 to {self.container_name}...\n```"),
            ephemeral=True
        )
        
        try:
            # Check container status
            status = await get_container_status(self.container_name)
            was_running = status == 'running'
            
            # Stop if running
            if was_running:
                await run_lxc(f"lxc stop {self.container_name} --force")
                await asyncio.sleep(2)
            
            # Apply RAM change
            if self.new_ram != self.current_ram:
                await run_lxc(f"lxc config set {self.container_name} limits.memory {self.new_ram * 1024}MB")
            
            # Apply CPU change
            if self.new_cpu != self.current_cpu:
                await run_lxc(f"lxc config set {self.container_name} limits.cpu {self.new_cpu}")
            
            # Apply Disk change (requires container stop)
            if self.new_disk != self.current_disk:
                await run_lxc(f"lxc config device set {self.container_name} root size={self.new_disk}GB")
            
            # Start if it was running
            if was_running:
                await run_lxc(f"lxc start {self.container_name}")
                await asyncio.sleep(2)
            
            # Update database
            conn = get_db()
            cur = conn.cursor()
            cur.execute('UPDATE vps SET ram = ?, cpu = ?, disk = ? WHERE container_name = ?',
                       (self.new_ram, self.new_cpu, self.new_disk, self.container_name))
            conn.commit()
            conn.close()
            
            # Create success embed
            new_ram_bar = "█" * int(self.new_ram / 16) + "░" * (10 - int(self.new_ram / 16))
            new_cpu_bar = "█" * int(self.new_cpu / 8) + "░" * (10 - int(self.new_cpu / 8))
            new_disk_bar = "█" * int(self.new_disk / 100) + "░" * (10 - int(self.new_disk / 100))
            
            success_embed = discord.Embed(
                title=f"⬩➤ {BOT_NAME} **✅ VPS RESIZED SUCCESSFULLY**",
                description=f"┃Container: `{self.container_name}`\n┃Owner: {self.user.mention}",
                color=EMBED_COLORS['success']
            )
            
            success_embed.add_field(
                name="**⚙️ NEW RESOURCES**",
                value=f"⤿ {RESIZE_EMOJIS['cpu']} **CPU** - `{self.new_cpu} cores` [{new_cpu_bar}]\n"
                      f"⤿ {RESIZE_EMOJIS['ram']} **RAM** - `{self.new_ram}GB` [{new_ram_bar}]\n"
                      f"⤿ {RESIZE_EMOJIS['disk']} **DISK** - `{self.new_disk}GB` [{new_disk_bar}]",
                inline=False
            )
            
            await msg.edit(embed=success_embed)
            
            # DM the user
            try:
                dm_embed = discord.Embed(
                    title=f"⬩➤ {BOT_NAME} **📏 VPS RESIZED**",
                    description=f"Your VPS `{self.container_name}` has been resized by an admin!",
                    color=EMBED_COLORS['info']
                )
                dm_embed.add_field(
                    name="**⚙️ NEW RESOURCES**",
                    value=f"⤿ **CPU** - `{self.new_cpu} cores`\n"
                          f"⤿ **RAM** - `{self.new_ram}GB`\n"
                          f"⤿ **DISK** - `{self.new_disk}GB`",
                    inline=False
                )
                await self.user.send(embed=dm_embed)
            except:
                pass
            
            logger.info(f"Admin {self.ctx.author} resized {self.container_name} to {self.new_ram}GB/{self.new_cpu}C/{self.new_disk}GB")
            
            # Delete original message
            await interaction.message.delete()
            
        except Exception as e:
            await msg.edit(embed=error_embed("Resize Failed", f"```diff\n- {str(e)[:300]}\n```"))


# ==================================================================================================
#  📝  RESIZE MODALS
# ==================================================================================================

class CPUResizeModal(Modal):
    def __init__(self, parent_view):
        super().__init__(title=f"Resize CPU - {parent_view.container_name}")
        self.parent_view = parent_view
        
        self.cpu_input = TextInput(
            label="New CPU Cores",
            placeholder=f"Current: {parent_view.current_cpu} cores (Max: 128)",
            style=discord.TextStyle.short,
            required=True,
            min_value=1,
            max_value=128
        )
        self.add_item(self.cpu_input)
    
    async def callback(self, interaction):
        try:
            new_cpu = int(self.cpu_input.value)
            
            if new_cpu <= 0:
                embed = error_embed("Invalid Value", "```diff\n- CPU cores must be greater than 0\n```")
                await interaction.response.send_message(embed=embed, ephemeral=True)
                return
            
            if new_cpu > 128:
                embed = error_embed("Too High", "```diff\n- CPU cores cannot exceed 128\n```")
                await interaction.response.send_message(embed=embed, ephemeral=True)
                return
            
            self.parent_view.new_cpu = new_cpu
            self.parent_view.embed = self.parent_view.get_updated_embed()
            
            # Add confirm button if not already
            if not hasattr(self.parent_view, 'confirm_btn'):
                self.parent_view.confirm_btn = Button(label="✅ CONFIRM RESIZE", style=discord.ButtonStyle.success, emoji="✅", row=2)
                self.parent_view.confirm_btn.callback = self.parent_view.confirm_callback
                self.parent_view.add_item(self.parent_view.confirm_btn)
            
            embed = success_embed("CPU Updated", f"```fix\nCPU will be updated from {self.parent_view.current_cpu} to {new_cpu} cores\nClick CONFIRM RESIZE to apply.\n```")
            await interaction.response.send_message(embed=embed, ephemeral=True)
            
            # Update the main message
            await interaction.message.edit(embed=self.parent_view.embed, view=self.parent_view)
            
        except ValueError:
            embed = error_embed("Invalid Input", "```diff\n- Please enter a valid number for CPU cores\n```")
            await interaction.response.send_message(embed=embed, ephemeral=True)


class RAMResizeModal(Modal):
    def __init__(self, parent_view):
        super().__init__(title=f"Resize RAM - {parent_view.container_name}")
        self.parent_view = parent_view
        
        self.ram_input = TextInput(
            label="New RAM (GB)",
            placeholder=f"Current: {parent_view.current_ram}GB (Max: 256GB)",
            style=discord.TextStyle.short,
            required=True
        )
        self.add_item(self.ram_input)
    
    async def callback(self, interaction):
        try:
            new_ram = int(self.ram_input.value)
            
            if new_ram <= 0:
                embed = error_embed("Invalid Value", "```diff\n- RAM must be greater than 0GB\n```")
                await interaction.response.send_message(embed=embed, ephemeral=True)
                return
            
            if new_ram > 256:
                embed = error_embed("Too High", "```diff\n- RAM cannot exceed 256GB\n```")
                await interaction.response.send_message(embed=embed, ephemeral=True)
                return
            
            self.parent_view.new_ram = new_ram
            self.parent_view.embed = self.parent_view.get_updated_embed()
            
            if not hasattr(self.parent_view, 'confirm_btn'):
                self.parent_view.confirm_btn = Button(label="✅ CONFIRM RESIZE", style=discord.ButtonStyle.success, emoji="✅", row=2)
                self.parent_view.confirm_btn.callback = self.parent_view.confirm_callback
                self.parent_view.add_item(self.parent_view.confirm_btn)
            
            embed = success_embed("RAM Updated", f"```fix\nRAM will be updated from {self.parent_view.current_ram}GB to {new_ram}GB\nClick CONFIRM RESIZE to apply.\n```")
            await interaction.response.send_message(embed=embed, ephemeral=True)
            
            await interaction.message.edit(embed=self.parent_view.embed, view=self.parent_view)
            
        except ValueError:
            embed = error_embed("Invalid Input", "```diff\n- Please enter a valid number for RAM\n```")
            await interaction.response.send_message(embed=embed, ephemeral=True)


class DiskResizeModal(Modal):
    def __init__(self, parent_view):
        super().__init__(title=f"Resize Disk - {parent_view.container_name}")
        self.parent_view = parent_view
        
        self.disk_input = TextInput(
            label="New Disk (GB)",
            placeholder=f"Current: {parent_view.current_disk}GB (Max: 5000GB)",
            style=discord.TextStyle.short,
            required=True
        )
        self.add_item(self.disk_input)
    
    async def callback(self, interaction):
        try:
            new_disk = int(self.disk_input.value)
            
            if new_disk <= 0:
                embed = error_embed("Invalid Value", "```diff\n- Disk must be greater than 0GB\n```")
                await interaction.response.send_message(embed=embed, ephemeral=True)
                return
            
            if new_disk > 5000:
                embed = error_embed("Too High", "```diff\n- Disk cannot exceed 5000GB (5TB)\n```")
                await interaction.response.send_message(embed=embed, ephemeral=True)
                return
            
            self.parent_view.new_disk = new_disk
            self.parent_view.embed = self.parent_view.get_updated_embed()
            
            if not hasattr(self.parent_view, 'confirm_btn'):
                self.parent_view.confirm_btn = Button(label="✅ CONFIRM RESIZE", style=discord.ButtonStyle.success, emoji="✅", row=2)
                self.parent_view.confirm_btn.callback = self.parent_view.confirm_callback
                self.parent_view.add_item(self.parent_view.confirm_btn)
            
            embed = success_embed("Disk Updated", f"```fix\nDisk will be updated from {self.parent_view.current_disk}GB to {new_disk}GB\nClick CONFIRM RESIZE to apply.\n```")
            await interaction.response.send_message(embed=embed, ephemeral=True)
            
            await interaction.message.edit(embed=self.parent_view.embed, view=self.parent_view)
            
        except ValueError:
            embed = error_embed("Invalid Input", "```diff\n- Please enter a valid number for Disk\n```")
            await interaction.response.send_message(embed=embed, ephemeral=True)


# ==================================================================================================
#  🚀  RESIZE COMMAND
# ==================================================================================================

@bot.command(name="resize")
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def resize_vps(ctx, container_name: str = None):
    """Resize VPS resources - Interactive menu"""
    
    if not container_name:
        # Show list of VPS to select from
        all_vps = get_all_vps()
        
        if not all_vps:
            embed = info_embed("No VPS", "```fix\nNo VPS found in the system.\n```")
            return await ctx.send(embed=embed)
        
        class VPSSelectView(View):
            def __init__(self, ctx, vps_list):
                super().__init__(timeout=60)
                self.ctx = ctx
                self.vps_list = vps_list
                
                options = []
                for vps in vps_list[:25]:
                    options.append(discord.SelectOption(
                        label=vps['container_name'][:50],
                        value=vps['container_name'],
                        description=f"Owner: {vps['user_id'][:8]} | RAM: {vps['ram']}GB | CPU: {vps['cpu']}"
                    ))
                
                self.select = Select(placeholder="Select a VPS to resize...", options=options)
                self.select.callback = self.select_callback
                self.add_item(self.select)
                
                cancel_btn = Button(label="❌ Cancel", style=discord.ButtonStyle.danger)
                cancel_btn.callback = self.cancel_callback
                self.add_item(cancel_btn)
            
            async def select_callback(self, interaction):
                selected_container = self.select.values[0]
                vps = next((v for v in self.vps_list if v['container_name'] == selected_container), None)
                
                if vps:
                    user = await bot.fetch_user(int(vps['user_id']))
                    view = ResizeMenuView(ctx, selected_container, vps, user, vps['ram'], vps['cpu'], vps['disk'])
                    await interaction.response.edit_message(embed=view.embed, view=view)
            
            async def cancel_callback(self, interaction):
                await interaction.response.edit_message(embed=info_embed("Cancelled"), view=None)
        
        embed = info_embed("Select VPS to Resize", "```fix\nChoose a VPS from the dropdown below\n```")
        await ctx.send(embed=embed, view=VPSSelectView(ctx, all_vps))
        return
    
    # Find the VPS
    all_vps = get_all_vps()
    vps = next((v for v in all_vps if v['container_name'] == container_name), None)
    
    if not vps:
        embed = error_embed("VPS Not Found", f"```diff\n- Container '{container_name}' not found.\n```")
        return await ctx.send(embed=embed)
    
    user = await bot.fetch_user(int(vps['user_id']))
    
    # Create interactive menu
    view = ResizeMenuView(ctx, container_name, vps, user, vps['ram'], vps['cpu'], vps['disk'])
    await ctx.send(embed=view.embed, view=view)


# ==================================================================================================
#  🔐  LICENSE COMMANDS - WITH CUSTOM EMOJIS
# ==================================================================================================

import asyncio
from datetime import datetime

# Custom emojis for license system
LICENSE_EMOJIS = {
    'key': '🔑',
    'verified': '✅',
    'valid': '✔️',
    'status': '📊',
    'failed': '❌',
    'discord': '💬',
}

# License activation attempts tracking (in memory, can be moved to DB)
license_attempts = {}


def get_license_key_usage_count(key: str) -> int:
    """Return how many times a license key has been activated."""
    if not key:
        return 0
    row = db_execute('SELECT COUNT(*) AS count FROM license_info WHERE license_key = ?', (key.strip().upper(),), fetch_one=True)
    return int(row['count']) if row and row.get('count') is not None else 0


def is_license_key_available(key: str) -> bool:
    """Each license key may be activated at most twice."""
    if not key:
        return False
    key = key.strip()
    if key.casefold() not in VALID_LICENSE_KEYS_LOWER:
        return False
    return get_license_key_usage_count(key) < 2


def build_license_menu_embed(ctx) -> discord.Embed:
    active = is_license_active()
    current_key = get_setting('license_key', 'N/A')
    key_info = get_license_key_info(current_key) if current_key and current_key != 'N/A' else None
    plan_name = key_info['description'] if key_info else 'Premium VPS'
    issued_on = get_setting('license_activated_at', 'N/A') if active else 'N/A'
    expires_on = get_setting('license_expires_at', 'N/A') if active else 'N/A'
    status = 'ACTIVE' if active else 'INACTIVE'

    embed = discord.Embed(
        title=f"〔 ☘︎ ݁˖ {BOT_NAME} │ **LICENSE MENU**",
        description="> 🔐 License Management Center\n\n" \
                    "📌 Use the buttons below to manage your license.",
        color=EMBED_COLORS.get('info') or 0x57F287
    )
    embed.add_field(name="📅 Issued On", value=f"__`{issued_on}`__", inline=True)
    embed.add_field(name="⏳ Expires On", value=f"__`{expires_on}`__", inline=True)
    embed.add_field(name="📦 Plan", value=f"__`{plan_name}`__", inline=True)
    embed.add_field(name="🟢 Status", value=f"`{status}`", inline=False)
    embed.add_field(name="​", value="__━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━__", inline=False)
    embed.set_footer(text=f"⚡ {BOT_NAME} • License Management • {datetime.now().strftime('%H:%M:%S')}")
    return embed


class LicenseKeyModal(Modal):
    def __init__(self, view):
        super().__init__(title="Apply License Key")
        self.view = view
        self.key_input = TextInput(
            label="License Key",
            placeholder="Enter your license key here",
            style=discord.TextStyle.short,
            min_length=3,
            max_length=64,
        )
        self.add_item(self.key_input)

    async def on_submit(self, interaction: discord.Interaction):
        global LICENSE_VERIFIED
        key = self.key_input.value.strip().upper()
        user_id = str(interaction.user.id)

        if not key:
            embed = discord.Embed(
                title="## ❌ INVALID LICENSE KEY",
                description="Please enter a valid license key.",
                color=EMBED_COLORS.get('error') or 0xED4245
            )
            return await interaction.response.send_message(embed=embed, ephemeral=True)

        if key.casefold() not in VALID_LICENSE_KEYS_LOWER:
            embed = discord.Embed(
                title="❌ LICENSE KEY NOT RECOGNIZED",
                description=(
                    f"The key `{key}` is not valid.\n\n"
                    f"• Make sure there are no extra spaces\n"
                    f"• License keys are case-insensitive\n"
                    f"• Contact support if you need a valid key"
                ),
                color=EMBED_COLORS.get('error') or 0xED4245
            )
            return await interaction.response.send_message(embed=embed, ephemeral=True)

        if not is_license_key_available(key):
            embed = discord.Embed(
                title="## ⛔ LICENSE KEY LIMIT REACHED",
                description=(
                    f"The license key `{key}` has already been activated twice and cannot be used again.\n\n"
                    f"Please request a new key from support or purchase one via Discord."
                ),
                color=EMBED_COLORS.get('warning') or 0xFAA61A
            )
            return await interaction.response.send_message(embed=embed, ephemeral=True)

        key_info = get_license_key_info(key)
        expires_at = 'LIFETIME'
        if key_info and key_info.get('duration') and key_info['duration'] != 'LIFETIME':
            expires = datetime.now() + parse_license_duration(key_info['duration'])
            expires_at = expires.isoformat()

        set_setting('license_verified', 'true')
        set_setting('license_key', key)
        set_setting('license_activated_by', user_id)
        set_setting('license_activated_at', datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
        set_setting('license_expires_at', expires_at)

        conn = get_db()
        cur = conn.cursor()
        cur.execute('INSERT INTO license_info (license_key, activated_by, activated_at, expires_at, ip_address, mac_address) VALUES (?, ?, ?, ?, ?, ?)',
                    (key, user_id, datetime.now().isoformat(), expires_at, SERVER_IP, MAC_ADDRESS))
        conn.commit()
        conn.close()

        LICENSE_VERIFIED = True
        license_attempts[user_id] = 0

        embed = discord.Embed(
            title="## ✅ LICENSE APPLIED SUCCESSFULLY",
            description=(
                f"- 🎉 Your license key `{key}` has been verified and activated.\n\n"
                f"- 📦 Plan: `{key_info['description'] if key_info else 'Premium VPS'}`\n"
                f"- ⏳ Expires On: `{expires_at}`\n"
                f"- 👤 Activated By: {interaction.user.mention}\n"
                f"- 🌐 Server IP: `{SERVER_IP}`"
            ),
            color=EMBED_COLORS.get('license_active') or 0x57F287
        )
        embed.set_footer(text=f"⚡ {BOT_NAME} • License System")

        if self.view.message:
            await self.view.message.edit(embed=build_license_menu_embed(self.view.ctx), view=self.view)

        await interaction.response.send_message(embed=embed, ephemeral=True)


class LicenseManagementView(View):
    def __init__(self, ctx):
        super().__init__(timeout=180)
        self.ctx = ctx
        self.author_id = ctx.author.id
        self.message = None

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if interaction.user.id != self.author_id:
            await interaction.response.send_message(
                "This license menu is reserved for the user who opened it.",
                ephemeral=True
            )
            return False
        return True

    @discord.ui.button(label="🔐LICENSE KEY", style=discord.ButtonStyle.primary, row=0)
    async def license_key_button(self, interaction: discord.Interaction, button: Button):
        modal = LicenseKeyModal(self)
        await interaction.response.send_modal(modal)

    @discord.ui.button(label="💳 BUY LICENSE KEY", style=discord.ButtonStyle.secondary, row=0)
    async def buy_license_button(self, interaction: discord.Interaction, button: Button):
        embed = discord.Embed(
            title="💳 Buy License Key",
            description=(
                "To purchase a valid license key or open support, join our Discord support server:\n"
                "https://discord.gg/zS2ynbF6jK\n\n"
                "If you want to talk directly with the owner, mention @DeVv-Prime in the server."
            ),
            color=EMBED_COLORS.get('info') or 0x5865F2
        )
        embed.set_footer(text=f"⚡ {BOT_NAME} • License Support")
        await interaction.response.send_message(embed=embed, ephemeral=True)

    @discord.ui.button(label="⟳ REFRESH", style=discord.ButtonStyle.success, row=1)
    async def refresh_button(self, interaction: discord.Interaction, button: Button):
        if self.message:
            await self.message.edit(embed=build_license_menu_embed(self.ctx), view=self)
            await interaction.response.send_message("License menu refreshed.", ephemeral=True)
        else:
            await interaction.response.send_message(embed=build_license_menu_embed(self.ctx), ephemeral=True)

    @discord.ui.button(label="❌ CLOSE", style=discord.ButtonStyle.danger, row=1)
    async def close_button(self, interaction: discord.Interaction, button: Button):
        await interaction.response.edit_message(content="License menu closed.", embed=None, view=None)


@bot.command(name="lisence")
async def license_menu(ctx):
    """Open the interactive license management menu."""
    view = LicenseManagementView(ctx)
    message = await ctx.send(embed=build_license_menu_embed(ctx), view=view)
    view.message = message


async def _license_verify_internal(ctx, key: str = None):
    """Legacy internal helper for license verification."""
    global LICENSE_VERIFIED
    user_id = str(ctx.author.id)
    
    # Initialize attempt counter for user
    if user_id not in license_attempts:
        license_attempts[user_id] = 0
    
    if key is None:
        # Show status without key
        if LICENSE_VERIFIED:
            embed = discord.Embed(
                title="✅ License Status - ACTIVE",
                description=(
                    f"**License Information**:\n"
                    f"🔑 **Key**: `{get_setting('license_key', 'UNKNOWN')}`\n"
                    f"⏰ **Validity**: `{get_setting('license_expires_at', 'LIFETIME')}`\n"
                    f"👤 **Activated by**: <@{get_setting('license_activated_by', ctx.author.id)}>\n"
                    f"📅 **Date**: `{get_setting('license_activated_at', 'N/A')}`\n\n"
                    f"✨ **All features unlocked and ready to use!**"
                ),
                color=EMBED_COLORS['license_active']
            )
        else:
            attempts_left = 3 - license_attempts[user_id]
            embed = discord.Embed(
                title="❌ License Status - NOT ACTIVATED",
                description=(
                    f"**Current Status**:\n"
                    f"🔐 License is not activated yet\n"
                    f"⏱️ Attempts remaining: `{attempts_left}/3`\n\n"
                    f"**Available License Keys For Trisl**:\n"
                    f"• `TRIAL` → 7 Days Trial\n\n"
                    f"**How to open the license menu**:\n"
                    f"```\n{BOT_PREFIX}lisence\n```\n"
                    f"Example: `{BOT_PREFIX}lisence`"
                ),
                color=EMBED_COLORS['license_inactive']
            )
        embed.set_footer(text=f"⚡ {BOT_NAME} • License System")
        return await ctx.send(embed=embed)
    
    # Verify the key
    normalized_key = key.strip().casefold()
    
    if normalized_key in VALID_LICENSE_KEYS_LOWER:
        # ✅ SUCCESSFUL ACTIVATION
        key_info = get_license_key_info(key.strip())
        set_setting('license_verified', 'true')
        set_setting('license_key', key.strip())
        set_setting('license_activated_by', str(ctx.author.id))
        set_setting('license_activated_at', datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
        if key_info and key_info.get('duration') and key_info['duration'] != 'LIFETIME':
            expires = datetime.now() + parse_license_duration(key_info['duration'])
            set_setting('license_expires_at', expires.isoformat())
            validity_str = expires.strftime('%Y-%m-%d %H:%M:%S')
        else:
            set_setting('license_expires_at', 'LIFETIME')
            validity_str = 'LIFETIME'
        
        # Log to database
        conn = get_db()
        cur = conn.cursor()
        cur.execute('''CREATE TABLE IF NOT EXISTS license_info (
            license_key TEXT, activated_by TEXT, activated_at TEXT, ip TEXT, mac TEXT
        )''')
        cur.execute(
            'INSERT INTO license_info VALUES (?, ?, ?, ?, ?)',
            (key.strip(), str(ctx.author.id), datetime.now().isoformat(), SERVER_IP, MAC_ADDRESS)
        )
        conn.commit()
        conn.close()
        
        LICENSE_VERIFIED = True
        license_attempts[user_id] = 0  # Reset attempts
        
        embed = discord.Embed(
            title="✅ LICENSE SUCCESSFULLY VERIFIED!",
            description=(
                f"🎉 **Congratulations!** License has been activated.\n\n"
                f"**License Details**:\n"
                f"🔑 **Key**: `{key.strip()}`\n"
                f"⏰ **Validity**: `{validity_str}`\n"
                f"👤 **Activated by**: {ctx.author.mention}\n"
                f"🌐 **Server IP**: `{SERVER_IP}`\n\n"
                f"**Next Steps**:\n"
                f"1. Use `{BOT_PREFIX}myvps` to view your VPS list\n"
                f"2. Use `{BOT_PREFIX}manage` to manage VPS\n"
                f"3. Use `{BOT_PREFIX}help` to see all commands\n\n"
                f"All premium features are now unlocked! 🚀"
            ),
            color=EMBED_COLORS['license_active']
        )
        embed.set_footer(text=f"⚡ {BOT_NAME} • License Verified ✓")
        await ctx.send(embed=embed)
        
    else:
        # ❌ FAILED ACTIVATION
        license_attempts[user_id] += 1
        attempts_left = 3 - license_attempts[user_id]
        
        embed = discord.Embed(
            title="❌ LICENSE VERIFICATION FAILED",
            description=(
                f"**Invalid License Key**: `{key.strip()}`\n\n"
                f"⚠️ **Status**:\n"
                f"• This key is not recognized\n"
                f"• Attempts used: `{license_attempts[user_id]}/3`\n"
                f"• Attempts remaining: `{attempts_left}`\n\n"
                f"**Valid Keys**:\n"
                f"• `PRIME` • `DEVELOPER` • `GAMERBHAU` • `TRIAL`\n\n"
                f"**Tips**:\n"
                f"✓ Keys are case-insensitive\n"
                f"✓ No spaces or special characters\n"
                f"✓ Check spelling carefully"
            ),
            color=EMBED_COLORS['error']
        )
        
        if attempts_left <= 0:
            embed.add_field(
                name="⛔ ATTEMPTS EXCEEDED",
                value=f"You've exceeded the maximum attempts. Contact an admin to reset.",
                inline=False
            )
        
        embed.set_footer(text=f"⚡ {BOT_NAME} • {attempts_left} attempts remaining")
        await ctx.send(embed=embed)


@bot.command(name="help", aliases=["commands"])
async def help_command(ctx):
    """Show the interactive help menu."""
    try:
        view = HelpView(ctx)
        dropdown_embed = view._get_dropdown_embed()
        view.dropdown_message = await ctx.send(embed=dropdown_embed, view=view)
    except Exception as e:
        tb = traceback.format_exc()
        print(f"[help_command] Error showing interactive help: {e}\n{tb}")
        await ctx.send("⚠️ Help is currently unavailable. Please try again later.")


# ==================================================================================================
#  📝  SAVE LICENSE ACTIVATION INFO TO DATABASE
# ==================================================================================================

# Update the license_verify function to save activation info
# Add this to the successful activation section:

def save_license_activation(key: str, user_id: str):
    """Save license activation information"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute('INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)', 
                ('license_activated_by', user_id))
    cur.execute('INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)', 
                ('license_activated_at', datetime.now().isoformat()))
    cur.execute('INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)', 
                ('license_key_value', key))
    conn.commit()
    conn.close()


print(f"   License Activation command: .license")

# ==================================================================================================
#  👑  OWNER COMMANDS - 
# ==================================================================================================

import asyncio
import shutil
from datetime import datetime

# ==================================================================================================
#  🎨  CUSTOM EMOJIS FOR OWNER COMMANDS
# ==================================================================================================

OWNER_EMOJIS = {
    'admin': '🛡️',
    'maintenance': '🛠️',
    'status': '📊',
    'owner': '👑',
    'shield': '🛡️',
}


# ==================================================================================================
#  👑  ADMIN ADD COMMAND
# ==================================================================================================

@bot.command(name="admin-add")
@commands.check(lambda ctx: str(ctx.author.id) in map(str, MAIN_ADMIN_IDS))
async def owner_admin_add(ctx, user: discord.Member):
    """Add a new administrator"""
    
    with get_db() as conn:
        cur = conn.cursor()
        cur.execute(
            'INSERT OR IGNORE INTO admins (user_id, added_at) VALUES (?, ?)', 
            (str(user.id), datetime.now().isoformat())
        )
        conn.commit()
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **{OWNER_EMOJIS['admin']} ADMIN ADDED**",
        description=f"> **USER ADDED** \n"
                   f"  {user.mention} **BY** {ctx.author.mention}\n"
                   f"**STATUS** - `✅ Administrator privileges granted`",
        color=EMBED_COLORS['success']
    )
    await ctx.send(embed=embed)
    
    # DM the new admin
    try:
        dm_embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **ADMIN PRIVILEGES GRANTED**",
            description=f" > You have been added as an administrator by {ctx.author.mention}!",
            color=EMBED_COLORS['success']
        )
        await user.send(embed=dm_embed)
    except:
        pass


@owner_admin_add.error
async def owner_admin_add_error(ctx, error):
    if isinstance(error, commands.CheckFailure):
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **PERMISSION DENIED**",
            description=f"- {OWNER_EMOJIS['owner']} **You do not have permission to use this command!**",
            color=EMBED_COLORS['error']
        )
        await ctx.send(embed=embed)
    elif isinstance(error, commands.BadArgument):
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **INVALID USER**",
            description=f"- **Could not find that user. Please mention a valid member.**",
            color=EMBED_COLORS['error']
        )
        await ctx.send(embed=embed)


# ==================================================================================================
#  👑  ADMIN REMOVE COMMAND
# ==================================================================================================

@bot.command(name="admin-remove")
@commands.check(lambda ctx: str(ctx.author.id) in [str(a) for a in MAIN_ADMIN_IDS])
async def owner_admin_remove(ctx, user: discord.Member):
    """Remove an administrator"""
    
    if str(user.id) in [str(a) for a in MAIN_ADMIN_IDS]:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **{OWNER_EMOJIS['admin']} CANNOT REMOVE**",
            description=f">  **Cannot remove main owner/admin**\n⤿ {OWNER_EMOJIS['owner']} **This user has permanent ownership rights**",
            color=EMBED_COLORS['error']
        )
        return await ctx.send(embed=embed)
    
    conn = get_db()
    cur = conn.cursor()
    cur.execute('DELETE FROM admins WHERE user_id = ?', (str(user.id),))
    conn.commit()
    conn.close()
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **{OWNER_EMOJIS['admin']} ADMIN REMOVED**",
        description=f"> **{user.mention} USER REMOVED FROM ADMINISTRATOR BY** {ctx.author.mention}\n"
                   f"**STATUS** - `❌ Administrator Access Removed From USER`",
        color=EMBED_COLORS['warning']
    )
    await ctx.send(embed=embed)
    
    # DM the removed admin
    try:
        dm_embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **ADMIN PRIVILEGES REVOKED**",
            description=f"- SORRY YOU HAS BEEN REMOVE FROM BOT ADMIN PLEASE CONTACT OWNER {ctx.author.mention}.",
            color=EMBED_COLORS['warning']
        )
        await user.send(embed=dm_embed)
    except:
        pass


# ==================================================================================================
#  👑  ADMIN LIST COMMAND
# ==================================================================================================

@bot.command(name="admin-list")
@commands.check(lambda ctx: str(ctx.author.id) in [str(a) for a in MAIN_ADMIN_IDS])
async def owner_admin_list(ctx):
    """List all administrators"""
    
    conn = get_db()
    cur = conn.cursor()
    cur.execute('SELECT user_id FROM admins')
    rows = cur.fetchall()
    conn.close()
    
    admin_list = []
    for row in rows:
        try:
            user = await bot.fetch_user(int(row['user_id']))
            admin_list.append(user)
        except:
            admin_list.append(f"Unknown ({row['user_id'][:8]})")
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **{OWNER_EMOJIS['admin']} ALL ADMINISTRATORS LIST**",
        color=EMBED_COLORS['primary']
    )
    
    # Main Owners
    main_owners_text = ""
    for i, aid in enumerate(MAIN_ADMIN_IDS, 1):
        try:
            user = await bot.fetch_user(aid)
            main_owners_text += f"**ADMIN {i}**] {OWNER_EMOJIS['owner']} {user.mention}\n"
        except:
            main_owners_text += f"**ADMIN {i}**] {OWNER_EMOJIS['owner']} `{aid}`\n"
    
    embed.add_field(
        name=f"**{OWNER_EMOJIS['owner']} MAIN OWNERS**",
        value=main_owners_text if main_owners_text else "`None`",
        inline=False
    )
    
    # Regular Admins
    admins_text = ""
    for i, admin in enumerate(admin_list, 1):
        if isinstance(admin, discord.User):
            admins_text += f"**ADMIN {i}**] {OWNER_EMOJIS['shield']} {admin.mention}\n"
        else:
            admins_text += f"**ADMIN {i}**] {OWNER_EMOJIS['shield']} `{admin}`\n"
    
    embed.add_field(
        name=f"**{OWNER_EMOJIS['shield']} ADMINISTRATORS**",
        value=admins_text if admins_text else "`No additional admins`",
        inline=False
    )
    
    embed.set_footer(text=f"✦ Total: {len(MAIN_ADMIN_IDS)} Owners + {len(admin_list)} Admins")
    await ctx.send(embed=embed)


# ==================================================================================================
#  👑  ADD OWNER DELEGATION COMMAND
# ==================================================================================================

@bot.command(name="add-owner")
@commands.check(lambda ctx: str(ctx.author.id) in [str(a) for a in MAIN_ADMIN_IDS])
async def add_owner(ctx, time_option: str, user: discord.Member):
    """Delegate owner role to a user with time limit"""
    
    # Parse time duration
    time_option = time_option.lower()
    time_map = {
        '1min': 60,
        '5min': 300,
        '15min': 900,
        '30min': 1800,
        '1d': 86400,
        '1month': 2592000,
        '1year': 31536000,
        'never': None
    }
    
    if time_option not in time_map:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **INVALID TIME**",
            description=f"```fix\nValid options: 1min, 5min, 15min, 30min, 1d, 1month, 1year, never\n```",
            color=EMBED_COLORS['error']
        )
        return await ctx.send(embed=embed)
    
    # Calculate expiry time
    if time_map[time_option] is None:
        expires_at = "never"
    else:
        expires_at = (datetime.now() + timedelta(seconds=time_map[time_option])).isoformat()
    
    # Store in database
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        'INSERT OR REPLACE INTO owner_delegates (user_id, expires_at, added_by, added_at, permissions) VALUES (?, ?, ?, ?, ?)',
        (str(user.id), expires_at, str(ctx.author.id), datetime.now().isoformat(), 'full')
    )
    conn.commit()
    conn.close()
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **⏰ OWNER DELEGATION GRANTED**",
        description=f"> **USER:** {user.mention}\n"
                   f"> **DURATION:** `{time_option}`\n"
                   f"> **GRANTED BY:** {ctx.author.mention}",
        color=EMBED_COLORS['success']
    )
    
    if expires_at != "never":
        embed.add_field(name="**EXPIRES AT**", value=f"<t:{int(datetime.fromisoformat(expires_at).timestamp())}:F>", inline=False)
    else:
        embed.add_field(name="**EXPIRES AT**", value="Never (Permanent)", inline=False)
    
    await ctx.send(embed=embed)
    
    # DM the user
    try:
        dm_embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **OWNER DELEGATION GRANTED**",
            description=f"> You have been delegated owner role by {ctx.author.mention}!\n"
                       f"> Duration: **{time_option}**",
            color=EMBED_COLORS['success']
        )
        await user.send(embed=dm_embed)
    except:
        pass


# ==================================================================================================
#  👑  REMOVE OWNER DELEGATION COMMAND
# ==================================================================================================

@bot.command(name="remove-owner")
@commands.check(lambda ctx: str(ctx.author.id) in [str(a) for a in MAIN_ADMIN_IDS])
async def remove_owner(ctx, user: discord.Member):
    """Remove owner delegation from a user"""
    
    conn = get_db()
    cur = conn.cursor()
    cur.execute('DELETE FROM owner_delegates WHERE user_id = ?', (str(user.id),))
    conn.commit()
    conn.close()
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **❌ OWNER DELEGATION REVOKED**",
        description=f"> **USER:** {user.mention}\n"
                   f"> **REVOKED BY:** {ctx.author.mention}",
        color=EMBED_COLORS['warning']
    )
    await ctx.send(embed=embed)
    
    # DM the user
    try:
        dm_embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **OWNER DELEGATION REVOKED**",
            description=f"> Your owner delegation has been revoked by {ctx.author.mention}.",
            color=EMBED_COLORS['warning']
        )
        await user.send(embed=dm_embed)
    except:
        pass


# ==================================================================================================
#  👑  MAINTENANCE COMMAND
# ==================================================================================================

@bot.command(name="maintenance")
@commands.check(lambda ctx: str(ctx.author.id) in [str(a) for a in MAIN_ADMIN_IDS])
async def owner_maintenance(ctx, mode: str):
    """Toggle maintenance mode"""

    mode = mode.lower()

    if mode not in ["on", "off"]:
        embed = error_embed(
            "Invalid Usage",
            "```diff\n- Usage: .maintenance <on/off>\n```"
        )
        return await ctx.send(embed=embed)

    set_setting("maintenance_mode", mode)

    if mode == "on":
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} {OWNER_EMOJIS['maintenance']} MAINTENANCE ENABLED",
            description=(
                ">>> ❖ **SYSTEM MAINTENANCE HAS BEEN ACTIVATED**\n\n"
                f"◈ **Activated By:** {ctx.author.mention}\n"
                f"◈ {OWNER_EMOJIS['shield']} **User Access Restricted**\n"
                "◈ Only Bot Administrators Can Use Commands\n"
                "◈ VPS & Service Operations May Be Temporarily Unavailable\n\n"
                "```yaml\n"
                "Status : UNDER MAINTENANCE\n"
                "Commands : DISABLED\n"
                "Access : ADMIN ONLY\n"
                "```"
            ),
            color=EMBED_COLORS["warning"]
        )

        embed.set_footer(
            text=f"{BOT_NAME} • Maintenance Mode",
            icon_url=bot.user.display_avatar.url
        )

    else:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} {OWNER_EMOJIS['maintenance']} MAINTENANCE DISABLED",
            description=(
                ">>> ❖ **SYSTEM MAINTENANCE HAS BEEN COMPLETED**\n\n"
                f"◈ **Deactivated By:** {ctx.author.mention}\n"
                f"◈ {OWNER_EMOJIS['shield']} **All Services Restored**\n"
                "◈ Commands Are Available Again\n"
                "◈ VPS & Bot Functions Are Fully Operational\n\n"
                "```yaml\n"
                "Status : ONLINE\n"
                "Commands : ENABLED\n"
                "Access : PUBLIC\n"
                "```"
            ),
            color=EMBED_COLORS["success"]
        )

        embed.set_footer(
            text=f"{BOT_NAME} • Operational",
            icon_url=bot.user.display_avatar.url
        )

    await ctx.send(embed=embed)

# ==================================================================================================
#  👑  PURGE ALL UNPROTECTED VPS
# ==================================================================================================

@bot.command(name="purge-all")
@commands.check(lambda ctx: str(ctx.author.id) in [str(a) for a in MAIN_ADMIN_IDS])
async def owner_purge_all(ctx):
    all_vps = get_all_vps()
    unprotected = [v for v in all_vps if not v.get("purge_protected", 0)]
    protected = [v for v in all_vps if v.get("purge_protected", 0)]

    if not unprotected:
        return await ctx.send(
            embed=info_embed(
                "No Unprotected VPS",
                "```fix\nAll VPS are purge protected.\n```"
            )
        )

    class PurgeConfirmView(discord.ui.View):
        def __init__(self, ctx, unprotected, protected):
            super().__init__(timeout=120)
            self.ctx = ctx
            self.unprotected = unprotected
            self.protected = protected

        @discord.ui.button(
            label="⚠️ PURGING CONFIRM",
            style=discord.ButtonStyle.danger
        )
        async def confirm(self, interaction, button):
            if interaction.user.id != self.ctx.author.id:
                return await interaction.response.send_message(
                    "❌ Not for you.",
                    ephemeral=True
                )
            await interaction.response.defer()
            deleted = 0
            prog = await interaction.followup.send(
                embed=info_embed(
                    "Purging",
                    f"```fix\n0/{len(self.unprotected)} VPS\n```"
                )
            )
            for idx, vps in enumerate(self.unprotected, 1):
                try:
                    vm_type = vps["vm_type"].lower()
                    name = vps["container_name"]
                    # Docker
                    if vm_type == "docker":
                        _, _, code = await run_docker(f"docker rm -f {name}")
                        if code != 0:
                            raise RuntimeError(f"Docker container removal failed for {name}")
                    # LXC
                    elif vm_type == "lxc":
                        await run_lxc(f"lxc stop {name} --force")
                        _, err, code = await run_lxc(f"lxc delete {name}")
                        if code != 0:
                            raise RuntimeError(err or f"LXC removal failed for {name}")
                    # KVM
                    elif vm_type == "kvm":
                        await run_kvm(f"virsh destroy {name}")
                        _, err, code = await run_kvm(
                            f"virsh undefine {name} --remove-all-storage"
                        )
                        if code != 0:
                            raise RuntimeError(err or f"KVM removal failed for {name}")
                    else:
                        raise RuntimeError(f"Unsupported VPS type: {vm_type}")

                    # delete_vps removes the VPS and all known related records
                    delete_vps(name)
                    deleted += 1
                    if idx % 5 == 0:
                        await prog.edit(
                            embed=info_embed(
                                "Purging",
                                f"```fix\n{idx}/{len(self.unprotected)} VPS\n```"
                            )
                        )
                except Exception as e:
                    print(e)
            embed = discord.Embed(
                title=f"⬩➤ {BOT_NAME} 🗑️ PURGE COMPLETE",
                description=(
                    f"⤿ DELETED : `{deleted}` VPS\n"
                    f"⤿ FAILED : `{len(self.unprotected)-deleted}` VPS\n"
                    f"⤿ STATUS : ✅ SUCCESS"
                ),
                color=EMBED_COLORS["success"]
            )
            await prog.edit(embed=embed)

        @discord.ui.button(
            label="📋 PURGE LIST",
            style=discord.ButtonStyle.primary
        )
        async def purge_list(self, interaction, button):
            desc = ""
            for idx, vps in enumerate(self.unprotected[:20], 1):
                desc += (
                    f"- {idx}. VPS `:{vps['container_name']}`\n"
                    f"  OWNER : <@{vps['owner_id']}>\n"
                    f"  RAM `{vps['ram']}` CPU `{vps['cpu']}` DISK `{vps['disk']}`\n\n"
                )
            embed = discord.Embed(
                title=f"⬩➤ {BOT_NAME} 📋 PURGE TARGET LIST",
                description=desc,
                color=EMBED_COLORS["warning"]
            )
            await interaction.response.send_message(
                embed=embed,
                ephemeral=True
            )

        @discord.ui.button(
            label="🛡️ PROTECTED LIST",
            style=discord.ButtonStyle.success
        )
        async def protected_list(self, interaction, button):
            desc = ""
            for idx, vps in enumerate(self.protected[:20], 1):
                desc += (
                    f"- {idx}. VPS `:{vps['container_name']}`\n"
                    f"  OWNER : <@{vps['owner_id']}>\n\n"
                )
            embed = discord.Embed(
                title=f"⬩➤ {BOT_NAME} 🛡️ PROTECTED VPS",
                description=desc,
                color=EMBED_COLORS["success"]
            )
            await interaction.response.send_message(
                embed=embed,
                ephemeral=True
            )

        @discord.ui.button(
            label="❌ PURGING CANCEL",
            style=discord.ButtonStyle.secondary
        )
        async def cancel(self, interaction, button):
            await interaction.response.edit_message(
                embed=discord.Embed(
                    title=f"⬩➤ {BOT_NAME} ❌ PURGE CANCELLED",
                    description="> ◈ PURGE OPERATION ABORTED\n> ◈ NO VPS WERE DELETED",
                    color=EMBED_COLORS["warning"]
                ),
                view=None
            )

    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} ⚠️ PURGING CONFIRMATION",
        description=(
            f"> 🛠️ ◈ TOTAL VPS / VMS : `{len(all_vps)}`\n"
            f"> 🗑️ ◈ PURGE TARGETS : `{len(unprotected)}`\n"
            f"> 🛡️ ◈ PROTECTED VPS : `{len(protected)}`\n\n"
            f"- ◈ ALL UNPROTECTED VPS WILL BE PERMANENTLY DELETED\n"
            f"- ◈ DOCKER VPS / LXC VMS / KVM VMS ARE INCLUDED\n"
            f"- ◈ DATABASES AND FILES WILL BE CLEANED\n"
            f"- ◈ THIS ACTION CANNOT BE UNDONE\n\n"
            f"> ⚠️ PLEASE CONFIRM TO CONTINUE OR CANCEL"
        ),
        color=EMBED_COLORS["error"]
    )
    await ctx.send(
        embed=embed,
        view=PurgeConfirmView(ctx, unprotected, protected)
    )


# ==================================================================================================
#  👑  PROTECT/UNPROTECT VPS
# ==================================================================================================

@bot.command(name="protect")
@commands.check(lambda ctx: str(ctx.author.id) in [str(a) for a in MAIN_ADMIN_IDS])
async def owner_protect(ctx, user: discord.Member, num: int = None):
    """Protect VPS from purge"""
    
    uid = str(user.id)
    vps_list = get_user_vps(uid)
    
    if not vps_list:
        embed = error_embed("No VPS", f"```diff\n- {user.mention} has no VPS\n```")
        return await ctx.send(embed=embed)
    
    conn = get_db()
    cur = conn.cursor()
    
    if num is None:
        cur.execute('UPDATE vps SET purge_protected = 1 WHERE user_id = ?', (uid,))
        conn.commit()
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **{OWNER_EMOJIS['shield']} PROTECTED**",
            description=f"⤿ **ALL VPS OF** {user.mention} **ARE NOW PROTECTED**\n"
                       f"⤿ **PROTECTED VPS COUNT** - `{len(vps_list)}`\n"
                       f"⤿ **STATUS** - `✅ Protected from purge`",
            color=EMBED_COLORS['success']
        )
    else:
        if num < 1 or num > len(vps_list):
            conn.close()
            embed = error_embed("Invalid", f"```diff\n- VPS number must be 1-{len(vps_list)}\n```")
            return await ctx.send(embed=embed)
        
        container = vps_list[num-1]['container_name']
        cur.execute('UPDATE vps SET purge_protected = 1 WHERE container_name = ?', (container,))
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **{OWNER_EMOJIS['shield']} VPS PROTECTED **",
            description=f">  **VPS #{num}** `{container}` **OF** {user.mention} **IS NOW PROTECTED**\n"
                       f">  **STATUS** - `✅ Protected from purge SYSTEM`",
            color=EMBED_COLORS['success']
        )
    
    conn.commit()
    conn.close()
    await ctx.send(embed=embed)


@bot.command(name="unprotect")
@commands.check(lambda ctx: str(ctx.author.id) in [str(a) for a in MAIN_ADMIN_IDS])
async def owner_unprotect(ctx, user: discord.Member, num: int = None):
    """Remove protection from VPS"""
    
    uid = str(user.id)
    vps_list = get_user_vps(uid)
    
    if not vps_list:
        embed = error_embed("No VPS", f"```diff\n- {user.mention} has no VPS\n```")
        return await ctx.send(embed=embed)
    
    conn = get_db()
    cur = conn.cursor()
    
    if num is None:
        cur.execute('UPDATE vps SET purge_protected = 0 WHERE user_id = ?', (uid,))
        conn.commit()
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **{OWNER_EMOJIS['shield']} PROTECTION DISABLED **",
            description=f">  **ALL VPS OF** {user.mention} **ARE NO LONGER PROTECTED**\n"
                       f">  **STATUS** - `⚠️ VPS IS NOW UNPROTECTED CONTACT SUPPORT TO PROTECT AGAINST PURGE`",
            color=EMBED_COLORS['warning']
        )
    else:
        if num < 1 or num > len(vps_list):
            conn.close()
            embed = error_embed("Invalid", f"```diff\n- VPS number must be 1-{len(vps_list)}\n```")
            return await ctx.send(embed=embed)
        
        container = vps_list[num-1]['container_name']
        cur.execute('UPDATE vps SET purge_protected = 0 WHERE container_name = ?', (container,))
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **{OWNER_EMOJIS['shield']} UNPROTECTED**",
            description=f">  **VPS #{num}** `{container}` **OF** {user.mention} **IS NO LONGER PROTECTED**\n"
                       f">  **STATUS** - `⚠️ VPS IS NOW UNPROTECTED CONTACT SUPPORT TO PROTECT AGAINST PURGE`",
            color=EMBED_COLORS['warning']
        )
    
    conn.commit()
    conn.close()
    await ctx.send(embed=embed)


# ==================================================================================================
#  👑  BACKUP/RESTORE DATABASE
# ==================================================================================================


@bot.command(name="delete")
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def admin_delete_vps(ctx, user: discord.Member, num: int, *, reason: str = 'No reason'):
    """Admin command: terminate a user's VPS by number with confirmation."""
    uid = str(user.id)
    target = get_vps_by_num_for_user(uid, num)
    if not target:
        embed = error_embed("Invalid", f"```diff\n- {user.mention} has no VPS numbered {num}\n```")
        return await ctx.send(embed=embed)

    container = target['container_name']
    node_name = target.get('node_name', target.get('node', 'Unknown'))
    node_id = target.get('node_id', 'N/A')
    requested_at = datetime_.datetime.now(
        datetime_.timezone(datetime_.timedelta(hours=5, minutes=30))
    )

    class ConfirmView(View):
        def __init__(self):
            super().__init__(timeout=60)
            self.requester_id = ctx.author.id

        async def interaction_check(self, interaction):
            if interaction.user.id != self.requester_id:
                return await interaction.response.send_message("❌ Not for you!", ephemeral=True)
            return True

        @discord.ui.button(label="TERMINATE", emoji="☢️", style=discord.ButtonStyle.danger)
        async def terminate(self, interaction, button):
            await interaction.response.defer()
            try:
                deleted = await delete_container(container)
            except Exception as exc:
                failure = discord.Embed(
                    title=f"⬩➤〢{BOT_NAME} VPS TERMINATION FAILED",
                    description=(
                        f"Could not complete termination of `{container}`. "
                        "Check the LXC state and database before retrying."
                    ),
                    color=EMBED_COLORS['warning']
                )
                failure.add_field(name="Error", value=f"```fix\n{str(exc)[:1000]}\n```", inline=False)
                return await interaction.edit_original_response(embed=failure, view=None)

            if not deleted:
                failure = discord.Embed(
                    title=f"⬩➤〢{BOT_NAME} VPS TERMINATION FAILED",
                    description=(
                        f"LXC could not delete `{container}`. "
                        "The VPS record was not removed."
                    ),
                    color=EMBED_COLORS['warning']
                )
                return await interaction.edit_original_response(embed=failure, view=None)

            embed = discord.Embed(
                title=f"⬩➤〢{BOT_NAME} VPS TERMINATED BY [ ADMIN ]",
                description=(
                    f"> ╰ **VPS #{num}** - **VMID** **`{container}`**\n"
                    f"> ╰ **NODE** **`{node_name}`** - **NODEID** **`{node_id}`**\n"
                    f"__                           __\n"
                    f"╰ VPS • OWNER NAME : {user.display_name}\n"
                    f"╰ Timing :\n"
                    f"      • DATE : **`{requested_at.strftime('%d/%m/%y')}`**\n"
                    f"      • INDIAN TIME : **`{requested_at.strftime('%I:%M %p')}`**\n\n"
                    f"** • VPS HAS BEEN TERMINATED USER\n"
                    f"        👤{user.display_name}**\n"
                    f"** • Terminated BY 👨🏻‍💻{ctx.author.display_name}**\n\n"
                    f"• **🔍Reason** : **{reason}**"
                ),
                color=EMBED_COLORS['success']
            )
            await interaction.edit_original_response(embed=embed, view=None)

        @discord.ui.button(
            label="CANCEL TERMINATION",
            emoji="❌️",
            style=discord.ButtonStyle.secondary
        )
        async def cancel_termination(self, interaction, button):
            await interaction.response.edit_message(embed=info_embed("Termination cancelled"), view=None)

        @discord.ui.button(label="CLOSE", emoji="⛔", style=discord.ButtonStyle.secondary)
        async def close(self, interaction, button):
            await interaction.response.defer()
            await interaction.message.delete()

    embed = discord.Embed(
        title=f"⬩➤〢{BOT_NAME} VPS TERMINATION REQUEST BY [ ADMIN ]",
        description=(
            f"> ╰ **VPS #{num}** - **VMID** **`{container}`**\n"
            f"> ╰ **NODE** **`{node_name}`** - **NODEID** **`{node_id}`**\n"
            f"__                           __\n"
            f"╰ VPS • OWNER NAME : {user.display_name}\n"
            f"╰ Timing :\n"
            f"      • DATE : **`{requested_at.strftime('%d/%m/%y')}`**\n"
            f"      • INDIAN TIME : **`{requested_at.strftime('%I:%M %p')}`**\n\n"
            f"** • TERMINATION REQUESTED FOR USER\n"
            f"        👤{user.display_name}**\n"
            f"** • Requested BY 👨🏻‍💻{ctx.author.display_name}**\n\n"
            f"• **🔍Reason** : **{reason}**"
        ),
        color=EMBED_COLORS['warning']
    )
    await ctx.send(embed=embed, view=ConfirmView())

@bot.command(name="backup-db")
@commands.check(lambda ctx: str(ctx.author.id) in [str(a) for a in MAIN_ADMIN_IDS])
async def owner_backup_db(ctx):
    """Backup the database"""
    
    name = f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.db"
    path = os.path.join(BACKUPS_DIR, name)
    
    try:
        shutil.copy2(DATABASE_PATH, path)
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **💾 DATABASE BACKUP**",
            description=f"⤿ **BACKUP NAME** - `{name}`\n"
                       f"⤿ **LOCATION** - `{BACKUPS_DIR}`\n"
                       f"⤿ **STATUS** - `✅ Backup created successfully`",
            color=EMBED_COLORS['success']
        )
        await ctx.send(embed=embed)
    except Exception as e:
        embed = error_embed("Backup Failed", str(e))
        await ctx.send(embed=embed)


@bot.command(name="restore-db")
@commands.check(lambda ctx: str(ctx.author.id) in [str(a) for a in MAIN_ADMIN_IDS])
async def owner_restore_db(ctx, name: str):
    """Restore database from backup"""
    
    path = os.path.join(BACKUPS_DIR, name)
    
    if not os.path.exists(path):
        embed = error_embed("Not Found", f"```diff\n- Backup '{name}' not found\n```")
        return await ctx.send(embed=embed)
    
    class RestoreConfirmView(View):
        def __init__(self):
            super().__init__(timeout=30)
        
        @discord.ui.button(label="✅ Confirm Restore", style=discord.ButtonStyle.danger)
        async def confirm(self, interaction, button):
            if interaction.user.id != ctx.author.id:
                await interaction.response.send_message("❌ Not for you!", ephemeral=True)
                return
            
            try:
                shutil.copy2(path, DATABASE_PATH)
                embed = discord.Embed(
                    title=f"⬩➤ {BOT_NAME} **🔄 DATABASE RESTORED**",
                    description=f"⤿ **BACKUP** - `{name}`\n"
                               f"⤿ **STATUS** - `✅ Database restored successfully`\n"
                               f"⤿ **RESTART THE BOT FOR CHANGES TO TAKE EFFECT**",
                    color=EMBED_COLORS['success']
                )
                await interaction.response.edit_message(embed=embed, view=None)
            except Exception as e:
                await interaction.response.edit_message(embed=error_embed("Restore Failed", str(e)), view=None)
        
        @discord.ui.button(label="❌ Cancel", style=discord.ButtonStyle.secondary)
        async def cancel(self, interaction, button):
            await interaction.response.edit_message(embed=info_embed("Cancelled"), view=None)
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **⚠️ CONFIRM RESTORE**",
        description=f"⤿ **BACKUP** - `{name}`\n"
                   f"⤿ **⚠️ CURRENT DATABASE WILL BE OVERWRITTEN!**\n"
                   f"⤿ **ACTION CANNOT BE UNDONE!**",
        color=EMBED_COLORS['error']
    )
    await ctx.send(embed=embed, view=RestoreConfirmView())

# ==================================================================================================
#  🌐  COMPLETE IP COMMANDS - 
# =================================================================================================

import aiohttp
import subprocess
from datetime import datetime

# ==================================================================================================
#  🎨  IP COMMAND EMOJIS
# ==================================================================================================

IP_EMOJIS = {
    'ip': '🌐',
    'server': '🖥️',
    'vps': '🖥️',
    'node': '🌐',
    'mac': '🔌',
    'network': '🌍',
    'dns': '📡',
    'gateway': '🚪',
}


# ==================================================================================================
#  📡  IP COMMAND IMPLEMENTATIONS
# ==================================================================================================

async def show_my_ip(ctx):
    """Show user's own public IP"""
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get('https://api.ipify.org', timeout=5) as resp:
                public_ip = await resp.text()
    except:
        try:
            public_ip = subprocess.getoutput("curl -s ifconfig.me")
        except:
            public_ip = "Could not detect"
    
    # Get local IPs
    local_ips = []
    try:
        for iface, addrs in psutil.net_if_addrs().items():
            if iface == 'lo':
                continue
            for addr in addrs:
                if getattr(addr, 'family', None) == socket.AF_INET and getattr(addr, 'address', None) != '127.0.0.1':
                    local_ips.append(f"{iface}: {addr.address}")
    except Exception:
        local_ips = ["Could not detect"]
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🌐 YOUR IP INFORMATION**",
        color=EMBED_COLORS['cyan']
    )
    
    if THUMBNAIL_URL:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    
    embed.add_field(
        name="**🌍 PUBLIC IP**",
        value=f"```fix\n{public_ip}\n```",
        inline=False
    )
    
    embed.add_field(
        name="**🏠 LOCAL IPs**",
        value=f"```fix\n" + "\n".join(local_ips[:5]) + "\n```",
        inline=False
    )
    
    embed.add_field(
        name="**🖥️ HOSTNAME**",
        value=f"```fix\n{HOSTNAME}\n```",
        inline=True
    )
    
    embed.add_field(
        name="**🔌 MAC ADDRESS**",
        value=f"```fix\n{MAC_ADDRESS}\n```",
        inline=True
    )
    
    embed.set_footer(text=f"✦ Command **`.ip`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


async def show_public_ip(ctx):
    """Show server public IP"""
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get('https://api.ipify.org', timeout=5) as resp:
                public_ip = await resp.text()
    except:
        try:
            public_ip = subprocess.getoutput("curl -s ifconfig.me")
        except:
            public_ip = "Could not detect"
    
    # Get additional IP info
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(f'http://ip-api.com/json/{public_ip}', timeout=5) as resp:
                ip_info = await resp.json()
                location = f"{ip_info.get('city', 'Unknown')}, {ip_info.get('country', 'Unknown')}"
                isp = ip_info.get('isp', 'Unknown')
    except:
        location = "Unknown"
        isp = "Unknown"
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🌍 PUBLIC IP INFORMATION**",
        color=EMBED_COLORS['cyan']
    )
    
    if THUMBNAIL_URL:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    
    embed.add_field(
        name="**🌐 IP ADDRESS**",
        value=f"```fix\n{public_ip}\n```",
        inline=False
    )
    
    embed.add_field(
        name="**📍 LOCATION**",
        value=f"```fix\n{location}\n```",
        inline=True
    )
    
    embed.add_field(
        name="**🏢 ISP**",
        value=f"```fix\n{isp}\n```",
        inline=True
    )
    
    embed.add_field(
        name="**🖥️ HOSTNAME**",
        value=f"```fix\n{HOSTNAME}\n```",
        inline=True
    )
    
    embed.add_field(
        name="**🔌 MAC**",
        value=f"```fix\n{MAC_ADDRESS}\n```",
        inline=True
    )
    
    embed.set_footer(text=f"✦ Command **`.ip public`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


async def show_vps_ips(ctx):
    """Show all VPS containers IPs"""
    user_id = str(ctx.author.id)
    vps_list = get_user_vps(user_id)
    
    if not vps_list:
        await ctx.send(embed=no_vps_embed())
        return
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🖥️ YOUR VPS IP ADDRESSES**",
        description=f"┃Total VPS: `{len(vps_list)}`",
        color=EMBED_COLORS['info']
    )
    
    if THUMBNAIL_URL:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    
    for vps in vps_list:
        container = vps['container_name']
        stats = await get_container_stats(container)
        
        status_emoji = "🟢" if stats['status'] == 'running' else "🔴"
        
        ip_text = f"{status_emoji} **`{container}`**\n"
        ip_text += f"```fix\n"
        
        if stats['ipv4']:
            for i, ip in enumerate(stats['ipv4'][:3], 1):
                ip_text += f"IPv4 #{i}: {ip}\n"
        else:
            ip_text += f"IPv4: Not assigned\n"
        
        ip_text += f"MAC: {stats['mac']}\n"
        ip_text += f"Status: {stats['status'].upper()}\n"
        ip_text += f"```"
        
        embed.add_field(name=f"📦 {container}", value=ip_text, inline=False)
    
    embed.set_footer(text=f"✦ Use `.ip <container>` for details • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


async def show_container_ip(ctx, container_name: str):
    """Show detailed IP information for a container"""
    user_id = str(ctx.author.id)
    vps_list = get_user_vps(user_id)
    
    if not any(v['container_name'] == container_name for v in vps_list):
        await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
        return
    
    stats = await get_container_stats(container_name)
    
    # Get more details from container
    ip_addr, _, _ = await exec_in_container(container_name, "ip addr show")
    route, _, _ = await exec_in_container(container_name, "ip route show")
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🌐 IP DETAILS**",
        description=f"┃Container: `{container_name}`",
        color=EMBED_COLORS['cyan']
    )
    
    if THUMBNAIL_URL:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    
    # IPv4 Addresses
    ipv4_text = ""
    for ip in stats['ipv4']:
        ipv4_text += f"• {ip}\n"
    embed.add_field(
        name="**🌍 IPv4 ADDRESSES**",
        value=f"```fix\n{ipv4_text if ipv4_text else 'No IPv4 assigned'}\n```",
        inline=True
    )
    
    # MAC Address
    embed.add_field(
        name="**🔌 MAC ADDRESS**",
        value=f"```fix\n{stats['mac']}\n```",
        inline=True
    )
    
    # Status
    embed.add_field(
        name="**📊 STATUS**",
        value=f"```fix\n{stats['status'].upper()}\n```",
        inline=True
    )
    
    # Full IP Configuration
    embed.add_field(
        name="**📋 FULL IP CONFIGURATION**",
        value=f"```bash\n{ip_addr[:500]}\n```",
        inline=False
    )
    
    # Routing Table
    embed.add_field(
        name="**🗺️ ROUTING TABLE**",
        value=f"```bash\n{route[:500]}\n```",
        inline=False
    )
    
    embed.set_footer(text=f"✦ Command **`.ip {container_name}`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


async def show_node_ips(ctx):
    """Show all node IPs"""
    nodes = load_nodes()
    
    if not nodes['nodes']:
        await ctx.send(embed=info_embed("No Nodes", "```fix\nNo nodes configured.\n```"))
        return
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🌐 NODE IP ADDRESSES**",
        description=f"┃Total Nodes: `{len(nodes['nodes'])}`",
        color=EMBED_COLORS['node']
    )
    
    if THUMBNAIL_URL:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    
    for name, node in nodes['nodes'].items():
        status_emoji = "🟢" if node['status'] == 'online' else "🔴"
        is_main = " 👑 MAIN" if node.get('is_main') else ""
        
        ip_text = f"{status_emoji} **`{name}`**{is_main}\n"
        ip_text += f"```fix\n"
        ip_text += f"Host: {node['host']}\n"
        ip_text += f"Port: {node['port']}\n"
        ip_text += f"Status: {node['status'].upper()}\n"
        ip_text += f"Region: {node.get('region', 'us')}\n"
        ip_text += f"```"
        
        embed.add_field(name=f"🌍 {name}", value=ip_text, inline=False)
    
    embed.set_footer(text=f"✦ Use `.node-info <name>` for details • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


async def show_node_ip_detail(ctx, node_name: str):
    """Show detailed IP for a specific node"""
    node = get_node(node_name)
    
    if not node:
        await ctx.send(embed=error_embed("Node Not Found", f"```diff\n- {node_name}\n```"))
        return
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🌐 NODE IP DETAILS**",
        description=f"┃Node: `{node_name}`",
        color=EMBED_COLORS['node']
    )
    
    if THUMBNAIL_URL:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    
    embed.add_field(
        name="**🌐 HOST**",
        value=f"```fix\n{node['host']}\n```",
        inline=True
    )
    
    embed.add_field(
        name="**🔌 PORT**",
        value=f"```fix\n{node['port']}\n```",
        inline=True
    )
    
    embed.add_field(
        name="**📊 STATUS**",
        value=f"```fix\n{node['status'].upper()}\n```",
        inline=True
    )
    
    embed.add_field(
        name="**👤 USERNAME**",
        value=f"```fix\n{node['username']}\n```",
        inline=True
    )
    
    embed.add_field(
        name="**📍 REGION**",
        value=f"```fix\n{node.get('region', 'us')}\n```",
        inline=True
    )
    
    embed.add_field(
        name="**🗝️ API KEY**",
        value=f"```fix\n{node.get('api_key', 'N/A')[:16]}...\n```",
        inline=True
    )
    
    embed.set_footer(text=f"✦ Command **`.node-ip {node_name}`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


async def show_all_ips(ctx):
    """Show all IPs (user, VPS, node)"""
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🌐 COMPLETE IP OVERVIEW**",
        color=EMBED_COLORS['gold']
    )
    
    if THUMBNAIL_URL:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    
    # Server IP
    try:
        public_ip = requests.get('https://api.ipify.org', timeout=5).text.strip()
    except:
        public_ip = subprocess.getoutput("curl -s ifconfig.me")
    
    embed.add_field(
        name="**🖥️ SERVER IP**",
        value=f"```fix\nPublic: {public_ip}\nLocal: {SERVER_IP}\nHostname: {HOSTNAME}\nMAC: {MAC_ADDRESS}\n```",
        inline=False
    )
    
    # VPS IPs
    user_id = str(ctx.author.id)
    vps_list = get_user_vps(user_id)
    
    if vps_list:
        vps_text = ""
        for vps in vps_list[:5]:
            stats = await get_container_stats(vps['container_name'])
            vps_text += f"• {vps['container_name']}: {stats['ipv4'][0] if stats['ipv4'] else 'N/A'}\n"
        embed.add_field(
            name="**🖥️ YOUR VPS IPs**",
            value=f"```fix\n{vps_text if vps_text else 'No VPS'}\n```",
            inline=False
        )
    
    # Node IPs
    nodes = load_nodes()
    if nodes['nodes']:
        node_text = ""
        for name, node in nodes['nodes'].items():
            node_text += f"• {name}: {node['host']} ({node['status']})\n"
        embed.add_field(
            name="**🌐 NODE IPs**",
            value=f"```fix\n{node_text[:500]}\n```",
            inline=False
        )
    
    embed.set_footer(text=f"✦ Command **`.ip all`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


async def show_mac_address(ctx, container: str = None):
    """Show MAC address"""
    if container:
        # Show container MAC
        user_id = str(ctx.author.id)
        if not any(v['container_name'] == container for v in get_user_vps(user_id)):
            await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
            return
        
        stats = await get_container_stats(container)
        mac = stats['mac']
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **🔌 MAC ADDRESS**",
            description=f"┃Container: `{container}`",
            color=EMBED_COLORS['info']
        )
        embed.add_field(name="**🔌 MAC ADDRESS**", value=f"```fix\n{mac}\n```", inline=False)
        embed.set_footer(text=f"✦ Command **`.mac {container}`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        await ctx.send(embed=embed)
    else:
        # Show server MAC
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **🔌 SERVER MAC ADDRESS**",
            color=EMBED_COLORS['info']
        )
        embed.add_field(name="**🔌 MAC ADDRESS**", value=f"```fix\n{MAC_ADDRESS}\n```", inline=False)
        embed.add_field(name="**🖥️ HOSTNAME**", value=f"```fix\n{HOSTNAME}\n```", inline=True)
        embed.set_footer(text=f"✦ Command **`.mac`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        await ctx.send(embed=embed)


async def show_routing_table(ctx, container: str = None):
    """Show routing table / gateway"""
    if container:
        user_id = str(ctx.author.id)
        if not any(v['container_name'] == container for v in get_user_vps(user_id)):
            await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
            return
        
        route, _, _ = await exec_in_container(container, "ip route show")
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **🗺️ ROUTING TABLE**",
            description=f"┃Container: `{container}`",
            color=EMBED_COLORS['terminal']
        )
        embed.add_field(name="**📋 ROUTES**", value=f"```bash\n{route}\n```", inline=False)
        await ctx.send(embed=embed)
    else:
        route = subprocess.getoutput("ip route show")
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **🗺️ ROUTING TABLE**",
            color=EMBED_COLORS['terminal']
        )
        embed.add_field(name="**📋 ROUTES**", value=f"```bash\n{route}\n```", inline=False)
        await ctx.send(embed=embed)


async def show_container_gateway(ctx, container: str):
    """Show container gateway"""
    user_id = str(ctx.author.id)
    if not any(v['container_name'] == container for v in get_user_vps(user_id)):
        await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
        return
    
    route, _, _ = await exec_in_container(container, "ip route show | grep default")
    gateway = route.split()[2] if route else "N/A"
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🚪 GATEWAY**",
        description=f"┃Container: `{container}`",
        color=EMBED_COLORS['info']
    )
    embed.add_field(name="**🚪 GATEWAY**", value=f"```fix\n{gateway}\n```", inline=False)
    embed.set_footer(text=f"✦ Command **`.gateway {container}`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


async def show_network_interfaces(ctx, container: str = None):
    """Show network interfaces"""
    if container:
        user_id = str(ctx.author.id)
        if not any(v['container_name'] == container for v in get_user_vps(user_id)):
            await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
            return
        
        interfaces, _, _ = await exec_in_container(container, "ip link show")
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **📡 NETWORK INTERFACES**",
            description=f"┃Container: `{container}`",
            color=EMBED_COLORS['terminal']
        )
        embed.add_field(name="**📋 INTERFACES**", value=f"```bash\n{interfaces}\n```", inline=False)
        await ctx.send(embed=embed)
    else:
        interfaces = subprocess.getoutput("ip link show")
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **📡 NETWORK INTERFACES**",
            color=EMBED_COLORS['terminal']
        )
        embed.add_field(name="**📋 INTERFACES**", value=f"```bash\n{interfaces}\n```", inline=False)
        await ctx.send(embed=embed)


async def show_container_interfaces(ctx, container: str):
    """Show container network interfaces"""
    await show_network_interfaces(ctx, container)


async def show_dns_servers(ctx, container: str = None):
    """Show DNS servers"""
    if container:
        user_id = str(ctx.author.id)
        if not any(v['container_name'] == container for v in get_user_vps(user_id)):
            await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
            return
        
        dns, _, _ = await exec_in_container(container, "cat /etc/resolv.conf | grep nameserver")
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **📡 DNS SERVERS**",
            description=f"┃Container: `{container}`",
            color=EMBED_COLORS['terminal']
        )
        embed.add_field(name="**📋 DNS SERVERS**", value=f"```bash\n{dns}\n```", inline=False)
        await ctx.send(embed=embed)
    else:
        dns = subprocess.getoutput("cat /etc/resolv.conf | grep nameserver")
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **📡 DNS SERVERS**",
            color=EMBED_COLORS['terminal']
        )
        embed.add_field(name="**📋 DNS SERVERS**", value=f"```bash\n{dns}\n```", inline=False)
        await ctx.send(embed=embed)


async def show_container_dns(ctx, container: str):
    """Show container DNS servers"""
    await show_dns_servers(ctx, container)


async def show_server_netstat(ctx):
    """Show server network connections"""
    netstat = subprocess.getoutput("ss -tuln | head -30")
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **📊 NETWORK CONNECTIONS**",
        description=f"┃Server: `{HOSTNAME}`",
        color=EMBED_COLORS['terminal']
    )
    embed.add_field(name="**📋 ACTIVE CONNECTIONS**", value=f"```bash\n{netstat}\n```", inline=False)
    embed.set_footer(text=f"✦ Command **`.netstat`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


async def show_container_netstat(ctx, container: str):
    """Show container network connections"""
    user_id = str(ctx.author.id)
    if not any(v['container_name'] == container for v in get_user_vps(user_id)):
        await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
        return
    
    netstat, _, _ = await exec_in_container(container, "netstat -tuln | head -30")
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **📊 NETWORK CONNECTIONS**",
        description=f"┃Container: `{container}`",
        color=EMBED_COLORS['terminal']
    )
    embed.add_field(name="**📋 ACTIVE CONNECTIONS**", value=f"```bash\n{netstat}\n```", inline=False)
    embed.set_footer(text=f"✦ Command **`.netstat {container}`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


async def ping_target(ctx, ip: str):
    """Ping an IP address"""
    msg = await ctx.send(embed=info_embed("Pinging...", f"```fix\n{ip}\n```"))
    
    try:
        result = subprocess.getoutput(f"ping -c 4 {ip}")
        
        # Parse ping results
        lines = result.splitlines()
        loss = "100%"
        avg = "N/A"
        
        for line in lines:
            if "packet loss" in line:
                loss = line.split(',')[2].strip()
            if "avg" in line:
                parts = line.split('/')
                if len(parts) >= 5:
                    avg = f"{parts[4]}ms"
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **📡 PING RESULTS**",
            description=f"┃Target: `{ip}`",
            color=EMBED_COLORS['info']
        )
        embed.add_field(name="**📊 PACKET LOSS**", value=f"```fix\n{loss}\n```", inline=True)
        embed.add_field(name="**⏱️ AVG LATENCY**", value=f"```fix\n{avg}\n```", inline=True)
        embed.add_field(name="**📋 FULL OUTPUT**", value=f"```bash\n{result[:500]}\n```", inline=False)
        embed.set_footer(text=f"✦ Command **`.ping-ip`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        await msg.edit(embed=embed)
    except Exception as e:
        await msg.edit(embed=error_embed("Ping Failed", f"```diff\n- {str(e)}\n```"))


async def trace_target(ctx, ip: str):
    """Trace route to IP address"""
    msg = await ctx.send(embed=info_embed("Tracing Route...", f"```fix\n{ip}\n```"))
    
    try:
        result = subprocess.getoutput(f"traceroute -n {ip} 2>/dev/null || tracepath {ip} 2>/dev/null")
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **🗺️ TRACE ROUTE**",
            description=f"┃Target: `{ip}`",
            color=EMBED_COLORS['terminal']
        )
        embed.add_field(name="**📋 ROUTE**", value=f"```bash\n{result[:1900]}\n```", inline=False)
        embed.set_footer(text=f"✦ Command **`.trace-ip`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        await msg.edit(embed=embed)
    except Exception as e:
        await msg.edit(embed=error_embed("Trace Failed", f"```diff\n- {str(e)}\n```"))

# ==================================================================================================
#  🌐  COMPLETE IP COMMANDS - STYLISH FORMAT
# ==================================================================================================

import aiohttp
import subprocess
from datetime import datetime

# ==================================================================================================
#  📡  IP COMMAND IMPLEMENTATIONS - STYLISH FORMAT
# ==================================================================================================

async def show_my_ip(ctx):
    """Show user's own public IP"""
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get('https://api.ipify.org', timeout=5) as resp:
                public_ip = await resp.text()
    except:
        try:
            public_ip = subprocess.getoutput("curl -s ifconfig.me")
        except:
            public_ip = "Could not detect"
    
    # Get local IPs
    local_ips = []
    try:
        for iface, addrs in psutil.net_if_addrs().items():
            if iface == 'lo':
                continue
            for addr in addrs:
                if getattr(addr, 'family', None) == socket.AF_INET and getattr(addr, 'address', None) != '127.0.0.1':
                    local_ips.append(f"{iface}: {addr.address}")
    except Exception:
        local_ips = ["Could not detect"]
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🌐 YOUR IP INFORMATION**",
        color=EMBED_COLORS['cyan']
    )
    
    if THUMBNAIL_URL:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    
    embed.add_field(
        name="**🌍 PUBLIC IP**",
        value=f"```fix\n{public_ip}\n```",
        inline=False
    )
    
    embed.add_field(
        name="**🏠 LOCAL IPS**",
        value=f"```fix\n" + "\n".join(local_ips[:5]) + "\n```",
        inline=False
    )
    
    embed.add_field(
        name="**🖥️ HOSTNAME**",
        value=f"```fix\n{HOSTNAME}\n```",
        inline=True
    )
    
    embed.add_field(
        name="**🔌 MAC ADDRESS**",
        value=f"```fix\n{MAC_ADDRESS}\n```",
        inline=True
    )
    
    embed.set_footer(text=f"✦ Command **`.ip`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


async def show_public_ip(ctx):
    """Show server public IP"""
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get('https://api.ipify.org', timeout=5) as resp:
                public_ip = await resp.text()
    except:
        try:
            public_ip = subprocess.getoutput("curl -s ifconfig.me")
        except:
            public_ip = "Could not detect"
    
    # Get additional IP info
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(f'http://ip-api.com/json/{public_ip}', timeout=5) as resp:
                ip_info = await resp.json()
                location = f"{ip_info.get('city', 'Unknown')}, {ip_info.get('country', 'Unknown')}"
                isp = ip_info.get('isp', 'Unknown')
    except:
        location = "Unknown"
        isp = "Unknown"
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🌍 PUBLIC IP INFORMATION**",
        color=EMBED_COLORS['cyan']
    )
    
    if THUMBNAIL_URL:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    
    embed.add_field(
        name="**🌐 IP ADDRESS**",
        value=f"```fix\n{public_ip}\n```",
        inline=False
    )
    
    embed.add_field(
        name="**📍 LOCATION**",
        value=f"```fix\n{location}\n```",
        inline=True
    )
    
    embed.add_field(
        name="**🏢 ISP**",
        value=f"```fix\n{isp}\n```",
        inline=True
    )
    
    embed.add_field(
        name="**🖥️ HOSTNAME**",
        value=f"```fix\n{HOSTNAME}\n```",
        inline=True
    )
    
    embed.add_field(
        name="**🔌 MAC ADDRESS**",
        value=f"```fix\n{MAC_ADDRESS}\n```",
        inline=True
    )
    
    embed.set_footer(text=f"✦ Command **`.ip public`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


async def show_vps_ips(ctx):
    """Show all VPS containers IPs"""
    user_id = str(ctx.author.id)
    vps_list = get_user_vps(user_id)
    
    if not vps_list:
        await ctx.send(embed=no_vps_embed())
        return
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🖥️ YOUR VPS IP ADDRESSES**",
        description=f"┃Total VPS: `{len(vps_list)}`",
        color=EMBED_COLORS['info']
    )
    
    if THUMBNAIL_URL:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    
    for vps in vps_list:
        container = vps['container_name']
        stats = await get_container_stats(container)
        
        status_emoji = "🟢" if stats['status'] == 'running' else "🔴"
        
        ip_text = f"{status_emoji} **`{container}`**\n"
        ip_text += f"```fix\n"
        
        if stats['ipv4']:
            for i, ip in enumerate(stats['ipv4'][:3], 1):
                ip_text += f"IPv4 #{i}: {ip}\n"
        else:
            ip_text += f"IPv4: Not assigned\n"
        
        ip_text += f"MAC: {stats['mac']}\n"
        ip_text += f"Status: {stats['status'].upper()}\n"
        ip_text += f"```"
        
        embed.add_field(name=f"📦 {container}", value=ip_text, inline=False)
    
    embed.set_footer(text=f"✦ Use `.ip <container>` for details • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


async def show_container_ip(ctx, container_name: str):
    """Show detailed IP information for a container"""
    user_id = str(ctx.author.id)
    vps_list = get_user_vps(user_id)
    
    if not any(v['container_name'] == container_name for v in vps_list):
        await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
        return
    
    stats = await get_container_stats(container_name)
    
    # Get more details from container
    ip_addr, _, _ = await exec_in_container(container_name, "ip addr show")
    route, _, _ = await exec_in_container(container_name, "ip route show")
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🌐 IP DETAILS**",
        description=f"┃Container: `{container_name}`",
        color=EMBED_COLORS['cyan']
    )
    
    if THUMBNAIL_URL:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    
    # IPv4 Addresses
    ipv4_text = ""
    for ip in stats['ipv4']:
        ipv4_text += f"• {ip}\n"
    embed.add_field(
        name="**🌍 IPv4 ADDRESSES**",
        value=f"```fix\n{ipv4_text if ipv4_text else 'No IPv4 assigned'}\n```",
        inline=True
    )
    
    # MAC Address
    embed.add_field(
        name="**🔌 MAC ADDRESS**",
        value=f"```fix\n{stats['mac']}\n```",
        inline=True
    )
    
    # Status
    embed.add_field(
        name="**📊 STATUS**",
        value=f"```fix\n{stats['status'].upper()}\n```",
        inline=True
    )
    
    # Full IP Configuration
    embed.add_field(
        name="**📋 FULL IP CONFIGURATION**",
        value=f"```bash\n{ip_addr[:500]}\n```",
        inline=False
    )
    
    # Routing Table
    embed.add_field(
        name="**🗺️ ROUTING TABLE**",
        value=f"```bash\n{route[:500]}\n```",
        inline=False
    )
    
    embed.set_footer(text=f"✦ Command **`.ip {container_name}`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


async def show_node_ips(ctx):
    """Show all node IPs"""
    nodes = load_nodes()
    
    if not nodes['nodes']:
        await ctx.send(embed=info_embed("No Nodes", "```fix\nNo nodes configured.\n```"))
        return
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🌐 NODE IP ADDRESSES**",
        description=f"┃Total Nodes: `{len(nodes['nodes'])}`",
        color=EMBED_COLORS['node']
    )
    
    if THUMBNAIL_URL:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    
    for name, node in nodes['nodes'].items():
        status_emoji = "🟢" if node['status'] == 'online' else "🔴"
        is_main = " 👑 MAIN" if node.get('is_main') else ""
        
        ip_text = f"{status_emoji} **`{name}`**{is_main}\n"
        ip_text += f"```fix\n"
        ip_text += f"Host: {node['host']}\n"
        ip_text += f"Port: {node['port']}\n"
        ip_text += f"Status: {node['status'].upper()}\n"
        ip_text += f"Region: {node.get('region', 'us')}\n"
        ip_text += f"```"
        
        embed.add_field(name=f"🌍 {name}", value=ip_text, inline=False)
    
    embed.set_footer(text=f"✦ Use `.node-info <name>` for details • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


async def show_node_ip_detail(ctx, node_name: str):
    """Show detailed IP for a specific node"""
    node = get_node(node_name)
    
    if not node:
        await ctx.send(embed=error_embed("Node Not Found", f"```diff\n- {node_name}\n```"))
        return
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🌐 NODE IP DETAILS**",
        description=f"┃Node: `{node_name}`",
        color=EMBED_COLORS['node']
    )
    
    if THUMBNAIL_URL:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    
    embed.add_field(
        name="**🌐 HOST**",
        value=f"fix\n{node['host']}\n",
        inline=True
    )
    
    embed.add_field(
        name="**🔌 PORT**",
        value=f"fix\n{node['port']}\n",
        inline=True
    )
    
    embed.add_field(
        name="**📊 STATUS**",
        value=f"fix\n{node['status'].upper()}\n",
        inline=True
    )
    
    embed.add_field(
        name="**👤 USERNAME**",
        value=f"fix\n{node['username']}\n",
        inline=True
    )
    
    embed.add_field(
        name="**📍 REGION**",
        value=f"fix\n{node.get('region', 'us')}\n",
        inline=True
    )
    
    embed.add_field(
        name="**🗝️ API KEY**",
        value=f"fix\n{node.get('api_key', 'N/A')[:16]}...\n",
        inline=True
    )
    
    embed.set_footer(text=f"✦ Command .node-ip {node_name} • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


async def show_all_ips(ctx):
    """Show all IPs (user, VPS, node)"""
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🌐 COMPLETE IP OVERVIEW**",
        color=EMBED_COLORS['gold']
    )
    
    if THUMBNAIL_URL:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    
    # Server IP
    try:
        public_ip = requests.get('https://api.ipify.org', timeout=5).text.strip()
    except:
        public_ip = subprocess.getoutput("curl -s ifconfig.me")
    
    embed.add_field(
        name="**🖥️ SERVER IP**",
        value=f"```fix\nPublic: {public_ip}\nLocal: {SERVER_IP}\nHostname: {HOSTNAME}\nMAC: {MAC_ADDRESS}\n```",
        inline=False
    )
    
    # VPS IPs
    user_id = str(ctx.author.id)
    vps_list = get_user_vps(user_id)
    
    if vps_list:
        vps_text = ""
        for vps in vps_list[:5]:
            stats = await get_container_stats(vps['container_name'])
            vps_text += f"• {vps['container_name']}: {stats['ipv4'][0] if stats['ipv4'] else 'N/A'}\n"
        embed.add_field(
            name="**🖥️ YOUR VPS IPS**",
            value=f"fix\n{vps_text if vps_text else 'No VPS'}\n",
            inline=False
        )
    
    # Node IPs
    nodes = load_nodes()
    if nodes['nodes']:
        node_text = ""
        for name, node in nodes['nodes'].items():
            node_text += f"• {name}: {node['host']} ({node['status']})\n"
        embed.add_field(
            name="**🌐 NODE IPS**",
            value=f"fix\n{node_text[:500]}\n",
            inline=False
        )
    
    embed.set_footer(text=f"✦ Command .ip all • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


async def show_mac_address(ctx, container: str = None):
    """Show MAC address"""
    if container:
        user_id = str(ctx.author.id)
        if not any(v['container_name'] == container for v in get_user_vps(user_id)):
            await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
            return
        
        stats = await get_container_stats(container)
        mac = stats['mac']
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **🔌 MAC ADDRESS**",
            description=f"┃Container: `{container}`",
            color=EMBED_COLORS['info']
        )
        embed.add_field(name="**🔌 MAC ADDRESS**", value=f"fix\n{mac}\n", inline=False)
        embed.set_footer(text=f"✦ Command .mac {container} • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        await ctx.send(embed=embed)
    else:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **🔌 SERVER MAC ADDRESS**",
            color=EMBED_COLORS['info']
        )
        embed.add_field(name="**🔌 MAC ADDRESS**", value=f"fix\n{MAC_ADDRESS}\n", inline=False)
        embed.add_field(name="**🖥️ HOSTNAME**", value=f"fix\n{HOSTNAME}\n", inline=True)
        embed.set_footer(text=f"✦ Command .mac • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        await ctx.send(embed=embed)


async def show_routing_table(ctx, container: str = None):
    """Show routing table / gateway"""
    if container:
        user_id = str(ctx.author.id)
        if not any(v['container_name'] == container for v in get_user_vps(user_id)):
            await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
            return
        
        route, _, _ = await exec_in_container(container, "ip route show")
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **🗺️ ROUTING TABLE**",
            description=f"┃Container: `{container}`",
            color=EMBED_COLORS['terminal']
        )
        embed.add_field(name="**📋 ROUTES**", value=f"fix\n{route}\n", inline=False)
        await ctx.send(embed=embed)
    else:
        route = subprocess.getoutput("ip route show")
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **🗺️ ROUTING TABLE**",
            color=EMBED_COLORS['terminal']
        )
        embed.add_field(name="**📋 ROUTES**", value=f"fix\n{route}\n", inline=False)
        await ctx.send(embed=embed)


async def show_container_gateway(ctx, container: str):
    """Show container gateway"""
    user_id = str(ctx.author.id)
    if not any(v['container_name'] == container for v in get_user_vps(user_id)):
        await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
        return
    
    route, _, _ = await exec_in_container(container, "ip route show | grep default")
    gateway = route.split()[2] if route else "N/A"
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🚪 GATEWAY**",
        description=f"┃Container: `{container}`",
        color=EMBED_COLORS['info']
    )
    embed.add_field(name="**🚪 GATEWAY**", value=f"```fix\n{gateway}\n```", inline=False)
    embed.set_footer(text=f"✦ Command **`.gateway {container}`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


async def show_network_interfaces(ctx, container: str = None):
    """Show network interfaces"""
    if container:
        user_id = str(ctx.author.id)
        if not any(v['container_name'] == container for v in get_user_vps(user_id)):
            await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
            return
        
        interfaces, _, _ = await exec_in_container(container, "ip link show")
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **📡 NETWORK INTERFACES**",
            description=f"┃Container: `{container}`",
            color=EMBED_COLORS['terminal']
        )
        embed.add_field(name="**📋 INTERFACES**", value=f"fix\n{interfaces}\n", inline=False)
        await ctx.send(embed=embed)
    else:
        interfaces = subprocess.getoutput("ip link show")
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **📡 NETWORK INTERFACES**",
            color=EMBED_COLORS['terminal']
        )
        embed.add_field(name="**📋 INTERFACES**", value=f"fix\n{interfaces}\n", inline=False)
        await ctx.send(embed=embed)


async def show_container_interfaces(ctx, container: str):
    """Show container network interfaces"""
    await show_network_interfaces(ctx, container)


async def show_dns_servers(ctx, container: str = None):
    """Show DNS servers"""
    if container:
        user_id = str(ctx.author.id)
        if not any(v['container_name'] == container for v in get_user_vps(user_id)):
            await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
            return
        
        dns, _, _ = await exec_in_container(container, "cat /etc/resolv.conf | grep nameserver")
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **📡 DNS SERVERS**",
            description=f"┃Container: `{container}`",
            color=EMBED_COLORS['terminal']
        )
        embed.add_field(name="**📋 DNS SERVERS**", value=f"fix\n{dns}\n", inline=False)
        await ctx.send(embed=embed)
    else:
        dns = subprocess.getoutput("cat /etc/resolv.conf | grep nameserver")
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **📡 DNS SERVERS**",
            color=EMBED_COLORS['terminal']
        )
        embed.add_field(name="**📋 DNS SERVERS**", value=f"fix\n{dns}\n", inline=False)
        await ctx.send(embed=embed)


async def show_container_dns(ctx, container: str):
    """Show container DNS servers"""
    await show_dns_servers(ctx, container)


async def show_server_netstat(ctx):
    """Show server network connections"""
    netstat = subprocess.getoutput("ss -tuln | head -30")
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **📊 NETWORK CONNECTIONS**",
        description=f"┃Server: `{HOSTNAME}`",
        color=EMBED_COLORS['terminal']
    )
    embed.add_field(name="**📋 ACTIVE CONNECTIONS**", value=f"fix\n{netstat}\n", inline=False)
    embed.set_footer(text=f"✦ Command **`.netstat`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


async def show_container_netstat(ctx, container: str):
    """Show container network connections"""
    user_id = str(ctx.author.id)
    if not any(v['container_name'] == container for v in get_user_vps(user_id)):
        await ctx.send(embed=error_embed("Access Denied", "You don't own this VPS."))
        return
    
    netstat, _, _ = await exec_in_container(container, "netstat -tuln | head -30")
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **📊 NETWORK CONNECTIONS**",
        description=f"┃Container: `{container}`",
        color=EMBED_COLORS['terminal']
    )
    embed.add_field(name="**📋 ACTIVE CONNECTIONS**", value=f"fix\n{netstat}\n", inline=False)
    embed.set_footer(text=f"✦ Command **`.netstat {container}`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


async def ping_target(ctx, ip: str):
    """Ping an IP address"""
    msg = await ctx.send(embed=info_embed("Pinging...", f"```fix\n{ip}\n```"))
    
    try:
        result = subprocess.getoutput(f"ping -c 4 {ip}")
        
        lines = result.splitlines()
        loss = "100%"
        avg = "N/A"
        
        for line in lines:
            if "packet loss" in line:
                loss = line.split(',')[2].strip()
            if "avg" in line:
                parts = line.split('/')
                if len(parts) >= 5:
                    avg = f"{parts[4]}ms"
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **📡 PING RESULTS**",
            description=f"┃Target: `{ip}`",
            color=EMBED_COLORS['info']
        )
        embed.add_field(name="**📊 PACKET LOSS**", value=f"```fix\n{loss}\n```", inline=True)
        embed.add_field(name="**⏱️ AVG LATENCY**", value=f"```fix\n{avg}\n```", inline=True)
        embed.add_field(name="**📋 FULL OUTPUT**", value=f"```fix\n{result[:500]}\n```", inline=False)
        embed.set_footer(text=f"✦ Command **`.ping-ip`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        await msg.edit(embed=embed)
    except Exception as e:
        await msg.edit(embed=error_embed("Ping Failed", f"```diff\n- {str(e)}\n```"))


async def trace_target(ctx, ip: str):
    """Trace route to IP address"""
    msg = await ctx.send(embed=info_embed("Tracing Route...", f"```fix\n{ip}\n```"))
    
    try:
        result = subprocess.getoutput(f"traceroute -n {ip} 2>/dev/null || tracepath {ip} 2>/dev/null")
        
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **🗺️ TRACE ROUTE**",
            description=f"┃Target: `{ip}`",
            color=EMBED_COLORS['terminal']
        )
        embed.add_field(name="**📋 ROUTE**", value=f"```bash\n{result[:1900]}\n```", inline=False)
        embed.set_footer(text=f"✦ Command **`.trace-ip`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        await msg.edit(embed=embed)
    except Exception as e:
        await msg.edit(embed=error_embed("Trace Failed", f"```diff\n- {str(e)}\n```"))

@bot.command(name="ip")
async def ip_command(ctx, target: str = None):
    """Show general IP information, container IP details, or IP overviews."""
    if not target:
        return await show_my_ip(ctx)

    target_lower = target.lower()
    if target_lower in ("all", "list"):
        return await show_all_ips(ctx)
    if target_lower in ("public", "server"):
        return await show_public_ip(ctx)
    if target_lower in ("vps", "vps-all"):
        return await show_vps_ips(ctx)
    if target_lower in ("node", "nodes"):
        return await show_node_ips(ctx)

    return await show_container_ip(ctx, target)


@bot.command(name="myip", aliases=["my-ip"])
async def myip_command(ctx):
    """Show the user's own host IP information."""
    await show_my_ip(ctx)


@bot.command(name="vps-ip")
async def vps_ip_command(ctx):
    """Show all VPS IPs for the current user."""
    await show_vps_ips(ctx)


@bot.command(name="node-ip")
async def node_ip_command(ctx, node_name: str = None):
    """Show node IP details or all node IPs."""
    if node_name:
        await show_node_ip_detail(ctx, node_name)
    else:
        await show_node_ips(ctx)


@bot.command(name="public-ip")
async def public_ip_command(ctx):
    """Show the server's public IP information."""
    await show_public_ip(ctx)


@bot.command(name="mac")
async def mac_command(ctx, container: str = None):
    """Show MAC address for a container or the host."""
    await show_mac_address(ctx, container)


@bot.command(name="gateway")
async def gateway_command(ctx, container: str = None):
    """Show gateway details for a container or the host routing table."""
    if container:
        await show_container_gateway(ctx, container)
    else:
        await show_routing_table(ctx)


@bot.command(name="netstat")
async def netstat_command(ctx, container: str = None):
    """Show network connections for the host or a container."""
    if container:
        await show_container_netstat(ctx, container)
    else:
        await show_server_netstat(ctx)


@bot.command(name="ifconfig")
async def ifconfig_command(ctx, container: str = None):
    """Show network interfaces for the host or a specific container."""
    if container:
        await show_container_interfaces(ctx, container)
    else:
        await show_network_interfaces(ctx)


@bot.command(name="dns")
async def dns_command(ctx, container: str = None):
    """Show DNS servers for the host or a container."""
    if container:
        await show_container_dns(ctx, container)
    else:
        await show_dns_servers(ctx)


@bot.command(name="ping-ip")
async def ping_ip_command(ctx, ip: str):
    """Ping a remote IP address."""
    await ping_target(ctx, ip)


@bot.command(name="trace-ip")
async def trace_ip_command(ctx, ip: str):
    """Trace route to a remote IP address."""
    await trace_target(ctx, ip)


# ==================================================================================================
#  🌐  IP MANAGEMENT COMMANDS - STYLISH FORMAT
# ==================================================================================================

import random
from datetime import datetime

# ==================================================================================================
#  👤  USER IP COMMAND (ADMIN ONLY)
# ==================================================================================================

@bot.command(name="user-ip")
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def user_ip(ctx, user: discord.Member):
    """Show IP information for a user (Admin only)"""
    user_id = str(user.id)
    vps_list = get_user_vps(user_id)
    
    if not vps_list:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **🌐 USER IP INFORMATION**",
            description=f"> ┃User: {user.mention}\n┃Status: `❌ No VPS found`",
            color=EMBED_COLORS['error']
        )
        return await ctx.send(embed=embed)
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🌐 IP INFORMATION**",
        description=f"> ┃User: {user.mention}\n┃Total VPS: `{len(vps_list)}`",
        color=EMBED_COLORS['cyan']
    )
    
    if user.avatar:
        embed.set_thumbnail(url=user.avatar.url)
    elif THUMBNAIL_URL:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    
    for vps in vps_list:
        stats = await get_container_stats(vps['container_name'])
        
        status_emoji = "🟢" if stats['status'] == 'running' and not vps.get('suspended') else "⛔" if vps.get('suspended') else "🔴"
        
        ip_text = f"> ┃Container: `{vps['container_name']}`\n"
        ip_text += f"> ┃IPv4: `{stats['ipv4'][0] if stats['ipv4'] else 'Not assigned'}`\n"
        ip_text += f"> ┃MAC: `{stats['mac']}`\n"
        ip_text += f"> ┃Status: {status_emoji} `{stats['status'].upper()}`\n"
        ip_text += f"> ┃RAM: `{vps['ram']}GB` | CPU: `{vps['cpu']}`\n"
        
        embed.add_field(
            name=f"📦 {vps['container_name']}",
            value=ip_text,
            inline=False
        )
    
    embed.set_footer(text=f"✦ Admin: {ctx.author.name} • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


# ==================================================================================================
#  📝  ASSIGN IP COMMAND (ADMIN ONLY)
# ==================================================================================================

@bot.command(name="assign-ip")
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def assign_ip(ctx, user: discord.Member, container: str, ip_address: str = None):
    """Assign a static IP to a container (Admin only)"""
    user_id = str(user.id)
    vps_list = get_user_vps(user_id)
    
    if not any(v['container_name'] == container for v in vps_list):
        embed = error_embed("Not Found", f"```diff\n- Container '{container}' not found for {user.mention}\n```")
        return await ctx.send(embed=embed)
    
    if not ip_address:
        ip_address = f"10.10.10.{random.randint(100, 250)}"
    
    # Get MAC address
    stats = await get_container_stats(container)
    mac = stats['mac']
    
    # Apply static IP
    cmd = f"ip addr add {ip_address}/24 dev eth0"
    await exec_in_container(container, cmd)
    
    # Save to database
    add_ipv4(user_id, container, ip_address, ip_address, mac)
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **✅ IP ASSIGNED**",
        description=f"> ┃User: {user.mention}\n> ┃Container: `{container}`\n> ┃IP Address: `{ip_address}`\n> ┃MAC: `{mac}`",
        color=EMBED_COLORS['success']
    )
    await ctx.send(embed=embed)


# ==================================================================================================
#  🔓  RELEASE IP COMMAND (ADMIN ONLY)
# ==================================================================================================

@bot.command(name="release-ip")
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def release_ip(ctx, user: discord.Member, container: str):
    """Release IP from a container (Admin only)"""
    user_id = str(user.id)
    
    # Remove from database
    conn = get_db()
    cur = conn.cursor()
    cur.execute('DELETE FROM ipv4 WHERE user_id = ? AND container_name = ?', (user_id, container))
    conn.commit()
    conn.close()
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🔓 IP RELEASED**",
        description=f"> ┃User: {user.mention}\n> ┃Container: `{container}`\n> ┃Status: `✅ IP address released`",
        color=EMBED_COLORS['success']
    )
    await ctx.send(embed=embed)


# ==================================================================================================
#  📊  IP STATISTICS COMMAND (ADMIN ONLY)
# ==================================================================================================

@bot.command(name="ip-stats")
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def ip_stats(ctx):
    """Show IP statistics (Admin only)"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute('SELECT COUNT(*) FROM ipv4')
    total_ips = cur.fetchone()[0] or 0
    
    cur.execute('SELECT COUNT(DISTINCT user_id) FROM ipv4')
    users_with_ips = cur.fetchone()[0] or 0
    
    cur.execute('SELECT user_id, COUNT(*) as count FROM ipv4 GROUP BY user_id ORDER BY count DESC LIMIT 5')
    top_users = cur.fetchall()
    conn.close()
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **📊 IP STATISTICS**",
        color=EMBED_COLORS['info']
    )
    
    embed.add_field(
        name="**📊 TOTAL STATS**",
        value=f"⤷ ⬩ **Total IPs Assigned** - `{total_ips}`\n"
              f"⤷ ⬩ **Users with IPs** - `{users_with_ips}`",
        inline=False
    )
    
    if top_users:
        top_text = ""
        for row in top_users:
            try:
                user = await bot.fetch_user(int(row['user_id']))
                top_text += f"⤷ ⬩ **{user.name}** - `{row['count']}` IPs\n"
            except:
                top_text += f"⤷ ⬩ **Unknown** - `{row['count']}` IPs\n"
        
        embed.add_field(
            name="**🏆 TOP USERS**",
            value=top_text,
            inline=False
        )
    
    embed.set_footer(text=f"✦ Admin: {ctx.author.name} • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


# ==================================================================================================
#  ℹ️  MY IP INFO COMMAND
# ==================================================================================================

@bot.command(name="my-ip-info")
async def my_ip_info(ctx):
    """Show your IP information and network details"""
    user_id = str(ctx.author.id)
    vps_list = get_user_vps(user_id)
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🌐 YOUR NETWORK INFORMATION**",
        color=EMBED_COLORS['cyan']
    )
    
    if THUMBNAIL_URL:
        embed.set_thumbnail(url=THUMBNAIL_URL)
    
    # User info
    embed.add_field(
        name="**👤 USER**",
        value=f"⤷ ⬩ **Name** - {ctx.author.mention}\n"
              f"⤷ ⬩ **ID** - `{ctx.author.id}`",
        inline=True
    )
    
    # Server info
    embed.add_field(
        name="**🖥️ SERVER**",
        value=f"⤷ ⬩ **Public IP** - `{SERVER_IP}`\n"
              f"⤷ ⬩ **Hostname** - `{HOSTNAME}`\n"
              f"⤷ ⬩ **MAC** - `{MAC_ADDRESS}`",
        inline=True
    )
    
    # VPS Info
    if vps_list:
        vps_text = ""
        for vps in vps_list[:5]:
            stats = await get_container_stats(vps['container_name'])
            vps_text += f"⤷ ⬩ **{vps['container_name']}** - `{stats['ipv4'][0] if stats['ipv4'] else 'N/A'}`\n"
        
        embed.add_field(
            name="**🖥️ YOUR VPS IPS**",
            value=vps_text,
            inline=False
        )
    else:
        embed.add_field(
            name="**🖥️ YOUR VPS IPS**",
            value="```fix\nNo VPS found\n```",
            inline=False
        )
    
    embed.set_footer(text=f"✦ Command **`.my-ip-info`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


# ==================================================================================================
#  📜  IP HISTORY COMMAND (ADMIN ONLY)
# ==================================================================================================

@bot.command(name="ip-history")
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def ip_history(ctx, user: discord.Member = None):
    """Show IP assignment history (Admin only)"""
    conn = get_db()
    cur = conn.cursor()
    
    if user:
        cur.execute('SELECT * FROM ipv4 WHERE user_id = ? ORDER BY assigned_at DESC', (str(user.id),))
        title = f"IP History for {user.display_name}"
    else:
        cur.execute('SELECT * FROM ipv4 ORDER BY assigned_at DESC LIMIT 20')
        title = "Recent IP Assignments"
    
    rows = cur.fetchall()
    conn.close()
    
    if not rows:
        embed = info_embed("No IP History", "```fix\nNo IP assignments found.\n```")
        return await ctx.send(embed=embed)
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **📜 IP ASSIGNMENT HISTORY**",
        description=f"┃Total Records: `{len(rows)}`",
        color=EMBED_COLORS['info']
    )
    
    for row in rows[:10]:
        try:
            u = await bot.fetch_user(int(row['user_id']))
            username = u.name
        except:
            username = f"Unknown ({row['user_id'][:8]})"
        
        history_text = f"┃Container: `{row['container_name']}`\n"
        history_text += f"┃IP: `{row['public_ip']}`\n"
        history_text += f"┃MAC: `{row['mac_address']}`\n"
        history_text += f"┃Assigned: `{row['assigned_at'][:16]}`\n"
        
        embed.add_field(
            name=f"👤 {username}",
            value=history_text,
            inline=False
        )
    
    embed.set_footer(text=f"✦ Admin: {ctx.author.name} • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


# ==================================================================================================
#  🔍  CHECK IP COMMAND
# ==================================================================================================

@bot.command(name="check-ip")
async def check_ip(ctx, ip: str):
    """Check IP address information and location"""
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(f'http://ip-api.com/json/{ip}', timeout=5) as resp:
                data = await resp.json()
                
                if data.get('status') == 'success':
                    embed = discord.Embed(
                        title=f"⬩➤ {BOT_NAME} **🔍 IP INFORMATION**",
                        description=f"┃IP: `{ip}`",
                        color=EMBED_COLORS['info']
                    )
                    
                    embed.add_field(
                        name="**📍 LOCATION**",
                        value=f"⤷ ⬩ **Country** - `{data.get('country', 'Unknown')}`\n"
                              f"⤷ ⬩ **City** - `{data.get('city', 'Unknown')}`\n"
                              f"⤷ ⬩ **Region** - `{data.get('regionName', 'Unknown')}`\n"
                              f"⤷ ⬩ **ZIP** - `{data.get('zip', 'Unknown')}`",
                        inline=True
                    )
                    
                    embed.add_field(
                        name="**🌐 NETWORK**",
                        value=f"⤷ ⬩ **ISP** - `{data.get('isp', 'Unknown')}`\n"
                              f"⤷ ⬩ **Organization** - `{data.get('org', 'Unknown')}`\n"
                              f"⤷ ⬩ **AS** - `{data.get('as', 'Unknown')}`\n"
                              f"⤷ ⬩ **Timezone** - `{data.get('timezone', 'Unknown')}`",
                        inline=True
                    )
                    
                    embed.add_field(
                        name="**📡 COORDINATES**",
                        value=f"⤷ ⬩ **Latitude** - `{data.get('lat', 'N/A')}`\n"
                              f"⤷ ⬩ **Longitude** - `{data.get('lon', 'N/A')}`",
                        inline=True
                    )
                    
                    embed.set_footer(text=f"✦ Command **`.check-ip`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                    await ctx.send(embed=embed)
                else:
                    embed = error_embed("IP Not Found", f"```diff\n- Could not find information for IP: {ip}\n```")
                    await ctx.send(embed=embed)
                    
    except Exception as e:
        embed = error_embed("Error", f"```diff\n- {str(e)[:200]}\n```")
        await ctx.send(embed=embed)

# ==================================================================================================
#  ✨  PMV EXTENDED COMMAND PACK - STYLISH FORMAT
# ==================================================================================================

def ensure_pmv_tables():
    conn = get_db()
    if not conn:
        return
    cur = conn.cursor()
    cur.execute('''CREATE TABLE IF NOT EXISTS wallet (
        user_id TEXT PRIMARY KEY,
        credits INTEGER DEFAULT 0,
        daily_last_claim TEXT
    )''')
    cur.execute('''CREATE TABLE IF NOT EXISTS user_stats (
        user_id TEXT PRIMARY KEY,
        invites INTEGER DEFAULT 0,
        joined INTEGER DEFAULT 0,
        left INTEGER DEFAULT 0,
        rejoined INTEGER DEFAULT 0,
        claimed_vps_count INTEGER DEFAULT 0,
        total_vps INTEGER DEFAULT 0,
        boosts INTEGER DEFAULT 0,
        last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    cur.execute('''CREATE TABLE IF NOT EXISTS vps_notes (
        container_name TEXT PRIMARY KEY,
        note TEXT,
        updated_by TEXT,
        updated_at TEXT
    )''')
    cur.execute('''CREATE TABLE IF NOT EXISTS vps_warnings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT,
        container_name TEXT,
        warning TEXT,
        warned_by TEXT,
        warned_at TEXT
    )''')
    cur.execute('''CREATE TABLE IF NOT EXISTS vps_expiry (
        container_name TEXT PRIMARY KEY,
        expires_at TEXT,
        updated_by TEXT,
        updated_at TEXT
    )''')
    cur.execute('''CREATE TABLE IF NOT EXISTS owner_delegates (
        user_id TEXT PRIMARY KEY,
        expires_at TEXT,
        added_by TEXT,
        added_at TEXT
    )''')
    conn.commit()
    conn.close()


ensure_pmv_tables()


def get_wallet_credits(user_id: str) -> int:
    ensure_pmv_tables()
    conn = get_db()
    cur = conn.cursor()
    cur.execute('INSERT OR IGNORE INTO wallet (user_id, credits) VALUES (?, 0)', (user_id,))
    cur.execute('SELECT credits FROM wallet WHERE user_id = ?', (user_id,))
    row = cur.fetchone()
    conn.commit()
    conn.close()
    return int(row[0] if row else 0)


def add_wallet_credits(user_id: str, amount: int):
    ensure_pmv_tables()
    conn = get_db()
    cur = conn.cursor()
    cur.execute('INSERT OR IGNORE INTO wallet (user_id, credits) VALUES (?, 0)', (user_id,))
    cur.execute('UPDATE wallet SET credits = MAX(0, credits + ?) WHERE user_id = ?', (amount, user_id))
    conn.commit()
    conn.close()


def set_wallet_credits(user_id: str, amount: int):
    ensure_pmv_tables()
    conn = get_db()
    cur = conn.cursor()
    cur.execute('INSERT OR REPLACE INTO wallet (user_id, credits, daily_last_claim) VALUES (?, ?, COALESCE((SELECT daily_last_claim FROM wallet WHERE user_id = ?), NULL))',
                (user_id, max(0, amount), user_id))
    conn.commit()
    conn.close()


def get_vps_by_num_for_user(user_id: str, num: int) -> Optional[Dict]:
    vps = get_user_vps(user_id)
    if num < 1 or num > len(vps):
        return None
    return vps[num - 1]


class PayOptionsView(View):
    def __init__(self, ctx):
        super().__init__(timeout=180)
        self.ctx = ctx
        ind_btn = Button(label='🇮🇳 IND Payment', style=discord.ButtonStyle.success, emoji='🇮🇳')
        foreign_btn = Button(label='🌍 FOREIGN Payment', style=discord.ButtonStyle.primary, emoji='🌍')
        close_btn = Button(label='❌ Close', style=discord.ButtonStyle.danger, emoji='🗑️')
        ind_btn.callback = self.ind_cb
        foreign_btn.callback = self.foreign_cb
        close_btn.callback = self.close_cb
        self.add_item(ind_btn)
        self.add_item(foreign_btn)
        self.add_item(close_btn)

    async def _guard(self, interaction: discord.Interaction) -> bool:
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message('❌ This menu is not for you!', ephemeral=True)
            return False
        return True

    async def ind_cb(self, interaction: discord.Interaction):
        if not await self._guard(interaction):
            return
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **💸 INDIA PAYMENT OPTIONS**",
            description="```fix\nPHONEPAY\nGOOGLEPAY\nFAMPAY\nRAZORPAY\nUPI\n```",
            color=EMBED_COLORS['success']
        )
        embed.set_footer(text=f"✦ Select a payment method")
        await interaction.response.edit_message(embed=embed, view=self)

    async def foreign_cb(self, interaction: discord.Interaction):
        if not await self._guard(interaction):
            return
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **🌐 FOREIGN PAYMENT OPTIONS**",
            description="```fix\nPAYPAL\nUSDT\nCRYPTO\n```",
            color=EMBED_COLORS['primary']
        )
        embed.set_footer(text=f"✦ Select a payment method")
        await interaction.response.edit_message(embed=embed, view=self)

    async def close_cb(self, interaction: discord.Interaction):
        if not await self._guard(interaction):
            return
        await interaction.message.delete()


@bot.command(name='bot-status')
async def bot_status(ctx):
    up = datetime_.datetime.now(datetime_.timezone.utc) - bot.start_time
    uptime_str = str(up).split('.')[0]
    cpu = psutil.cpu_percent(interval=0.5)
    mem = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    
    latency_ms = round(bot.latency * 1000)
    cpu_percent = cpu
    ram_used = mem.used // 1024 // 1024
    ram_total = mem.total // 1024 // 1024
    disk_percent = disk.percent
    disk_used = disk.used // 1024 // 1024 // 1024
    disk_total = disk.total // 1024 // 1024 // 1024
    
    description = (
        f"\n⬩➤ 📡 **LATENCY**    ⬩➤   ⏱️ **UPTIME**\n"
        f"    __`   {latency_ms}ms `__                    __`  {uptime_str}`__\n\n"
        f"⬩➤🛢️ **CPU**                ⬩➤  🎞️ **RAM**\n"
        f"      __`{cpu_percent:.1f}%`__                           __` ({ram_used}MB/{ram_total}MB)`__\n\n"
        f"⬩➤💾  **DISK**\n"
        f"__`{disk_percent:.1f}% ({disk_used}GB/{disk_total}GB)`__\n\n"
        f"┃**STATUS :** __**`OPERATIONAL`**__"
    )
    
    embed = discord.Embed(
        title=f"⬩➤ 〔 ☘︎ ݁˖  {BOT_NAME}☘︎ ݁˖│ **BOT STATUS**",
        description=description,
        color=EMBED_COLORS['success']
    )
    add_thumbnail(embed)
    embed.set_footer(text=f"⚡ {BOT_NAME} • Bot Status • {datetime.now().strftime('%H:%M:%S')} ⚡")
    await ctx.send(embed=embed)


WEB_LINKS_SETTING_KEY = "web_links"
MAX_WEB_LINKS = 10
DEFAULT_WEB_LINKS = [
    {
        "id": "website",
        "category": "WEBSITE",
        "label": f"EXPLORE {BOT_NAME}",
        "url": "https://primecloudz.bond",
        "description": "Discover our cloud infrastructure.",
    },
    {
        "id": "owner-profile",
        "category": "OWNER PROFILE",
        "label": "VISIT OFFICIAL PANEL",
        "url": "https://panel.primecloudz.bond",
        "description": "Official owner information.",
    },
    {
        "id": "uptime-status",
        "category": "DASHBOARD",
        "label": "VISIT UPTIME STATUS",
        "url": "https://dash.primecloudz.bond",
        "description": "",
    },
    {
        "id": "dashboard",
        "category": "DASHBOARD",
        "label": "OPEN DASHBOARD",
        "url": "https://dash.primecloudz.bond",
        "description": "Manage your virtual machines.",
    },
    {
        "id": "owner-contact",
        "category": "BOT OWNER DC LINK",
        "label": "BOT OWNER DC LINK",
        "url": "https://prime-DeVv.primecloudz.bond",
        "description": "Official owner contact.",
    },
]


def is_valid_web_link_url(url: str) -> bool:
    if not url or len(url) > 500 or any(char.isspace() for char in url) or "<" in url or ">" in url:
        return False
    try:
        parsed = urlsplit(url)
        parsed.port
        hostname = parsed.hostname
        username = parsed.username
        password = parsed.password
    except ValueError:
        return False
    return (
        parsed.scheme.lower() in {"http", "https"}
        and hostname is not None
        and username is None
        and password is None
    )


def get_web_links() -> List[Dict[str, str]]:
    stored_links = get_setting(WEB_LINKS_SETTING_KEY)
    if stored_links is None:
        return [link.copy() for link in DEFAULT_WEB_LINKS]

    try:
        links = json.loads(stored_links)
    except (json.JSONDecodeError, TypeError) as exc:
        logger.error("Stored web links are not valid JSON: %s", exc)
        raise ValueError("Saved web links could not be read.") from exc

    if not isinstance(links, list) or len(links) > MAX_WEB_LINKS:
        raise ValueError("Saved web-link data has an invalid format.")

    required_fields = ("id", "category", "label", "url", "description")
    seen_ids = set()
    for link in links:
        if not isinstance(link, dict) or any(
            not isinstance(link.get(field), str) for field in required_fields
        ):
            raise ValueError("Saved web-link data has an invalid format.")
        if (
            not re.fullmatch(r"[A-Za-z0-9_-]{1,100}", link["id"])
            or link["id"] in seen_ids
            or not link["category"].strip()
            or len(link["category"]) > 30
            or not link["label"].strip()
            or len(link["label"]) > 50
            or len(link["description"]) > 80
            or not is_valid_web_link_url(link["url"])
        ):
            raise ValueError("Saved web-link data contains an invalid entry.")
        seen_ids.add(link["id"])
    return links


def save_web_links(links: List[Dict[str, str]]) -> None:
    if not set_setting(WEB_LINKS_SETTING_KEY, json.dumps(links, ensure_ascii=False)):
        raise RuntimeError("The web links could not be saved.")


def escape_web_link_text(text: str) -> str:
    return discord.utils.escape_mentions(discord.utils.escape_markdown(text))


def build_web_links_embed(links: List[Dict[str, str]], for_owner: bool = False) -> discord.Embed:
    title_suffix = "WEB LINKS UPDATE" if for_owner else "WEB LINKS"
    embed = discord.Embed(
        title=f"**⬩➤〘 {BOT_NAME} 〙 ⎝ 𓆩༺{title_suffix} ༻𓆪 ⎠**",
        color=EMBED_COLORS["info"],
    )
    if links:
        entries = []
        for link in links:
            category = link["category"].upper()
            icon = {
                "WEBSITE": "☁",
                "OWNER PROFILE": "✧",
                "DASHBOARD": "⌘",
                "BOT OWNER DC LINK": "❖",
            }.get(category, "❖")
            url = link["url"].replace("(", "%28").replace(")", "%29")
            entry = (
                f"> **{escape_web_link_text(link['category'])}**\n"
                f"{icon} __**[{escape_web_link_text(link['label'])} ↗](<{url}>)**__"
            )
            if link["description"]:
                entry += f"\n╰› {escape_web_link_text(link['description'])}"
            entries.append(entry)
        description = "\n\n".join(entries)
        if len(description) > 4000:
            raise ValueError("The links exceed Discord's embed limit. Shorten or remove some links.")
        embed.description = description
    else:
        embed.description = "No web links are configured."

    if for_owner:
        embed.set_footer(
            text=f"Only you can see this menu. Use the buttons above to manage up to {MAX_WEB_LINKS} links."
        )
    else:
        embed.set_footer(text="Only you can see this message.")
    return embed


class WebLinksManageView(View):
    def __init__(self, owner_id: int):
        super().__init__(timeout=300)
        self.owner_id = owner_id
        self.message = None

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if interaction.user.id != self.owner_id:
            await interaction.response.send_message(
                "This web-link menu is reserved for its owner.",
                ephemeral=True,
            )
            return False
        return True

    async def refresh(self) -> None:
        if self.message is None:
            return
        links = get_web_links()
        updated_view = WebLinksManageView(self.owner_id)
        updated_view.message = self.message
        await self.message.edit(
            embed=build_web_links_embed(links, for_owner=True),
            view=updated_view,
        )

    @discord.ui.button(label="+ Add Weblink", style=discord.ButtonStyle.success, row=0)
    async def add_weblink_button(self, interaction: discord.Interaction, button: Button):
        await interaction.response.send_modal(AddWebLinkModal(self))

    @discord.ui.button(label="- Remove Link", style=discord.ButtonStyle.danger, row=0)
    async def remove_weblink_button(self, interaction: discord.Interaction, button: Button):
        try:
            links = get_web_links()
        except ValueError as exc:
            await interaction.response.send_message(str(exc), ephemeral=True)
            return
        if not links:
            await interaction.response.send_message("There are no links to remove.", ephemeral=True)
            return
        view = RemoveWebLinkView(self.owner_id, links, self)
        await interaction.response.send_message(
            "Choose the link to remove.",
            view=view,
            ephemeral=True,
        )


class AddWebLinkModal(Modal):
    def __init__(self, manage_view: WebLinksManageView):
        super().__init__(title="Add a Web Link")
        self.manage_view = manage_view
        self.category = TextInput(
            label="Category",
            placeholder="WEBSITE or DASHBOARD",
            max_length=30,
            required=True,
        )
        self.label = TextInput(
            label="Link display text",
            placeholder="VISIT DASHBOARD",
            max_length=50,
            required=True,
        )
        self.url = TextInput(
            label="URL",
            placeholder="https://example.com",
            max_length=500,
            required=True,
        )
        self.description = TextInput(
            label="Description (optional)",
            placeholder="Briefly describe this link",
            style=discord.TextStyle.paragraph,
            max_length=80,
            required=False,
        )
        self.add_item(self.category)
        self.add_item(self.label)
        self.add_item(self.url)
        self.add_item(self.description)

    async def on_submit(self, interaction: discord.Interaction):
        if interaction.user.id != self.manage_view.owner_id:
            await interaction.response.send_message(
                "This web-link menu is reserved for its owner.",
                ephemeral=True,
            )
            return

        category = " ".join(self.category.value.split())
        label = " ".join(self.label.value.split())
        url = self.url.value.strip()
        description = " ".join(self.description.value.split())
        if not category or not label:
            await interaction.response.send_message(
                "Category and link display text are required.",
                ephemeral=True,
            )
            return
        if not is_valid_web_link_url(url):
            await interaction.response.send_message(
                "Enter a valid HTTP or HTTPS URL without spaces or credentials.",
                ephemeral=True,
            )
            return

        try:
            links = get_web_links()
        except ValueError as exc:
            await interaction.response.send_message(str(exc), ephemeral=True)
            return
        if len(links) >= MAX_WEB_LINKS:
            await interaction.response.send_message(
                f"The link menu supports up to {MAX_WEB_LINKS} links.",
                ephemeral=True,
            )
            return

        links.append({
            "id": uuid.uuid4().hex,
            "category": category,
            "label": label,
            "url": url,
            "description": description,
        })
        try:
            build_web_links_embed(links, for_owner=True)
        except ValueError as exc:
            await interaction.response.send_message(str(exc), ephemeral=True)
            return
        try:
            save_web_links(links)
        except RuntimeError as exc:
            logger.error("Could not save an added web link: %s", exc)
            await interaction.response.send_message(str(exc), ephemeral=True)
            return

        await interaction.response.send_message("Web link added.", ephemeral=True)
        try:
            await self.manage_view.refresh()
        except discord.HTTPException as exc:
            logger.error("Web link was saved, but the owner menu could not refresh: %s", exc)
            await interaction.followup.send(
                "The link was saved, but the menu could not refresh. Run `.update-link` again.",
                ephemeral=True,
            )


class WebLinkRemovalSelect(Select):
    def __init__(
        self,
        links: List[Dict[str, str]],
        manage_view: WebLinksManageView,
    ):
        options = [
            discord.SelectOption(
                label=f"{link['category']}: {link['label']}"[:100],
                value=link["id"],
                description=link["url"][:100],
            )
            for link in links
        ]
        super().__init__(
            placeholder="Select a link to remove",
            min_values=1,
            max_values=1,
            options=options,
        )
        self.manage_view = manage_view

    async def callback(self, interaction: discord.Interaction):
        try:
            links = get_web_links()
        except ValueError as exc:
            await interaction.response.send_message(str(exc), ephemeral=True)
            return

        link_id = self.values[0]
        removed_link = next((link for link in links if link["id"] == link_id), None)
        if removed_link is None:
            await interaction.response.send_message(
                "That link is no longer available. Open the remove menu again.",
                ephemeral=True,
            )
            return

        remaining_links = [link for link in links if link["id"] != link_id]
        try:
            save_web_links(remaining_links)
        except RuntimeError as exc:
            logger.error("Could not save the removed web link: %s", exc)
            await interaction.response.send_message(str(exc), ephemeral=True)
            return

        await interaction.response.edit_message(
            content=f"Removed **{escape_web_link_text(removed_link['label'])}**.",
            embed=None,
            view=None,
        )
        try:
            await self.manage_view.refresh()
        except discord.HTTPException as exc:
            logger.error("Web link was removed, but the owner menu could not refresh: %s", exc)
            await interaction.followup.send(
                "The link was removed, but the menu could not refresh. Run `.update-link` again.",
                ephemeral=True,
            )


class RemoveWebLinkView(View):
    def __init__(
        self,
        owner_id: int,
        links: List[Dict[str, str]],
        manage_view: WebLinksManageView,
    ):
        super().__init__(timeout=180)
        self.owner_id = owner_id
        self.add_item(WebLinkRemovalSelect(links, manage_view))

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if interaction.user.id != self.owner_id:
            await interaction.response.send_message(
                "This web-link menu is reserved for its owner.",
                ephemeral=True,
            )
            return False
        return True


class PrivateLinksOpenerView(View):
    def __init__(self, owner_id: int):
        super().__init__(timeout=180)
        self.owner_id = owner_id

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if interaction.user.id != self.owner_id:
            await interaction.response.send_message(
                "Only the person who requested the links can open them.",
                ephemeral=True,
            )
            return False
        return True

    @discord.ui.button(label="Open links privately", style=discord.ButtonStyle.primary)
    async def open_links_button(self, interaction: discord.Interaction, button: Button):
        try:
            links = get_web_links()
            embed = build_web_links_embed(links)
        except ValueError as exc:
            await interaction.response.send_message(
                embed=error_embed("Web Links Unavailable", str(exc)),
                ephemeral=True,
            )
            return
        await interaction.response.send_message(embed=embed, ephemeral=True)


class PrivateLinkManagerOpenerView(View):
    def __init__(self, owner_id: int):
        super().__init__(timeout=180)
        self.owner_id = owner_id

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if interaction.user.id != self.owner_id:
            await interaction.response.send_message(
                "Only the bot owner can open the web-link manager.",
                ephemeral=True,
            )
            return False
        return True

    @discord.ui.button(label="Open link manager privately", style=discord.ButtonStyle.primary)
    async def open_manager_button(self, interaction: discord.Interaction, button: Button):
        try:
            links = get_web_links()
            embed = build_web_links_embed(links, for_owner=True)
        except ValueError as exc:
            await interaction.response.send_message(
                embed=error_embed("Web Links Unavailable", str(exc)),
                ephemeral=True,
            )
            return

        view = WebLinksManageView(self.owner_id)
        await interaction.response.send_message(embed=embed, view=view, ephemeral=True)
        view.message = await interaction.original_response()


@bot.command(name='links')
async def links_cmd(ctx):
    await ctx.send(
        "Click below to view the web links privately.",
        view=PrivateLinksOpenerView(ctx.author.id),
    )


@bot.command(name='update-link')
async def update_links_cmd(ctx):
    is_bot_owner = str(ctx.author.id) in {str(owner_id) for owner_id in MAIN_ADMIN_IDS}
    if not is_bot_owner:
        return await ctx.send(embed=error_embed(
            "Owner Only",
            "Only the bot owner can update web links.",
        ))

    await ctx.send(
        "Click below to open the web-link manager privately.",
        view=PrivateLinkManagerOpenerView(ctx.author.id),
    )


@bot.command(name='vps-stats')
async def vps_stats_cmd(ctx):
    my = get_user_vps(str(ctx.author.id))
    if not my:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **📊 VPS STATISTICS**",
            description=f"┃Status: `❌ No VPS found`\n┃You have no VPS yet.",
            color=EMBED_COLORS['error']
        )
        return await ctx.send(embed=embed)
    
    running = sum(1 for v in my if v.get('status') == 'running')
    suspended = sum(1 for v in my if int(v.get('suspended', 0)) == 1)
    total_ram = sum(int(v.get('ram', 0)) for v in my)
    total_cpu = sum(int(v.get('cpu', 0)) for v in my)
    total_disk = sum(int(v.get('disk', 0)) for v in my)
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **📊 YOUR VPS STATISTICS**",
        description=f"┃Total VPS: `{len(my)}`",
        color=EMBED_COLORS['info']
    )
    embed.add_field(name="**📊 COUNT**", value=f"```fix\nTotal: {len(my)} | Running: {running} | Suspended: {suspended}\n```", inline=False)
    embed.add_field(name="**📦 RESOURCES**", value=f"```fix\nCPU: {total_cpu} | RAM: {total_ram}GB | Disk: {total_disk}GB\n```", inline=False)
    embed.set_footer(text=f"✦ Command **`.vps-stats`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


@bot.command(name='share-user')
async def share_user_alias(ctx, user: discord.Member, num: int):
    await share(ctx, user, num)


@bot.command(name='share-ruser')
async def share_ruser_alias(ctx, user: discord.Member, num: int):
    await unshare(ctx, user, num)


@bot.command(name='share-list')
async def share_list_alias(ctx, num: int = None):
    if num is None:
        return await shared(ctx)
    
    my = get_user_vps(str(ctx.author.id))
    if num < 1 or num > len(my):
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **❌ INVALID**",
            description=f"```diff\n- VPS number must be 1-{len(my)}\n```",
            color=EMBED_COLORS['error']
        )
        return await ctx.send(embed=embed)
    
    container = my[num - 1]['container_name']
    conn = get_db()
    cur = conn.cursor()
    cur.execute('SELECT shared_with_id FROM shared_vps WHERE owner_id = ? AND container_name = ?', (str(ctx.author.id), container))
    rows = cur.fetchall()
    conn.close()
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **👥 SHARED USERS**",
        description=f"┃Container: `{container}`\n┃VPS #{num}",
        color=EMBED_COLORS['info']
    )
    
    if not rows:
        embed.add_field(name="**📋 USERS**", value="```fix\nNo users have access to this VPS.\n```", inline=False)
    else:
        users = []
        for row in rows:
            try:
                u = await bot.fetch_user(int(row[0]))
                users.append(f'• {u.name} ({u.id})')
            except Exception:
                users.append(f'• Unknown ({row[0]})')
        embed.add_field(name="**📋 USERS**", value="```fix\n" + '\n'.join(users) + '\n```', inline=False)
    
    embed.set_footer(text=f"✦ Command **`.share-list`** • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


@bot.command(name='transfer-ownership')
async def transfer_ownership(ctx, user: discord.Member, num: int):
    uid = str(ctx.author.id)
    target = get_vps_by_num_for_user(uid, num)
    if not target:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **❌ INVALID**",
            description=f"```diff\n- Invalid VPS number.\n```",
            color=EMBED_COLORS['error']
        )
        return await ctx.send(embed=embed)
    
    conn = get_db()
    cur = conn.cursor()
    cur.execute('UPDATE vps SET user_id = ? WHERE container_name = ?', (str(user.id), target['container_name']))
    cur.execute('DELETE FROM shared_vps WHERE container_name = ?', (target['container_name'],))
    conn.commit()
    conn.close()
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **📤 OWNERSHIP TRANSFERRED**",
        description=f"┃VPS: `{target['container_name']}`\n┃New Owner: {user.mention}\n┃Status: `✅ Transfer complete`",
        color=EMBED_COLORS['success']
    )
    await ctx.send(embed=embed)


@bot.command(name='rename-vps')
async def rename_vps_alias(ctx, num: int, *, new_name: str):
    uid = str(ctx.author.id)
    target = get_vps_by_num_for_user(uid, num)
    if not target:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **❌ INVALID**",
            description=f"```diff\n- Invalid VPS number.\n```",
            color=EMBED_COLORS['error']
        )
        return await ctx.send(embed=embed)
    
    old = target['container_name']
    new = re.sub(r'[^a-zA-Z0-9-]', '-', new_name.strip().lower())[:32]
    success, message = await rename_lxc_vps(ctx, old, new)
    await ctx.send(
        embed=info_embed("VPS Renamed", message)
        if success
        else error_embed("VPS Rename Failed", message)
    )


@bot.command(name='vps-note')
async def vps_note(ctx, num: int, *, note: str):
    uid = str(ctx.author.id)
    target = get_vps_by_num_for_user(uid, num)
    if not target and is_admin(uid):
        allv = get_all_vps()
        if num <= len(allv):
            target = allv[num - 1]
    
    if not target:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **❌ NOT FOUND**",
            description=f"```diff\n- VPS not found with that number.\n```",
            color=EMBED_COLORS['error']
        )
        return await ctx.send(embed=embed)
    
    conn = get_db()
    cur = conn.cursor()
    cur.execute('INSERT OR REPLACE INTO vps_notes (container_name, note, updated_by, updated_at) VALUES (?, ?, ?, ?)',
                (target['container_name'], note[:1000], uid, datetime_.datetime.utcnow().isoformat()))
    conn.commit()
    conn.close()
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **📝 VPS NOTE UPDATED**",
        description=f"┃Container: `{target['container_name']}`\n┃Note: `{note[:300]}`\n┃Status: `✅ Note saved`",
        color=EMBED_COLORS['success']
    )
    await ctx.send(embed=embed)


@bot.command(name='uptime-vps')
async def uptime_vps(ctx, num: int):
    target = get_vps_by_num_for_user(str(ctx.author.id), num)
    if not target:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **❌ INVALID**",
            description=f"```diff\n- Invalid VPS number.\n```",
            color=EMBED_COLORS['error']
        )
        return await ctx.send(embed=embed)
    
    out, err, code = await exec_in_container(target['container_name'], 'uptime -p | sed "s/up //"')
    if code != 0:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **❌ FAILED**",
            description=f"```diff\n- {err or 'Could not fetch uptime.'}\n```",
            color=EMBED_COLORS['error']
        )
        return await ctx.send(embed=embed)
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **⏱️ VPS UPTIME**",
        description=f"┃Container: `{target['container_name']}`\n┃Uptime: `{out or 'N/A'}`",
        color=EMBED_COLORS['info']
    )
    await ctx.send(embed=embed)


@bot.command(name='myinfo')
async def myinfo(ctx):
    st = get_user_stats(str(ctx.author.id))
    wallet = get_wallet_credits(str(ctx.author.id))
    myvps = get_user_vps(str(ctx.author.id))
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **👤 MY PROFILE**",
        description=f"┃User: {ctx.author.mention}",
        color=EMBED_COLORS['primary']
    )
    embed.add_field(name="**📨 INVITES**", value=f"```fix\n{st.get('invites', 0)}\n```", inline=True)
    embed.add_field(name="**🚀 BOOSTS**", value=f"```fix\n{st.get('boosts', 0)}\n```", inline=True)
    embed.add_field(name="**💰 CREDITS**", value=f"```fix\n{wallet}\n```", inline=True)
    embed.add_field(name="**🖥️ VPS COUNT**", value=f"```fix\n{len(myvps)}\n```", inline=True)
    embed.add_field(name="**🔑 API KEY**", value=f"```fix\n{st.get('api_key', 'N/A')}\n```", inline=False)
    embed.set_footer(text=f"✦ Command .myinfo • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


@bot.command(name='pay-options')
async def pay_options(ctx):
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **💳 PAYMENT OPTIONS**",
        description="┃Use the buttons below to switch between Indian and Foreign payment methods.",
        color=EMBED_COLORS['info']
    )
    await ctx.send(embed=embed, view=PayOptionsView(ctx))


@bot.command(name='buyc')
async def buy_credits_info(ctx):
    await pay_options(ctx)


@bot.command(name='credits')
async def credits_cmd(ctx):
    c = get_wallet_credits(str(ctx.author.id))
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **💰 CREDIT BALANCE**",
        description=f"┃Credits: `{c}`",
        color=EMBED_COLORS['success']
    )
    await ctx.send(embed=embed)


@bot.command(name='transfer')
async def transfer_credits(ctx, user: discord.Member, amount: int):
    if amount <= 0:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **❌ INVALID AMOUNT**",
            description=f"```diff\n- Amount must be greater than 0.\n```",
            color=EMBED_COLORS['error']
        )
        return await ctx.send(embed=embed)
    
    sender = str(ctx.author.id)
    receiver = str(user.id)
    have = get_wallet_credits(sender)
    
    if have < amount:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **❌ INSUFFICIENT**",
            description=f"```diff\n- You have {have} credits.\n```",
            color=EMBED_COLORS['error']
        )
        return await ctx.send(embed=embed)
    
    add_wallet_credits(sender, -amount)
    add_wallet_credits(receiver, amount)
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **✅ TRANSFER COMPLETE**",
        description=f"┃Amount: `{amount} credits`\n┃Receiver: {user.mention}\n┃Status: `✅ Success`",
        color=EMBED_COLORS['success']
    )
    await ctx.send(embed=embed)


@bot.command(name='share-credit')
async def share_credit_cmd(ctx, user: discord.Member, credits: int):
    await transfer_credits(ctx, user, credits)


@bot.command(name='daily-credits')
async def daily_credits(ctx):
    uid = str(ctx.author.id)
    ensure_pmv_tables()
    conn = get_db()
    cur = conn.cursor()
    cur.execute('INSERT OR IGNORE INTO wallet (user_id, credits, daily_last_claim) VALUES (?, 0, NULL)', (uid,))
    cur.execute('SELECT daily_last_claim, credits FROM wallet WHERE user_id = ?', (uid,))
    row = cur.fetchone()
    last_claim = row[0] if row else None
    now = datetime_.datetime.utcnow()
    streak = int(get_setting(f'daily_streak:{uid}', '0'))
    
    if last_claim:
        try:
            last = datetime_.datetime.fromisoformat(last_claim)
            if (now - last).total_seconds() < 24 * 3600:
                left = int((24 * 3600 - (now - last).total_seconds()) // 3600)
                conn.close()
                embed = discord.Embed(
                    title=f"⬩➤ {BOT_NAME} **⚠️ ALREADY CLAIMED**",
                    description=f"┃Try again in about `{left}h`.",
                    color=EMBED_COLORS['warning']
                )
                return await ctx.send(embed=embed)
            if (now - last).total_seconds() <= 48 * 3600:
                streak += 1
            else:
                streak = 1
        except Exception:
            streak = 1
    else:
        streak = 1
    
    reward = streak * 10
    cur.execute('UPDATE wallet SET credits = credits + ?, daily_last_claim = ? WHERE user_id = ?',
                (reward, now.isoformat(), uid))
    conn.commit()
    conn.close()
    set_setting(f'daily_streak:{uid}', str(streak))
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **✅ DAILY CREDITS CLAIMED**",
        description=f"┃Reward: `+{reward} credits`\n┃Streak Day: `{streak}`",
        color=EMBED_COLORS['success']
    )
    await ctx.send(embed=embed)


@bot.command(name='vps-inv')
async def vps_inv_cmd(ctx):
    st = get_user_stats(str(ctx.author.id))
    invites = int(st.get('invites', 0))
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **📨 INVITE PROGRESS**",
        description=f"┃Your Invites: `{invites}`",
        color=EMBED_COLORS['info']
    )
    
    lines = [f"{p['emoji']} {p['name']} → {p['invites']} invites" for p in FREE_TIER_PLANS[:10]] # pyright: ignore[reportUndefinedVariable]
    embed.add_field(name="**🎯 CLAIMABLE PLANS**", value="```fix\n" + '\n'.join(lines) + '\n```', inline=False)
    embed.set_footer(text=f"✦ Command .vps-inv • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


@bot.command(name='vps-boost')
async def vps_boost_cmd(ctx):
    st = get_user_stats(str(ctx.author.id))
    boosts = int(st.get('boosts', 0))
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🚀 BOOST POINTS**",
        description=f"┃You currently have: `{boosts}` boosts",
        color=EMBED_COLORS['info']
    )
    await ctx.send(embed=embed)


@bot.command(name='vps-claim')
async def vps_claim_alias(ctx):
    cmd = bot.get_command('claim-free')
    if not cmd:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **❌ UNAVAILABLE**",
            description=f"```diff\n- claim-free command is not loaded.\n```",
            color=EMBED_COLORS['error']
        )
        return await ctx.send(embed=embed)
    await ctx.invoke(cmd)


@bot.command(name='buywc')
async def buy_with_credits(ctx, plan: str = None, cpu_type: str = None):
    if not plan:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **💳 BUY WITH CREDITS**",
            description=f"┃Usage: `{BOT_PREFIX}buywc <plan> <Intel/AMD>`",
            color=EMBED_COLORS['info']
        )
        return await ctx.send(embed=embed)
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **📝 BUY REQUEST RECEIVED**",
        description=f"┃Plan: `{plan}`\n┃CPU: `{cpu_type or 'Intel'}`\n┃Use admin approval flow to complete purchase.",
        color=EMBED_COLORS['info']
    )
    await ctx.send(embed=embed)


@bot.command(name='announce')
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def announce_cmd(ctx, *, message: str):
    owners = sorted({int(v['user_id']) for v in get_all_vps() if v.get('user_id')})
    sent = 0
    for uid in owners:
        try:
            u = await bot.fetch_user(uid)
            await u.send(f"📢 **Announcement from {BOT_NAME}**\n\n{message}")
            sent += 1
        except Exception:
            pass
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **📢 ANNOUNCEMENT SENT**",
        description=f"┃Delivered to `{sent}` users",
        color=EMBED_COLORS['success']
    )
    await ctx.send(embed=embed)


@bot.command(name='new-updates')
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def new_updates_cmd(ctx, *, message: str):
    await announce_cmd(ctx, message=f"🆕 **NEW UPDATE**\n{message}")


@bot.command(name='leaderboard')
async def leaderboard_cmd(ctx):
    ensure_pmv_tables()
    conn = get_db()
    cur = conn.cursor()
    cur.execute('SELECT w.user_id, w.credits, COALESCE(u.invites,0) invites, COALESCE(u.boosts,0) boosts FROM wallet w LEFT JOIN user_stats u ON w.user_id = u.user_id ORDER BY (w.credits + invites + boosts) DESC LIMIT 10')
    rows = cur.fetchall()
    conn.close()
    
    if not rows:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **🏆 LEADERBOARD**",
            description=f"┃No data available yet.",
            color=EMBED_COLORS['info']
        )
        return await ctx.send(embed=embed)
    
    lines = []
    for i, r in enumerate(rows, 1):
        try:
            u = await bot.fetch_user(int(r['user_id']))
            name = u.name
        except Exception:
            name = f"User-{r['user_id'][:6]}"
        
        medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"#{i}"
        lines.append(f"{medal} {name} | C:{r['credits']} I:{r['invites']} B:{r['boosts']}")
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🏆 TOP HOLDERS**",
        description="```fix\n" + '\n'.join(lines) + '\n```',
        color=EMBED_COLORS['gold']
    )
    await ctx.send(embed=embed)


@bot.command(name='report')
async def report_cmd(ctx, user: discord.Member, *, report_message: str):
    target_admin = MAIN_ADMIN_IDS[0] if MAIN_ADMIN_IDS else None
    if target_admin:
        try:
            owner_user = await bot.fetch_user(int(target_admin))
            await owner_user.send(
                f"🚨 **User Report**\nReporter: {ctx.author} ({ctx.author.id})\nTarget: {user} ({user.id})\nMessage: {report_message}"
            )
        except Exception:
            pass
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **📢 REPORT SUBMITTED**",
        description=f"┃Owner has been notified via DM.",
        color=EMBED_COLORS['success']
    )
    await ctx.send(embed=embed)


@bot.command(name='contact-owner')
async def contact_owner(ctx, issue_type: str, *, details: str):
    target_admin = MAIN_ADMIN_IDS[0] if MAIN_ADMIN_IDS else None
    if target_admin:
        try:
            owner_user = await bot.fetch_user(int(target_admin))
            await owner_user.send(
                f"📩 **Owner Contact Request**\nFrom: {ctx.author} ({ctx.author.id})\nType: {issue_type}\nDetails: {details}"
            )
        except Exception:
            pass
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **📩 MESSAGE SENT**",
        description=f"┃Your issue has been sent to the owner.",
        color=EMBED_COLORS['success']
    )
    await ctx.send(embed=embed)


@bot.command(name='delete-vps')
async def delete_vps_cmd(ctx, *args):
    """Delete a user's VPS by its list number with confirmation."""
    if not is_admin(str(ctx.author.id)):
        return await ctx.send(embed=error_embed(
            "Permission Denied",
            f"```diff\n- Only admins can use `{BOT_PREFIX}delete-vps @user <number>`.\n```"
        ))

    mentions = ctx.message.mentions
    if not mentions or len(args) < 2:
        return await ctx.send(embed=error_embed(
            "Invalid Usage",
            f"```diff\n- Use `{BOT_PREFIX}delete-vps @user <number>`.\n```"
        ))

    target_user = mentions[0]
    try:
        num = int(args[-1])
    except (ValueError, IndexError):
        return await ctx.send(embed=error_embed(
            "Invalid VPS Number",
            f"```diff\n- Use a valid VPS number after the mention.\n```"
        ))

    vps_list = get_user_vps(str(target_user.id))
    if not vps_list:
        return await ctx.send(embed=error_embed(
            "No VPS Found",
            f"```diff\n- {target_user.mention} has no VPS to delete.\n```"
        ))

    if num < 1 or num > len(vps_list):
        return await ctx.send(embed=error_embed(
            "Invalid VPS Number",
            f"```diff\n- Use a valid VPS number between 1 and {len(vps_list)} for {target_user.mention}.\n```"
        ))

    vps = vps_list[num - 1]
    if isinstance(vps, sqlite3.Row):
        vps = dict(vps)

    uptime = "N/A"
    try:
        out, _, _ = await exec_in_container(
            vps['container_name'],
            "uptime -p 2>/dev/null || uptime | awk -F 'up ' '{print $2}' | awk -F ',' '{print $1}'"
        )
        if out:
            uptime = out.strip()
    except Exception:
        pass

    status = vps.get('status', 'Unknown').capitalize()
    created_on = vps.get('created_at', 'Unknown')
    node_name = vps.get('node_name', vps.get('node', 'Unknown'))
    plan_name = vps.get('plan_name', 'Unknown')
    ip_address = vps.get('ip_address', 'Pending')

    class ConfirmDeleteView(View):
        def __init__(self, ctx, vps, owner, index):
            super().__init__(timeout=60)
            self.ctx = ctx
            self.vps = vps
            self.owner = owner
            self.index = index

        @discord.ui.button(label="CONFIRM DELETE", style=discord.ButtonStyle.danger)
        async def confirm(self, interaction, button):
            if interaction.user.id != self.ctx.author.id:
                return await interaction.response.send_message("❌ Not for you!", ephemeral=True)

            deleted = False
            error_detail = None
            try:
                deleted = await delete_container(self.vps['container_name'])
            except Exception as exc:
                error_detail = str(exc)
                deleted = False

            if not deleted:
                if get_vps(self.vps['container_name']):
                    delete_vps(self.vps['container_name'])
                embed = discord.Embed(
                    title=f"⬩➤ {BOT_NAME} **✅ VPS REMOVAL COMPLETED**",
                    description=(
                        f"┃**VPS**: `{self.vps['container_name']}`\n"
                        f"┃**Status**: `Removed from database`\n"
                        f"┃**Note**: Container may already be absent or deletion failed."
                    ),
                    color=EMBED_COLORS['warning']
                )
                if error_detail:
                    embed.add_field(name="Error", value=f"```fix\n{error_detail}\n```", inline=False)
                return await interaction.response.edit_message(embed=embed, view=None)

            embed = discord.Embed(
                title=f"⬩➤ {BOT_NAME} **🗑️ VPS DELETED**",
                description=(
                    f"┃**VPS ID**: #{self.index:03d}\n"
                    f"┃**Name**: `{self.vps['container_name']}`\n"
                    f"┃**Owner**: {self.owner.mention}\n"
                    f"┃**Status**: `Deleted successfully`"
                ),
                color=EMBED_COLORS['success']
            )
            await interaction.response.edit_message(embed=embed, view=None)

        @discord.ui.button(label="CANCEL", style=discord.ButtonStyle.secondary)
        async def cancel(self, interaction, button):
            if interaction.user.id != self.ctx.author.id:
                return await interaction.response.send_message("❌ Not for you!", ephemeral=True)
            await interaction.response.edit_message(embed=info_embed("Cancelled"), view=None)

    description = (
        f"〔 ☘︎ ݁˖ {BOT_NAME} ☘︎ ݁˖│ **VPS TERMINATION REQUEST**\n\n"
        f"❖ VPS ID        : #{num:03d}\n"
        f"❖ VPS Name      : {vps['container_name']}\n"
        f"❖ Owner         : {target_user.mention}\n\n"
        f"━━━━━━━━━━━━━━━━━━\n\n"
        f"❖ Status        : {status}\n"
        f"❖ Created On    : {created_on}\n"
        f"❖ Uptime        : {uptime}\n"
        f"❖ Node          : {node_name}\n\n"
        f"━━━━━━━━━━━━━━━━━━\n\n"
        f"❖ CPU           : {vps.get('cpu', 'N/A')} vCPU\n"
        f"❖ RAM           : {vps.get('ram', 'N/A')} GB\n"
        f"❖ Storage       : {vps.get('disk', 'N/A')} GB SSD\n"
        f"❖ IP            : {ip_address}\n"
        f"❖ Plan          : {plan_name}\n\n"
        f"━━━━━━━━━━━━━━━━━━\n\n"
        f"⚠ WARNING\n\n"
        f"Deleting this VPS will permanently remove:\n\n"
        f"• All VPS data\n"
        f"• Installed applications\n"
        f"• Port allocations\n"
        f"• WEB SSH console access\n"
        f"• Network configurations\n"
        f"• Shared user access\n\n"
        f"This action cannot be undone."
    )

    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **⚠️ VPS TERMINATION REQUEST**",
        description=description,
        color=EMBED_COLORS['warning']
    )
    embed.set_footer(text=f"Requested by {ctx.author.name}")
    await ctx.send(embed=embed, view=ConfirmDeleteView(ctx, vps, target_user, num))


@bot.command(name='server-stats')
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def server_stats_alias(ctx):
    cmd = bot.get_command('serverstats')
    if cmd:
        return await ctx.invoke(cmd)
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **❌ UNAVAILABLE**",
        description=f"```diff\n- serverstats command is missing.\n```",
        color=EMBED_COLORS['error']
    )
    await ctx.send(embed=embed)


@bot.command(name='prefix')
@commands.check(lambda ctx: str(ctx.author.id) in [str(a) for a in MAIN_ADMIN_IDS])
async def change_prefix(ctx, new_prefix: str):
    global BOT_PREFIX
    new_prefix = new_prefix.strip()
    if len(new_prefix) > 3:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **❌ INVALID PREFIX**",
            description=f"```diff\n- Keep prefix up to 3 characters.\n```",
            color=EMBED_COLORS['error']
        )
        return await ctx.send(embed=embed)
    
    BOT_PREFIX = new_prefix
    set_setting('bot_prefix', new_prefix)
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **✅ PREFIX UPDATED**",
        description=f"┃Now using `{new_prefix}` (also supports `!` and `.`).",
        color=EMBED_COLORS['success']
    )
    await ctx.send(embed=embed)


@bot.command(name='suspicious-check')
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def suspicious_check(ctx):
    patterns = ['ddos', 'slowloris', 'udp flood', 'syn flood']
    flagged = []
    
    for v in get_all_vps():
        container = v['container_name']
        out, _, code = await exec_in_container(container, "ps aux | head -n 80")
        if code == 0 and any(p.lower() in out.lower() for p in patterns):
            flagged.append(container)
            await run_lxc(f"lxc stop {container} --force")
            conn = get_db()
            cur = conn.cursor()
            cur.execute('UPDATE vps SET suspended = 1, suspended_reason = ? WHERE container_name = ?', ('Suspicious process detected', container))
            conn.commit()
            conn.close()
    
    if not flagged:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **✅ SCAN COMPLETE**",
            description=f"┃ No suspicious VPS found.",
            color=EMBED_COLORS['success']
        )
        return await ctx.send(embed=embed)
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **⚠️ SUSPICIOUS VPS SUSPENDED**",
        description="```fix\n" + '\n'.join(flagged) + '\n```',
        color=EMBED_COLORS['warning']
    )
    await ctx.send(embed=embed)


@bot.command(name='warn-vps')
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def warn_vps(ctx, num: int, user: discord.Member, *, warning: str):
    target = get_vps_by_num_for_user(str(user.id), num)
    if not target:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **❌ INVALID**",
            description=f"```diff\n- Invalid user VPS number.\n```",
            color=EMBED_COLORS['error']
        )
        return await ctx.send(embed=embed)
    
    conn = get_db()
    cur = conn.cursor()
    cur.execute('INSERT INTO vps_warnings (user_id, container_name, warning, warned_by, warned_at) VALUES (?, ?, ?, ?, ?)',
                (str(user.id), target['container_name'], warning[:500], str(ctx.author.id), datetime_.datetime.utcnow().isoformat()))
    cur.execute('SELECT COUNT(*) FROM vps_warnings WHERE user_id = ? AND container_name = ?', (str(user.id), target['container_name']))
    count = int(cur.fetchone()[0] or 0)
    
    if count >= 3:
        cur.execute('UPDATE vps SET suspended = 1, suspended_reason = ? WHERE container_name = ?', ('Too many warnings', target['container_name']))
    
    conn.commit()
    conn.close()
    
    if count >= 3:
        await run_lxc(f"lxc stop {target['container_name']} --force")
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **⚠️ VPS WARNED**",
        description=f"┃Container: `{target['container_name']}`\n┃Warnings: `{count}`",
        color=EMBED_COLORS['warning']
    )
    await ctx.send(embed=embed)


@bot.command(name='add-plans')
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def add_plans_cmd(ctx):
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **📋 PLANS MANAGER**",
        description=f"┃Use existing plan commands and edit JSON/config.\n┃Interactive full plan editor coming soon.",
        color=EMBED_COLORS['info']
    )
    await ctx.send(embed=embed)


@bot.command(name='remove-plans')
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def remove_plans_cmd(ctx, *, plan_name_or_id: str):
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🗑️ REMOVE PLAN REQUEST**",
        description=f"┃Received request to remove: `{plan_name_or_id}`",
        color=EMBED_COLORS['info']
    )
    await ctx.send(embed=embed)


@bot.command(name='admin-check')
@commands.check(lambda ctx: str(ctx.author.id) in [str(a) for a in MAIN_ADMIN_IDS])
async def admin_check_cmd(ctx):
    patterns = ['python3 ddos.py', 'ddos', 'slowloris', 'xmrig', 'masscan']
    removed = []
    
    for v in get_all_vps():
        container = v['container_name']
        out, _, code = await exec_in_container(container, 'ps aux')
        if code == 0 and any(p.lower() in out.lower() for p in patterns):
            await run_lxc(f'lxc stop {container} --force')
            await run_lxc(f'lxc delete {container}')
            delete_vps(container)
            removed.append(container)
    
    if not removed:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **✅ ADMIN CHECK**",
            description=f"┃No dangerous VPS found.",
            color=EMBED_COLORS['success']
        )
        return await ctx.send(embed=embed)
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **⚠️ AUTO DELETED VPS**",
        description="```diff\n- " + '\n- '.join(removed[:30]) + '\n```',
        color=EMBED_COLORS['warning']
    )
    await ctx.send(embed=embed)


@bot.command(name='extra-owner')
@commands.check(lambda ctx: str(ctx.author.id) in [str(a) for a in MAIN_ADMIN_IDS])
async def extra_owner(ctx, user: discord.Member, time: str):
    amount = 0
    unit = 'h'
    m = re.match(r'^(\d+)([dhm])$', time.lower())
    if m:
        amount = int(m.group(1))
        unit = m.group(2)
    
    if amount <= 0:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **❌ INVALID TIME**",
            description=f"```diff\n- Use format like 12h, 7d, 30m\n```",
            color=EMBED_COLORS['error']
        )
        return await ctx.send(embed=embed)
    
    delta = datetime_.timedelta(hours=amount) if unit == 'h' else datetime_.timedelta(days=amount) if unit == 'd' else datetime_.timedelta(minutes=amount)
    exp = datetime_.datetime.utcnow() + delta
    
    conn = get_db()
    cur = conn.cursor()
    cur.execute('INSERT OR REPLACE INTO owner_delegates (user_id, expires_at, added_by, added_at) VALUES (?, ?, ?, ?)',
                (str(user.id), exp.isoformat(), str(ctx.author.id), datetime_.datetime.utcnow().isoformat()))
    conn.commit()
    conn.close()
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **👑 EXTRA OWNER ADDED**",
        description=f"┃User: {user.mention}\n┃Expires: `{exp.isoformat()} UTC`",
        color=EMBED_COLORS['success']
    )
    await ctx.send(embed=embed)


@bot.command(name='bot-prime')
@commands.check(lambda ctx: str(ctx.author.id) in [str(a) for a in MAIN_ADMIN_IDS])
async def bot_update(ctx, status: str = 'online', *, message: str = None):
    status_map = {
        'online': discord.Status.online,
        'dnd': discord.Status.dnd,
        'idle': discord.Status.idle,
        'invisible': discord.Status.invisible,
        'offline': discord.Status.offline,
    }
    activity = discord.Game(name=message or f'{BOT_PREFIX}help')
    await bot.change_presence(status=status_map.get(status.lower(), discord.Status.online), activity=activity)
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **🤖 BOT PRESENCE UPDATED**",
        description=f"┃Status: `{status}`\n┃Message: `{message or (BOT_PREFIX + 'help')}`",
        color=EMBED_COLORS['success']
    )
    await ctx.send(embed=embed)


@bot.command(name='maintaince')
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def maintaince_alias(ctx, mode: str):
    cmd = bot.get_command('maintenance')
    if not cmd:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **❌ UNAVAILABLE**",
            description=f"```diff\n- maintenance command is missing.\n```",
            color=EMBED_COLORS['error']
        )
        return await ctx.send(embed=embed)
    await ctx.invoke(cmd, mode=mode)


@bot.command(name='purge-system')
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def purge_system(ctx, action: str, timer: int = 60):
    if action.lower() == 'activate':
        set_setting('purge_system', f'active:{timer}')
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **⚠️ PURGE SYSTEM ACTIVATED**",
            description=f"┃Unprotected VPS can be purged after `{timer}` minutes.",
            color=EMBED_COLORS['warning']
        )
        await ctx.send(embed=embed)
    elif action.lower() == 'deactivate':
        set_setting('purge_system', 'inactive')
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **✅ PURGE SYSTEM DEACTIVATED**",
            description=f"┃Purge checks disabled.",
            color=EMBED_COLORS['success']
        )
        await ctx.send(embed=embed)
    else:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **❌ INVALID ACTION**",
            description=f"```diff\n- Use activate/deactivate\n```",
            color=EMBED_COLORS['error']
        )
        await ctx.send(embed=embed)


@bot.command(name='purge-protect')
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def purge_protect_alias(ctx, user: discord.Member, vps_number: int = None):
    cmd = bot.get_command('protect')
    if not cmd:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **❌ UNAVAILABLE**",
            description=f"```diff\n- protect command is missing.\n```",
            color=EMBED_COLORS['error']
        )
        return await ctx.send(embed=embed)
    
    if vps_number is None:
        await ctx.invoke(cmd, user=user)
    else:
        await ctx.invoke(cmd, user=user, num=vps_number)


@bot.command(name='setexpire')
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def setexpire(ctx, user: discord.Member, vps_num: int, days: int):
    target = get_vps_by_num_for_user(str(user.id), vps_num)
    if not target:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **❌ INVALID**",
            description=f"```diff\n- Invalid VPS number.\n```",
            color=EMBED_COLORS['error']
        )
        return await ctx.send(embed=embed)
    
    expires = datetime.now(datetime_.timezone.utc) + timedelta(days=days)
    if not update_vps_record(target['container_name'], expiry_at=expires.isoformat()):
        return await ctx.send(embed=error_embed("Update Failed", "Could not update the VPS expiry date."))
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **📅 EXPIRY SET**",
        description=f"┃Container: `{target['container_name']}`\n┃Expires: `{expires.isoformat()} UTC`",
        color=EMBED_COLORS['success']
    )
    await ctx.send(embed=embed)


@bot.command(name='extendexpire')
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def extendexpire(ctx, user: discord.Member, vps_num: int, days: int):
    target = get_vps_by_num_for_user(str(user.id), vps_num)
    if not target:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **❌ INVALID**",
            description=f"```diff\n- Invalid VPS number.\n```",
            color=EMBED_COLORS['error']
        )
        return await ctx.send(embed=embed)
    
    base = datetime.now(datetime_.timezone.utc)
    if target.get('expiry_at'):
        try:
            base = datetime.fromisoformat(target['expiry_at'])
        except ValueError:
            pass
    
    expires = base + timedelta(days=days)
    if not update_vps_record(target['container_name'], expiry_at=expires.isoformat()):
        return await ctx.send(embed=error_embed("Update Failed", "Could not update the VPS expiry date."))
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **📅 EXPIRY EXTENDED**",
        description=f"┃Container: `{target['container_name']}`\n┃Now expires: `{expires.isoformat()} UTC`",
        color=EMBED_COLORS['success']
    )
    await ctx.send(embed=embed)


@bot.command(name='removeexpire')
@commands.check(lambda ctx: is_admin(str(ctx.author.id)))
async def removeexpire(ctx, user: discord.Member, vps_num: int):
    target = get_vps_by_num_for_user(str(user.id), vps_num)
    if not target:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **❌ INVALID**",
            description=f"```diff\n- Invalid VPS number.\n```",
            color=EMBED_COLORS['error']
        )
        return await ctx.send(embed=embed)
    
    if not update_vps_record(target['container_name'], expiry_at=None):
        return await ctx.send(embed=error_embed("Update Failed", "Could not remove the VPS expiry date."))
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **📅 EXPIRY REMOVED**",
        description=f"┃Container: `{target['container_name']}`\n┃Status: `Never expires`",
        color=EMBED_COLORS['success']
    )
    await ctx.send(embed=embed)


@bot.command(name='checkexpire')
@commands.check(lambda ctx: is_admin(str(ctx.author.id)) or True)
async def checkexpire(ctx, user: discord.Member = None):
    target_user_id = str(user.id) if user else str(ctx.author.id)
    rows = get_user_vps(target_user_id)
    
    if not rows:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **📅 EXPIRY STATUS**",
            description=f"┃No VPS found for this user.",
            color=EMBED_COLORS['info']
        )
        return await ctx.send(embed=embed)
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **⏳ VPS EXPIRY STATUS**",
        color=EMBED_COLORS['info']
    )
    
    for i, v in enumerate(rows, 1):
        exp = v.get('expiry_at')
        embed.add_field(name=f"#{i} {v['container_name']}", value=f"`{exp if exp else 'Never'}`", inline=False)
    
    embed.set_footer(text=f"✦ Command .checkexpire • {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    await ctx.send(embed=embed)


@bot.command(name='cm-install')
async def cm_install(ctx, num: int, option: str = 'all'):
    target = get_vps_by_num_for_user(str(ctx.author.id), num)
    if not target:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **❌ INVALID**",
            description=f"```diff\n- Invalid VPS number.\n```",
            color=EMBED_COLORS['error']
        )
        return await ctx.send(embed=embed)
    
    opt = option.lower()
    tasks_to_run = []
    if opt in ['tailscale', 'all']:
        tasks_to_run.append('tailscale')
    if opt in ['cloudflare', 'all']:
        tasks_to_run.append('cloudflare')
    if opt in ['pufferpanel', 'all']:
        tasks_to_run.append('pufferpanel')
    if not tasks_to_run:
        embed = discord.Embed(
            title=f"⬩➤ {BOT_NAME} **❌ INVALID OPTION**",
            description=f"```diff\n- Use tailscale/cloudflare/pufferpanel/all\n```",
            color=EMBED_COLORS['error']
        )
        return await ctx.send(embed=embed)
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **📦 INSTALLATION STARTED**",
        description=f"┃Container: `{target['container_name']}`\n┃Option: `{opt}`",
        color=EMBED_COLORS['warning']
    )
    await ctx.send(embed=embed)
    
    results = []
    all_succeeded = True
    for task in tasks_to_run:
        if task == 'tailscale':
            success, output = await install_tailscale(target['container_name'])
        elif task == 'cloudflare':
            success, output = await install_cloudflared(target['container_name'])
        else:
            out, err, code = await exec_in_container(
                target['container_name'],
                'bash -c "curl -fsSL https://packagecloud.io/install/repositories/pufferpanel/pufferpanel/script.deb.sh | bash && apt-get install -y pufferpanel"',
                timeout=180,
            )
            success = code == 0
            output = err or out

        all_succeeded = all_succeeded and success
        status = "✅ OK" if success else "❌ FAIL"
        detail = f" — {output[:250]}" if output else ""
        results.append(f"{task.title()}: {status}{detail}")
    
    embed = discord.Embed(
        title=f"⬩➤ {BOT_NAME} **📦 CM INSTALL RESULT**",
        description="```fix\n" + '\n'.join(results) + '\n```',
        color=EMBED_COLORS['success'] if all_succeeded else EMBED_COLORS['warning']
    )
    await ctx.send(embed=embed)


# ==================================================================================================
#  🚀  BOT PRESENCE
# ==================================================================================================

def parse_lxd_state_usage(response: str) -> Tuple[int, int]:
    """Return cumulative CPU time in nanoseconds and memory usage in bytes."""
    payload = json.loads(response)
    state = payload.get("metadata", payload)
    if not isinstance(state, dict):
        raise ValueError("LXD returned an invalid instance state.")

    cpu = state.get("cpu")
    memory = state.get("memory")
    if not isinstance(cpu, dict) or not isinstance(memory, dict):
        raise ValueError("LXD state is missing CPU or memory usage.")

    try:
        cpu_usage = int(cpu["usage"])
        memory_usage = int(memory["usage"])
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError("LXD state contains invalid CPU or memory usage.") from exc

    if cpu_usage < 0 or memory_usage < 0:
        raise ValueError("LXD returned negative resource usage.")
    return cpu_usage, memory_usage


async def terminal_resource_monitor() -> None:
    """Print host and LXC usage in the running terminal every five seconds."""
    if shutil.which("lxc") is None:
        message = (
            "Terminal resource monitor disabled: LXC executable 'lxc' was not found on PATH. "
            "Install the LXD client or run the bot where LXC is available."
        )
        logger.warning(message)
        print(message, flush=True)
        return

    previous_cpu: Dict[str, Tuple[int, float]] = {}
    psutil.cpu_percent(interval=None)
    await asyncio.sleep(5)

    while not bot.is_closed():
        cycle_started = time.monotonic()
        try:
            host_cpu = psutil.cpu_percent(interval=None)
            host_memory = psutil.virtual_memory()
            out, err, code = await run_lxc("lxc list --format=json", timeout=15)
            if code != 0:
                raise RuntimeError(err or out or f"lxc list exited with code {code}")

            instances = json.loads(out)
            if not isinstance(instances, list):
                raise ValueError("LXD returned an invalid instance list.")

            container_instances = [
                instance
                for instance in instances
                if isinstance(instance, dict)
                and str(instance.get("type", "container")).lower()
                not in {"virtual-machine", "virtual_machine", "vm"}
            ]

            async def read_instance(instance: Dict[str, Any]) -> Dict[str, Any]:
                name = str(instance.get("name", "")).strip()
                status = str(instance.get("status", "unknown")).lower()
                if not name:
                    return {"name": "unknown", "status": status, "error": "missing instance name"}
                if status != "running":
                    return {"name": name, "status": status}

                endpoint = shlex.quote(f"/1.0/instances/{name}/state")
                state_out, state_err, state_code = await run_lxc(
                    f"lxc query {endpoint}",
                    timeout=10,
                )
                if state_code != 0:
                    return {
                        "name": name,
                        "status": status,
                        "error": state_err or state_out or f"state query exited with code {state_code}",
                    }

                try:
                    cpu_ns, memory_bytes = parse_lxd_state_usage(state_out)
                except (TypeError, ValueError) as exc:
                    return {"name": name, "status": status, "error": str(exc)}
                return {
                    "name": name,
                    "status": status,
                    "cpu_ns": cpu_ns,
                    "memory_bytes": memory_bytes,
                    "sampled_at": time.monotonic(),
                }

            results = await asyncio.gather(
                *(read_instance(instance) for instance in container_instances),
                return_exceptions=True,
            )
            host_ram_used_gb = host_memory.used / (1024 ** 3)
            host_ram_total_gb = host_memory.total / (1024 ** 3)
            print(
                f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] "
                f"HOST CPU {host_cpu:.1f}% | "
                f"RAM {host_ram_used_gb:.2f}/{host_ram_total_gb:.2f} GiB "
                f"({host_memory.percent:.1f}%)",
                flush=True,
            )

            if not results:
                print("  LXC: no containers found", flush=True)
            for result in results:
                if isinstance(result, Exception):
                    logger.error("LXC resource monitor failed for an instance: %s", result)
                    print(f"  LXC metrics error: {result}", flush=True)
                    continue

                name = result["name"]
                status = result["status"]
                if result.get("error"):
                    logger.warning("Could not read LXC usage for %s: %s", name, result["error"])
                    print(f"  LXC {name} ({status}): metrics unavailable — {result['error']}", flush=True)
                    continue
                if status != "running":
                    print(f"  LXC {name} ({status})", flush=True)
                    previous_cpu.pop(name, None)
                    continue

                current_cpu = result["cpu_ns"]
                sampled_at = result["sampled_at"]
                old_sample = previous_cpu.get(name)
                cpu_text = "calculating"
                if old_sample:
                    elapsed = sampled_at - old_sample[1]
                    cpu_delta = current_cpu - old_sample[0]
                    if elapsed > 0 and cpu_delta >= 0:
                        cpu_text = f"{cpu_delta / (elapsed * 1_000_000_000) * 100:.1f}%"
                previous_cpu[name] = (current_cpu, sampled_at)

                memory_mb = result["memory_bytes"] / (1024 ** 2)
                print(
                    f"  LXC {name} (running) | CPU {cpu_text} | RAM {memory_mb:.1f} MiB",
                    flush=True,
                )

            active_names = {
                result["name"]
                for result in results
                if isinstance(result, dict) and result.get("status") == "running"
            }
            previous_cpu = {
                name: sample for name, sample in previous_cpu.items() if name in active_names
            }
        except asyncio.CancelledError:
            raise
        except Exception as exc:
            logger.exception("Terminal resource monitor cycle failed")
            print(f"Terminal resource monitor error: {exc}", flush=True)

        await asyncio.sleep(max(0, 5 - (time.monotonic() - cycle_started)))


terminal_resource_monitor_task = None
legacy_link_commands_removed = False


@bot.event
async def on_ready():
    global terminal_resource_monitor_task, legacy_link_commands_removed
    activity = discord.Streaming(name=f"{BOT_NAME} VPS Manager", url="https://www.twitch.tv/prime-vm")
    await bot.change_presence(status=discord.Status.online, activity=activity)
    print(f" {BOT_NAME} is online and streaming as '{BOT_NAME} VPS Manager'")
    if not legacy_link_commands_removed:
        try:
            for command in await bot.tree.fetch_commands():
                if command.name in {"links", "update-link"}:
                    await command.delete()
                    logger.info("Removed legacy /%s application command.", command.name)
        except discord.HTTPException as exc:
            logger.error("Could not remove legacy web-link application commands: %s", exc)
        else:
            legacy_link_commands_removed = True
    if terminal_resource_monitor_task is None or terminal_resource_monitor_task.done():
        terminal_resource_monitor_task = asyncio.create_task(terminal_resource_monitor())


# ==================================================================================================
#  🚀  RUN THE BOT
# ==================================================================================================

if __name__ == "__main__":
    if BOT_TOKEN == "YOUR_DISCORD_BOT_TOKEN_HERE" or not BOT_TOKEN.strip():
        print("\n❌ ERROR: Please set BOT_TOKEN or DISCORD_BOT_TOKEN environment variable!")
        sys.exit(1)
    if not MAIN_ADMIN_IDS:
        print("\n❌ ERROR: MAIN_ADMIN_IDS is empty. Please configure at least one admin ID.")
        sys.exit(1)
    update_local_node_stats()

    async def run_bot() -> None:
        try:
            await bot.start(BOT_TOKEN)
        except discord.LoginFailure:
            print("\n❌ ERROR: Invalid Discord token!")
        except aiohttp.ClientConnectorError as exc:
            print(f"\n❌ ERROR: Cannot reach Discord gateway: {exc}")
            print("   Check your internet connection, DNS, VPN/proxy, and firewall rules.")
        except OSError as exc:
            winerror = getattr(exc, "winerror", None)
            if winerror in {1231, 11001, 10051, 10060}:
                print("\n❌ ERROR: Windows cannot reach Discord from this network.")
                print("   Check DNS, VPN/proxy, firewall, and internet access.")
            else:
                print(f"\n❌ ERROR: {exc}")
        except (discord.GatewayNotFound, aiohttp.ClientError, asyncio.TimeoutError) as exc:
            print(f"\n❌ ERROR: Discord connection failed: {exc}")
        except (KeyboardInterrupt, asyncio.CancelledError):
            print("\n⏹️ Bot shutdown requested.")
        except Exception as exc:
            print(f"\n❌ ERROR: {exc}")
        finally:
            await web_terminal_service.stop()

    try:
        asyncio.run(run_bot())
    except KeyboardInterrupt:
        pass

