"""Read volatile compositor/session context for native presentation only."""
import json
import os
import subprocess

PROTOCOL = 1
IDLE_VALUES = {"active", "idle", "unknown"}


def unavailable_context():
    return {"protocol": PROTOCOL, "available": False, "locked": False,
            "fullscreen": False, "idle": "unknown", "workspace": 0,
            "monitor": "", "platform": None}


def parse_active_window(text):
    value = json.loads(text)
    if not isinstance(value, dict):
        raise ValueError("Active-window response is not an object")
    fullscreen = value.get("fullscreen", 0)
    if isinstance(fullscreen, bool) or not isinstance(fullscreen, int):
        raise ValueError("Active-window fullscreen state is invalid")
    if bool(fullscreen):
        return True, None
    position, size = value.get("at"), value.get("size")
    if (not isinstance(position, list) or len(position) != 2 or
            not isinstance(size, list) or len(size) != 2 or
            any(isinstance(number, bool) or not isinstance(number, int) for number in (*position, *size)) or
            size[0] <= 0 or size[1] <= 0):
        return False, None
    return False, {"x": position[0], "y": position[1], "width": size[0], "height": size[1]}


def parse_workspace(text):
    value = json.loads(text)
    if not isinstance(value, dict) or isinstance(value.get("id"), bool) or not isinstance(value.get("id"), int):
        raise ValueError("Active workspace is invalid")
    monitor = value.get("monitor")
    if not isinstance(monitor, str) or not monitor:
        raise ValueError("Active workspace monitor is unavailable")
    return value["id"], monitor


def local_platform(platform, monitor, text):
    if platform is None:
        return None
    monitors = json.loads(text)
    if not isinstance(monitors, list):
        raise ValueError("Monitor response is not a list")
    for value in monitors:
        if not isinstance(value, dict) or value.get("name") != monitor:
            continue
        x, y = value.get("x"), value.get("y")
        if any(isinstance(number, bool) or not isinstance(number, int) for number in (x, y)):
            raise ValueError("Monitor position is invalid")
        return platform | {"x": platform["x"] - x, "y": platform["y"] - y}
    raise ValueError("Active monitor is unavailable")


def parse_session_hints(text):
    hints = {}
    for line in text.splitlines():
        key, separator, value = line.partition("=")
        if separator:
            hints[key] = value
    if hints.get("IdleHint") not in ("yes", "no") or hints.get("LockedHint") not in ("yes", "no"):
        raise ValueError("Session idle or lock hint is unavailable")
    return hints["IdleHint"] == "yes", hints["LockedHint"] == "yes"


def command(args, timeout=2):
    return subprocess.run(args, text=True, capture_output=True, timeout=timeout, check=False)


def observe(runner=command, session_id=None):
    """Return a complete context record, failing closed without retaining state."""
    session_id = session_id if session_id is not None else os.environ.get("XDG_SESSION_ID")
    if not session_id:
        return unavailable_context()
    try:
        active = runner(["hyprctl", "-j", "activewindow"])
        workspace = runner(["hyprctl", "-j", "activeworkspace"])
        monitors = runner(["hyprctl", "-j", "monitors"])
        session = runner(["loginctl", "show-session", session_id, "-p", "IdleHint", "-p", "LockedHint"])
        if any(result.returncode != 0 for result in (active, workspace, monitors, session)):
            return unavailable_context()
        fullscreen, platform = parse_active_window(active.stdout)
        workspace_id, monitor = parse_workspace(workspace.stdout)
        platform = local_platform(platform, monitor, monitors.stdout)
        idle, locked = parse_session_hints(session.stdout)
    except (OSError, subprocess.SubprocessError, ValueError, json.JSONDecodeError, TypeError, AttributeError):
        return unavailable_context()
    return {"protocol": PROTOCOL, "available": True, "locked": locked,
            "fullscreen": fullscreen, "idle": "idle" if idle else "active",
            "workspace": workspace_id, "monitor": monitor, "platform": platform}
