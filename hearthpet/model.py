"""Serializable domain state. Rendering and desktop APIs never enter this layer."""
from dataclasses import asdict, dataclass, field
import json
from pathlib import Path
import uuid

SPECIES = json.loads(Path(__file__).with_name("species.json").read_text())

@dataclass
class Pet:
    id: str
    name: str
    species: str
    born_at: float
    updated_at: float
    hunger: float = 20
    happiness: float = 75
    energy: float = 85
    cleanliness: float = 90
    health: float = 100
    affection: float = 15
    stage: str = "baby"
    personality: str = "curious"
    sleeping: bool = False
    sleep_until: float = 0
    awake_until: float = 0
    next_attention: float = 0
    calls: dict = field(default_factory=dict)
    cooldowns: dict = field(default_factory=dict)
    reaction: str = "idle"
    reaction_until: float = 0
    last_notification: float = 0
    settings: dict = field(default_factory=lambda: {"notifications": True, "mode": "cozy"})

    @classmethod
    def create(cls, now, name="Biscuit", species="blob"):
        if species not in SPECIES:
            raise ValueError(f"Unknown species: {species}")
        if not name.strip() or len(name) > 40 or any(ord(c) < 32 for c in name):
            raise ValueError("Name must be 1–40 printable characters")
        return cls(str(uuid.uuid4()), name.strip(), species, now, now,
                   next_attention=now + 3 * 3600)

    def to_dict(self):
        return asdict(self)
