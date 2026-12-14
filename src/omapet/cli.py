"""All frontends use this command boundary; no shell interpolation."""
import argparse
import json
import sqlite3
import sys
import time
from .engine import ACTIONS
from .notifications import send
from .presentation import snapshot, waybar
from .store import Store


def main():
    parser = argparse.ArgumentParser(description="Omapet — a persistent pixel companion living in your Omarchy desktop")
    parser.add_argument("--db", help="Alternate SQLite save (useful for isolated development)")
    parser.add_argument("--json", action="store_true", help="Machine-readable snapshot")
    sub = parser.add_subparsers(dest="command", required=True)
    for cmd in ("status", "history", "stream", "waybar", "select-pet", "adopt", "hatch", "check-in", *ACTIONS):
        command = sub.add_parser(cmd)
        if cmd in ("buy", "select", "place"):
            command.add_argument("item")
        if cmd == "treat":
            command.add_argument("item", nargs="?", default=None)
        if cmd == "select-pet":
            command.add_argument("pet_id")
        if cmd == "adopt":
            command.add_argument("species")
        if cmd == "hatch":
            command.add_argument("name")
    sub.add_parser("name").add_argument("name")
    sub.add_parser("notifications").add_argument("enabled", choices=("on", "off"))
    sub.add_parser("roam").add_argument("roam_mode", choices=("on", "off", "toggle"))
    sub.add_parser("backup").add_argument("destination")
    args = parser.parse_args()
    try:
        store = Store(args.db)
        if args.command == "backup":
            destination = store.backup(args.destination)
            if args.json:
                print(json.dumps({"backup": str(destination)}))
            else:
                print(f"Backup saved to {destination}")
            return 0
        while True:
            now = time.time()
            p, history, message, notice, roster, codex = store.transact(
                now, action=args.command if args.command in ACTIONS else None, item=getattr(args, "item", None),
                name=getattr(args, "name", None),
                notifications=(args.enabled == "on") if hasattr(args, "enabled") else None,
                roaming=({"on": True, "off": False, "toggle": "toggle"}[args.roam_mode] if hasattr(args, "roam_mode") else None),
                claim_notice=args.command == "stream", select_pet=getattr(args, "pet_id", None),
                adopt_species=getattr(args, "species", None), hatch_name=getattr(args, "name", None) if args.command == "hatch" else None,
                check_in=args.command == "check-in")
            data = snapshot(p, history, now, message, roster, codex)
            if args.command == "history" and data["kind"] == "pet":
                history = store.history(p.id)
            if args.command == "waybar":
                print(json.dumps(waybar(data)), flush=True)
            elif args.json or args.command == "stream":
                print(json.dumps(data), flush=True)
            elif args.command == "history":
                for e in reversed(history):
                    print(time.strftime("%b %d %H:%M", time.localtime(e["at"])), e["kind"], e["message"])
            else:
                if data["kind"] == "egg":
                    print(f'{data["name"]} · {data["species"]}\n{data["line"]}')
                else:
                    print(f'{p.name} · {p.species} · {p.stage} · {data["age_days"]:g} days old\n{data["line"]}')
            if args.command != "stream":
                break
            send(notice)
            time.sleep(5)
    except (OSError, ValueError, TypeError, sqlite3.DatabaseError) as exc:
        print(f"Omapet could not load/save your pet: {exc}. The save has not been reset.", file=sys.stderr)
        return 1
    except (KeyboardInterrupt, BrokenPipeError):
        return 0
    return 0
