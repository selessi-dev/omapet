# Omapet

A cozy, zero-guilt pixel companion living in your Omarchy bar and strolling across your desktop.

![Omapet Preview](preview.png)

## Highlights

- **6 Pixel-Art Breeds:** Adopt a Beagle, Labrador, Golden Retriever, Poodle, Pug, or Cat — each with hand-crafted 16×16 bar sprites and 24×24 detailed room/roaming animations.
- **Gentle Rhythm (Zero Guilt):** No sickness, no care mistakes, no punishment, and no pet death. Leave your desktop for days and your pets stay comfortable and cozy.
- **Desktop Strolling:** Toggle 1-click bottom-screen-edge roaming. Pets stroll, sit, nap, perk up with a `♪` when music plays, and bound after tossed toys or treats. Strictly click-through outside the pet hitbox, and automatically pauses in fullscreen, lock screen, or idle.
- **Treats, Toys & Tricks:** Discover each pet's hidden favorite treat and favorite toy, collect 6 toys (Ball, Rope, Bell, Wand, Plush, Yarn), and teach personality-driven signature tricks (`inspect`, `snuggle`, `spin`).
- **Themed Houses & Families:** Unlock 4 themed homes (**Sunny Cottage**, **Pine Cabin**, **Sunlit Garden**, **Starlight Loft**) with live time-of-day window lighting, up to 4 companions per house, and multi-pet family strolling.
- **Coat Genetics & Codex:** Randomized breed-authentic coats, hidden recessive traits, harmony-driven same-species breeding, family trees, and a Coat Codex.

## Installation

Install and enable directly from GitHub via Omarchy:

```sh
omarchy plugin add https://github.com/selessi-dev/omapet --enable
```

Click the Omapet icon in your bar to pick your first breed and name your companion.

## Update & Removal

```sh
# Update to the latest version
omarchy plugin update selessi.omapet

# Remove the plugin (never deletes your pet save)
omarchy plugin remove selessi.omapet
```

Your persistent save lives at `$XDG_STATE_HOME/omapet/pet.sqlite3` (default `~/.local/state/omapet/pet.sqlite3`). Removing or updating the plugin never touches your save.

## Dependencies & Permissions

- **Runtime:** Python 3.10+ standard library with SQLite (zero `pip` dependencies) and Omarchy 4.6+ (`omarchy` CLI + Quickshell).
- **Desktop roaming:** Uses `hyprctl` and `loginctl` (read-only) while roaming is enabled to respect fullscreen, screen lock, idle state, and active monitor bounds.
- **Optional notifications:** Uses `notify-send` if installed and enabled in the popup header.
- **No elevated privileges or network access:** No `sudo` or `pkexec` is required, and Omapet never makes network requests.

## Controls & Shortcuts

| Where | Action | Result |
| --- | --- | --- |
| **Bar widget** | Left-click | Open / close the Omapet panel |
| **Bar widget** | Right-click | Give your pet a quick pat |
| **Bar widget** | Middle-click | Toggle bottom-edge desktop strolling |
| **Desktop stroller** | Left-click pet | Pet them right on your desktop |
| **Desktop stroller** | Right-click pet | Toss their equipped toy across the screen |
| **Popup room** | Click pet (or `Tab` + `Space`/`Enter`) | Pet them with a floating heart |
| **Popup** | `Esc` | Cancel rename or close the panel |

## Native IPC & CLI

Control Omapet from keybindings or scripts via `omarchy-shell`:

```sh
omarchy-shell omapet care pet
omarchy-shell omapet care feed
omarchy-shell omapet treat salmon
omarchy-shell omapet roam toggle
omarchy-shell omapet toss
omarchy-shell omapet notifications false
```

You can also interact directly with the CLI (`./omapet status`, `./omapet --db /tmp/sandbox.sqlite3 status`, `./omapet backup /path/to/backup.sqlite3`). See [docs/cli.md](docs/cli.md) for the complete CLI, JSON, and IPC reference.

## Local Development & Testing

```sh
git clone https://github.com/selessi-dev/omapet.git
cd omapet

# Run tests, sprite verification, and Omarchy plugin validation
/usr/bin/python -m unittest discover -s tests -v
node tests/check_sprites.js
omarchy plugin validate .
omarchy agent look plugin .

# Optional: install from local checkout (use --replace to overwrite, --db PATH for an isolated save)
./omapet-install install
./omapet-install uninstall
```

## Architecture

- `src/omapet/model.py`, `src/omapet/appearance.py`, `src/omapet/species.json`: serializable pet/egg identity, species registry, Mendelian coat genetics, personalities, tricks, room state, and toy basket.
- `src/omapet/engine.py`: deterministic minute-step simulation (Gentle Rhythm: soft wishes, no punishment), offline caps, actions, cooldowns, pair harmony, and breeding.
- `src/omapet/store.py`: transactional SQLite persistence (schema v4, migrations v1–v4), houses/roster management, eggs, breeding, coat codex, atomic backups, and notification claims.
- `src/omapet/presentation.py`: versioned JSON snapshot and Waybar fallback adapter.
- `src/omapet/notifications.py`: optional markup-safe freedesktop notifications via `notify-send`.
- `src/omapet/cli.py`, `omapet`: shared CLI/UI command boundary and 5-second snapshot stream.
- `integrations/desktop_context.py`, `desktop-context`: volatile Hyprland/logind context adapter (active only while roaming).
- `Service.qml`, `BarWidget.qml`, `PetPanel.qml`, `PetSprite.qml`, `EggSprite.qml`, `RoamingPet.qml`, `i18n/en.json`: native Omarchy 4.6 Quickshell plugin.
- `assets/*.js`: code-native pixel art, coat palettes/patterns, props, room styles, and toy metadata.

See [ROADMAP.md](ROADMAP.md) for design direction and future ideas.

## License

[MIT](LICENSE)
