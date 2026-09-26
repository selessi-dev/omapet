"""SQLite unit of work. Every command advances + acts + saves in one transaction."""
from contextlib import contextmanager
import json
import os
from pathlib import Path
import sqlite3
import tempfile
from .engine import act, advance
from .model import Pet


def default_path():
    return Path(os.environ.get("XDG_STATE_HOME", Path.home() / ".local/state")) / "hearth-pet/pet.sqlite3"


class Store:
    def __init__(self, path=None):
        self.path = Path(path) if path else default_path()
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.connect() as db:
            version = db.execute("PRAGMA user_version").fetchone()[0]
            if version not in (0, 1):
                raise ValueError(f"Save schema {version} is newer than this program supports")
            db.executescript("""
                CREATE TABLE IF NOT EXISTS pets (id TEXT PRIMARY KEY, state TEXT NOT NULL);
                CREATE TABLE IF NOT EXISTS events (
                    id INTEGER PRIMARY KEY, pet_id TEXT NOT NULL, at REAL NOT NULL,
                    kind TEXT NOT NULL, message TEXT NOT NULL, need TEXT);
                CREATE INDEX IF NOT EXISTS events_pet_time ON events(pet_id, at);
                PRAGMA user_version=1;
            """)

    @contextmanager
    def connect(self):
        db = sqlite3.connect(self.path, timeout=10)
        db.row_factory = sqlite3.Row
        try:
            yield db
            db.commit()
        except BaseException:
            db.rollback()
            raise
        finally:
            db.close()

    def transact(self, now, action=None, name=None, notifications=None, claim_notice=False):
        notice = None
        with self.connect() as db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("SELECT state FROM pets ORDER BY rowid LIMIT 1").fetchone()
            p = Pet(**json.loads(row[0])) if row else Pet.create(now, name or "Biscuit")
            events = advance(p, now)
            message = None
            if not row:
                events.insert(0, {"at": now, "kind": "BIRTH", "message": f"{p.name} peeks out. Hello, world!", "need": None})
            elif name is not None:
                Pet.create(now, name)  # Validate without changing identity or age.
                p.name = name.strip()
            if notifications is not None:
                p.settings["notifications"] = notifications
            if action:
                new_events, message = act(p, action, now)
                events.extend(new_events)
            for e in events:
                db.execute("INSERT INTO events(pet_id,at,kind,message,need) VALUES(?,?,?,?,?)",
                           (p.id, e["at"], e["kind"], e["message"], e["need"]))
            # Notifications are coalesced and claimed transactionally, including when
            # a CLI action opened a call before the background stream observed it.
            if claim_notice and p.settings["notifications"] and now - p.last_notification >= 1800:
                candidate = db.execute("""SELECT at,message,need FROM events WHERE pet_id=?
                    AND kind='NEED_OPENED' AND at>? AND at>=? ORDER BY at DESC,id DESC LIMIT 1""",
                    (p.id, p.last_notification, now - 120)).fetchone()
                if candidate and candidate["need"] in p.calls and not p.sleeping:
                    notice = candidate["message"]
                    p.last_notification = now
            db.execute("INSERT INTO pets(id,state) VALUES(?,?) ON CONFLICT(id) DO UPDATE SET state=excluded.state",
                       (p.id, json.dumps(p.to_dict())))
            history = [dict(e) for e in db.execute(
                "SELECT at,kind,message,need FROM events WHERE pet_id=? ORDER BY at DESC,id DESC LIMIT 20", (p.id,))]
        return p, history, message, notice

    def backup(self, destination):
        destination = Path(destination)
        if destination.exists():
            raise FileExistsError(f"Backup already exists: {destination}")
        if not destination.parent.is_dir():
            raise ValueError(f"Backup directory does not exist: {destination.parent}")
        fd, temporary = tempfile.mkstemp(prefix=f".{destination.name}.", suffix=".tmp", dir=destination.parent)
        os.close(fd)
        try:
            with self.connect() as source, sqlite3.connect(temporary) as target:
                source.backup(target)
            Path(temporary).replace(destination)
        except BaseException:
            Path(temporary).unlink(missing_ok=True)
            raise
        return destination

    def history(self, pet_id):
        with self.connect() as db:
            return [dict(event) for event in db.execute(
                "SELECT at,kind,message,need FROM events WHERE pet_id=? ORDER BY at DESC,id DESC", (pet_id,))]
