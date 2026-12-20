"""Optional freedesktop notifications; failure must never affect the save."""
import html
import shutil
import subprocess


def format_body(message):
    """Neutralize Pango/HTML markup in user-influenced notification text."""
    return html.escape(str(message), quote=False)


def send(message):
    if not message or not shutil.which("notify-send"):
        return
    try:
        subprocess.run(["notify-send", "--app-name=Omapet", "--urgency=low", "--expire-time=8000",
                        "--", "Omapet", format_body(message)], timeout=3, check=False,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except (OSError, subprocess.TimeoutExpired):
        pass
