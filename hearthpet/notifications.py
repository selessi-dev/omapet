"""Optional freedesktop notifications; failure must never affect the save."""
import shutil
import subprocess


def send(message):
    if not message or not shutil.which("notify-send"):
        return
    try:
        subprocess.run(["notify-send", "--app-name=Hearth Pet", "--urgency=low", "--expire-time=8000",
                        "--", "A little visitor", message], timeout=3, check=False,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except (OSError, subprocess.TimeoutExpired):
        pass
