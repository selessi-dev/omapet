# Development checkpoint — 2026-09-25

## Current state

**v0.1 is not complete.** Working, tested simulation/CLI foundation plus unverified
native UI scaffolding. The user asked to stop and commit before live desktop testing.
Project: `/home/dante/Work/hearth-pet`. Working name: Hearth Pet.
Plugin ID: `local.hearth-pet` (choose a publishing namespace before release).

No user config has been edited. No plugin is installed/enabled. No real pet save
has been created by development tests. No git remote or public release exists.

## Implemented and tested

- Persistent UUID, name, blob species, age, baby/child/adolescent/adult stages.
- Hunger, happiness, energy, cleanliness, health, affection.
- Feed, treat, pet, play, wash/clean, medicine, sleep, wake.
- Real elapsed time, minute-step simulation, timestamp rollback guard.
- Gentle capped offline progression; preserves the creature across app shutdowns.
- Individual hunger, hygiene, health and attention care episodes with deadlines.
- Answered calls, recovery after a miss, one care mistake per unresolved episode.
- Dirty-at-bedtime mistake; nightly and manual sleep; action cooldowns.
- SQLite atomic transactions, schema version guard, concurrent command safety.
- Append-only care history, last 20 events exposed by CLI/view.
- Corrupt saves fail visibly and are never silently reset.
- JSON protocol v1; CLI and UI use the same engine/store.
- Persistent notification toggle, coalesced notification claims with 30-minute cooldown.
- Waybar single-record text-face JSON adapter, escaped tooltip text.

18 unit/integration tests pass, including concurrent commands, rollback, corrupt
saves, newer schema rejection, offline cap, midnight sleep, missed-call deduplication,
and notification claims. Real notification delivery has NOT been exercised.

## Written but not runtime-verified

- Omarchy service + bar-widget manifest.
- Shell-owned Python stream with retry and QML action process.
- Animated code-native pixel blob with state-specific expressions.
- Themed popup with care actions, narrative response, recent memories, mute button.
- Clicking the large sprite pets it; right-clicking the bar pet does the same.

`qmllint` ran, but standalone lint cannot resolve Omarchy's `qs.Ui` and
`qs.Commons` imports without a shell import context. It also warns about
Quickshell's `QProcess::ExitStatus` type metadata. These results are **not** proof
that the UI works. An initially ambiguous `BarWidget` type was changed to
`Ui.BarWidget` using an explicit import alias.

## Known gaps / edge cases to fix

- No end-to-end QML loading, screenshot review, popup geometry, or interaction test yet.
- No install/uninstall helper, packaged dependency metadata, or Waybar config example.
- Notifications can select a recently opened call that was already answered; filter
  candidates to still-open calls before sending. Add a regression test.
- A treat that lowers hunger past its threshold does not close an existing hunger
  call. Passive health recovery can likewise leave a stale health call. Centralize
  condition-based resolution and add tests.
- Offline `RETURN` is currently queued before older simulated wake/growth events;
  ensure care-history display is chronologically correct.
- UI command errors and stream errors share one error string; a subsequent stream
  snapshot can clear an action error too quickly. Verify and make feedback durable.
- CLI `history` only exposes the latest 20 events despite retaining all in SQLite.
- Five-minute-gap detection is an offline heuristic, **not AFK detection**. A running
  stream still accrues ordinary care needs while the user is AFK. Hyprland/idle
  integration is scheduled for v0.3; do not claim otherwise.
- No backup/export command; SQLite protects transactions but not disk loss.
- Cozy-only; personality field is placeholder metadata with no behavioral effect yet.
- Growth is age-based; history-influenced evolution is not implemented.
- Placeholder species/art only. No thirst, inventory, toys, training, roaming, or death.
- Balance values and sleep schedule need real user playtesting and settings later.

## EXACT NEXT TASK

**Finish the core care-episode edge cases before installing the native UI.**

1. Read `AGENTS.md`, this roadmap, and `hearthpet/engine.py`, `store.py`.
2. Add failing regression tests for: a treat resolving hunger; passive recovery
   resolving illness; answering a call before the stream claims its notification;
   chronological care history after an offline return.
3. Implement those fixes without resetting existing saves. Run:
   `/usr/bin/python -m unittest discover -s tests -v`.
4. Then validate the QML in the installed Omarchy shell context with an isolated
   test save first. Read the Omarchy skill and plugin guide before touching config.
   Verify the facade lookup `bar.shell.serviceFor("local.hearth-pet")`, service
   startup, stream parsing, reaction persistence, native popup and theme integration.
5. Prepare a reversible local installation (backup config, preserve saves on
   removal), then enable the plugin using Omarchy's supported commands. Respect
   filesystem permissions; never modify `/usr/share/omarchy`.
6. Confirm one service across monitors, successful actions and persisted restart,
   quiet notifications, right-click petting, outside-click popup dismissal, and no
   shell errors. Capture/review the sprite/popup before claiming v0.1 is usable.
7. Update this roadmap and commit the verified milestone.

The user approved targeting the installed native bar instead of adding Waybar.
Do not ask them to repeat that decision. No need to broaden into v0.2 yet.

## Later milestones

- v0.1 completion: tested native pet, notifications, installation/removal, care
  balancing, documentation, simple save backup/export.
- v0.2: physical petting, personality effects, toys/fetch, training, walks,
  inventory/currency, small room.
- v0.3: compositor/idle context adapters, click-through roaming, window platforms,
  workspace reactions, mouse interaction, fullscreen/lock suppression, music/game cues.
- v0.4: history-influenced evolution, hidden conditions, collectibles, shop, species,
  achievements and additional animations. Classic mode needs deliberate design.
