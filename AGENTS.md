# Omapet Development

Read `ROADMAP.md` first for current priorities and design direction.

## Core principles

- Build iteratively. The pet should feel alive; keep numeric internals supportive rather than turning the companion into a spreadsheet.
- Python standard library + SQLite (`src/omapet/`) for simulation and persistence; native Omarchy 4.6 QML (`qs.Ui`, `qs.Commons`) for UI.
- Keep simulation free of GUI/Hyprland calls. Supply timestamps explicitly in tests.
- All writes/actions go through `Store.transact`; never silently reset saves on errors.
- Keep art assets (`assets/`) separate from simulation logic. Pixel sprites live in explicit grids (`16x16` compact bar, `24x24` detailed panel) with uniform pixel scaling.
- Use `/usr/bin/python` on this machine to avoid mise environment differences.
- Test with temporary databases or `--db`; never mutate the user's real save (`~/.local/state/omapet/pet.sqlite3`) in automated tests.
- Run `/usr/bin/python -m unittest discover -s tests -v` and `node tests/check_sprites.js` after simulation, store, or art changes.
- Follow the Omarchy `omarchy` and `omarchy-make-plugin` skills for all shell/QML work:
  - `/usr/share/omarchy/` is reference-only — never edit it.
  - Use `import qs.Commons as Commons` (`Commons.Color.*`, `Commons.I18n.*`, `Commons.Translations`), `Style.*`, and `Ui.Button` / `Ui.TextField` / `Ui.PopupCard`.
  - Use `textFormat: Text.PlainText` on every `Text` element.
  - Validate with `omarchy plugin validate` and `omarchy agent look plugin` after QML changes.
- Keep distribution local-only unless the user explicitly asks to publish or push to a remote.

## Current baseline

- Project folder: `/home/dante/Work/omapet`
- Omarchy plugin ID: `selessi.omapet` (installed to `~/.config/omarchy/plugins/selessi.omapet`)
- CLI: `./omapet` (Python package `src/omapet/`)
- IPC target: `omarchy-shell omapet ...`
- Installer: `./omapet-install install [--replace] [--db PATH]` / `uninstall`
- Persistent save: `~/.local/state/omapet/pet.sqlite3`
- Renamed from Hearth Pet (`local.hearth-pet`) and modernized to Omarchy 4.6.1-1 (`qs.Ui` controls, `Commons.Color` / `Style` tokens, `i18n/en.json` translations, verified Material Design Nerd Font glyphs, idle-safe timers, null-safe bindings, and `Style.reduceMotion`).
- 6 adoptable pixel-art species (`dog` Beagle, `labrador`, `golden`, `poodle`, `pug`, `cat`) sharing 12 semantic coat roles in `assets/Coat.js` (`fromHex()` + procedural patterns).
- Roadmap direction: cozy, low-maintenance desktop companion (Gentle Rhythm with zero sickness/punishment, autonomous bottom-screen-edge stroller, themed Houses with 2–4 pet families, same-species genetics & breeding, treats/favorites, and Coat Codex).
