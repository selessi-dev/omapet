# Omapet

A persistent pixel companion living in your Omarchy desktop bar and on your windows.

## Quick start

Requires Python 3.10+ with SQLite (no pip dependencies) and Omarchy (`omarchy` CLI + Quickshell).

```sh
./omapet status
./omapet name Biscuit
./omapet feed
./omapet pet
./omapet play
./omapet fetch
./omapet walk
./omapet train
./omapet clean
./omapet sleep
./omapet wake
./omapet room
./omapet buy rope
./omapet select rope
./omapet buy feather
./omapet select feather
./omapet adopt dog
./omapet select-pet PET_ID
./omapet hatch NAME
./omapet history
./omapet --json status
./omapet notifications off
./omapet backup /path/to/pet-backup.sqlite3
```

See [docs/cli.md](docs/cli.md) for the complete command, JSON, and IPC reference.

The default persistent save lives at `$XDG_STATE_HOME/omapet/pet.sqlite3` (falling back to `~/.local/state/omapet/pet.sqlite3`). To experiment without touching your real pet:

```sh
./omapet --db /tmp/omapet-sandbox.sqlite3 status
```

## Install into Omarchy

Install and enable Omapet directly from GitHub:

```sh
omarchy plugin add https://github.com/dpass47/omapet.git --enable
```

Update or remove the Git-managed plugin:

```sh
omarchy plugin update dante.omapet
omarchy plugin remove dante.omapet
```

Removing the plugin does not delete your pet save. If Omapet is already installed
using the local installer below, remove that installation before adding it from
GitHub; Omarchy will not overwrite an existing plugin.

### Install from a local checkout

For development or to specify an alternate database, clone the repository and
use the local installer:

```sh
git clone https://github.com/dpass47/omapet.git
cd omapet
./omapet-install install
# Replace an existing install:
./omapet-install install --replace
# Optional: use a different save:
./omapet-install install --db /path/to/pet.sqlite3
# Remove plugin (never deletes your pet save):
./omapet-install uninstall
```

Native IPC commands for hotkeys or scripts:

```sh
omarchy-shell omapet care pet
omarchy-shell omapet care feed
omarchy-shell omapet care walk
omarchy-shell omapet buy rope
omarchy-shell omapet select rope
omarchy-shell omapet select feather
omarchy-shell omapet notifications false
```

## Testing & verification

```sh
/usr/bin/python -m unittest discover -s tests -v
node tests/check_sprites.js
omarchy plugin validate .
omarchy agent look plugin .
```

## Architecture

- `src/omapet/model.py`, `src/omapet/appearance.py`, `src/omapet/species.json`: serializable pet/egg identity, species registry, cosmetic coat genetics, personalities, tricks, room state/furniture, and toy basket.
- `src/omapet/engine.py`: deterministic minute-step simulation (Gentle Rhythm: soft wishes, no punishment), offline caps, actions, cooldowns, pair harmony, and breeding.
- `src/omapet/store.py`: transactional SQLite persistence (schema v4, migrations v1–v4), houses/roster management, eggs, breeding, coat codex, atomic backups, and notification claims.
- `src/omapet/presentation.py`: versioned JSON snapshot and Waybar fallback adapter.
- `src/omapet/notifications.py`: optional freedesktop notifications via `notify-send`.
- `src/omapet/cli.py`, `omapet`: shared CLI/UI command boundary and 5-second snapshot stream.
- `integrations/desktop_context.py`, `desktop-context`: volatile Hyprland/logind context adapter for QML roaming only.
- `Service.qml`, `BarWidget.qml`, `PetPanel.qml`, `PetSprite.qml`, `EggSprite.qml`, `RoamingPet.qml`, `i18n/en.json`: native Omarchy 4.6 Quickshell plugin.
- `assets/*.js`: code-native pixel art, coat palettes/patterns, props, room styles, toys, and furniture metadata.

See [ROADMAP.md](ROADMAP.md) for planned features and design milestones.

## License

[MIT](LICENSE)
