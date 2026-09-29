# Development checkpoint — 2026-09-28

## Current state

**Local v0.1 acceptance and the scoped v0.2 feature set are complete.** The
core simulation, backup path, self-contained plugin, native interactions,
isolated care-cycle playtest, and first natural-call observation are validated.
Public packaging and longer real-world balance observation remain deliberately
deferred; neither is evidence to invent new care mechanics or retune values.
Project: `/home/dante/Work/hearth-pet`. Working name: Hearth Pet.
Plugin ID: `local.hearth-pet`. Public packaging is intentionally deferred; keep
the local namespace until a future publishing decision.

`local.hearth-pet` is enabled as a self-contained user plugin installed from the
worktree with `./hearth-install install --replace --db /tmp/hearth-pet-dog-default-session.sqlite3`.
It stores its fresh default dog at that `/tmp` path, not the normal save path.
The prior passive blob observation remains preserved at
`/tmp/hearth-pet-session-playtest.sqlite3`. The installer backs up the bar layout
before changes and its uninstall path preserves saves. No real pet save has been
created by development tests. No git remote or public release exists. Hearth Pet
remains local-only with no Git remote; the user may choose a reviewed GitHub source
export after local v0.1 completion, but this is not plugin publication.

## Local acceptance

- [x] Core care simulation, transactional persistence, backup/export, CLI, and
  notification paths have automated coverage and isolated native integration
  evidence.
- [x] The local installer validates and installs a self-contained plugin, preserves
  saves through replacement/removal, and restores the active isolated dog session.
- [x] The active dog produced one naturally timed attention call; its notification
  claim, missed episode, history, and persisted UI state were recorded without
  changing balance values.
- [x] Expanded v0.2 is complete: personalities/fetch, signature tricks with
  distinct animations, walks, cosmetic hearth styles, UUID-derived popup
  keepsakes, the bounded toy-basket inventory/currency loop, and fixed-position
  popup furniture.
- [x] v0.3 presentation adapter is complete: volatile desktop context,
  click-through window-platform roaming, workspace movement, media cue,
  fullscreen/lock/idle/failure suppression, and explicit pet interaction.
- [x] Roster/egg slice: up to three persistent pets or inert eggs, popup
  selection, dog-egg adoption/naming, and a five-minute opt-in visual walk.
- [ ] A public source export remains a separate decision. Before it, remove local
  observation paths and machine-specific handoff detail from `AGENTS.md` and
  `ROADMAP.md`, then review the full history and tracked files again.
- [ ] Public plugin packaging is intentionally out of scope; retain the local
  `local.hearth-pet` namespace and do not add a remote or publish it.

## Implemented and tested

- Persistent UUID, name, default dog and legacy blob species, age,
  baby/child/adolescent/adult stages.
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
- Care calls resolve whenever hunger, hygiene, or health recover past their
  thresholds, including treat and passive health recovery.
- Notification claims only select calls that remain open.
- Care history is timestamp-ordered; offline RETURN follows elapsed-time events.
- `hearth-install` installs only the required plugin files, validates through
  Omarchy, checks prerequisites before filesystem changes, backs up layout
  changes, rejects unsafe `--db` paths before filesystem changes, and uninstalls
  without deleting saves.
- `backup DESTINATION` creates an atomic SQLite copy, refuses overwrite, and
  leaves the live save untouched.
- Stream and action errors are separate so a stream snapshot cannot erase failed
  action feedback.
- The native `hearth-pet` IPC target invokes the same QML action process used by
  popup controls; it supports care actions and notification toggling for hotkeys
  or automation.
- Waybar single-record text-face JSON adapter, escaped tooltip text.
- UUID-assigned `curious`, `cozy`, and `bouncy` personalities; existing saves
  retain their persisted personality.
- Default-ball `fetch` action with bounded personality-specific rewards,
  attention recovery/cadence, native IPC, CLI, JSON, popup control, and sprite
  reaction. The selected toy changes its wording and prop only; no care values,
  room behavior, or owner score are affected.
- Persistent three-session personality-signature trick training. `train` teaches
  Inspect, Snuggle, or Spin, then performs the learned trick; it has no owner
  rank, currency, inventory, or background-rate effect.
- Optional `walk` action with personality-specific wording, bounded companionship
  benefits, a ten-minute cooldown, attention recovery, native IPC, CLI, popup
  control, and dog walking reaction. Its first successful local-day use finds one
  button for the pet-owned toy basket; it adds no location, desktop context,
  room, or owner-rank state.
- Original code-native dog starter sprite with a compact side profile, raised
  tail, care overlays, and uniform pixel scaling from available bar/popup space.
  Legacy blob saves retain their existing renderer.
- Original farm-dog pixel art with compact 16x16 bar art and a more expressive
  24x24 panel pose: floppy ear, distinct muzzle and nose, separated paws,
  upright tail, and a curled sleeping pose. Both renderers use uniform scaling
  and stay within their own grid during every animation frame.
- Persistent, versioned cosmetic appearance identity for future species: palette
  and pattern use independent UUID-derived weighted rolls. Honey/solid is
  common, cocoa/saddle uncommon, and silver/speckled rare. Existing saves load
  as `classic` without a migration or visual surprise; coats never affect care,
  growth, personality, or rewards.
- Persistent, versioned cosmetic hearth state with sunny, cozy, and night
  styles. The `room` action cycles styles through the transactional CLI, JSON,
  native IPC, and popup-control boundaries without changing care values,
  rewards, inventory, currency, or desktop context. Existing saves default to
  the sunny hearth without a migration or visual surprise.
- New pets receive one UUID-derived, persistent popup-only hearth keepsake:
  sprig, teapot, or lamp. It is not earned, selected, collected, or placeable.
  Version-one room state normalizes transactionally to a `none` keepsake so
  existing hearths retain their appearance. Keepsakes never affect care,
  rewards, growth, personality, inventory, currency, or owner standing.
- Persistent, versioned pet-owned toy basket with a starter ball, one button on
  the first successful local-day walk, and rope/bell purchases for two/three
  buttons. `buy` and `select` cross the same transactional CLI, JSON, native
  IPC, and popup boundaries as care actions. Toys only alter play/fetch wording
  and code-native props; they never alter care values, growth, health,
  personality, attention cadence, owner standing, desktop context, consumables,
  selling, random drops, or achievements.
- The same small button shop has popup-only Cushion, Shelf, and Stool furniture
  for two/three/four buttons. Purchase automatically places a fixed-position
  decoration; `place` toggles it while preserving ownership. Version-two room
  state normalizes transactionally to an empty version-three furniture layout.
  Furniture has no grid, freeform positioning, care/reward effect, owner score,
  desktop context, selling, or collection achievement.
- Presentation-only v0.3 desktop adapter: a separate standard-library process
  reads active Hyprland window/workspace/monitor context plus session idle/lock
  hints and sends validated volatile data to QML. A small native surface perches
  on the focused window, changes its perch across workspaces, and uses Omarchy's
  read-only media proxy as a visual-only music cue. Its output-wide surface is
  click-through except for one explicit pet target, which sends the existing
  `pet` action. It is hidden during idle, lock, fullscreen, unavailable, or
  unknown context and never enters the simulation, save, history, CLI, care
  timing, notifications, or owner standing.

74 unit/integration tests pass, including concurrent commands, rollback, corrupt
saves, newer schema rejection, offline cap, midnight sleep, missed-call deduplication,
notification claims/delivery, recovery thresholds, offline history ordering, installer
file/save handling/prerequisites/unsafe paths, backup restore/overwrite protection,
full CLI history, optional notification launch/failure isolation, deterministic
personality assignment, fetch behavior/persistence, training/trick state, walk
behavior/persistence, dog animation-driving moods, weighted cosmetic rarity,
legacy-save compatibility, appearance persistence/rollback safety, room
state persistence, legacy defaults, cosmetic isolation, rollback safety,
UUID keepsake identity, version-one room upgrade safety, bounded inventory
validation/migration/rollback, daily button rewards, purchase/selection
persistence, furniture purchase/placement persistence, action-to-sprite mood
coverage, desktop-context parsing, and unavailable-state fallback.

## Runtime-verified in an isolated test harness

- The manifest validates with `omarchy plugin validate` against installed Omarchy.
- The self-contained plugin replaced the source-linked harness and started in the
  live Omarchy shell with only the `/tmp` test save.
- `bar.shell.serviceFor("local.hearth-pet")` supplied data to the bar and popup.
- Sprite, themed popup, and controls rendered in a screenshot; popup summon worked.
- Shell logs after loading contain no Hearth QML/runtime errors.
- CLI wake/feed actions persisted to the isolated database and the stream reflected them.
- `omarchy restart shell` restarted the shell with one service and preserved the
  isolated pet state.
- Native IPC drove the QML process for wake, treat, pet, and quiet mode. The
  resulting action history and notification setting persisted in the isolated save.
- The installed plugin was actually uninstalled and reinstalled; its `/tmp` save
  survived removal intact.
- Treat was clicked in the live popup; its action persisted and feedback remained
  visible after a stream update. Sprite petting, quiet mode, bar right-click
  petting, and outside-click popup dismissal were likewise exercised with a
  temporary Wayland virtual pointer on the one active monitor.
- A deliberately non-executable action command showed a durable error through a
  stream update; a subsequent valid action cleared it.
- The installed plugin created and reopened an isolated SQLite backup.
- Waybar remains a documented CLI compatibility adapter; no configuration is
  shipped because the supported target is Omarchy's native Quickshell bar.
- A real low-urgency notification for an isolated attention call was displayed
  through the installed desktop notification daemon.
- Omarchy 4.0.4-1's manifest validator and `PluginRegistry.qml` were inspected.
  Schema v1 validates core plugin fields but has no dependency declaration or
  resolution semantics, so requirements are documented and installer-checked
  instead of adding invented manifest fields.
- A deterministic isolated care-cycle playtest at daytime exercised sleep,
  hunger, attention, hygiene, and health. Two hours of sleep raised energy from
  30 to 58; feed, pet, clean, and medicine each closed their relevant call.
  Medicine also resolved health while simultaneous hunger and hygiene calls
  remained open, as expected. No balance values were changed from this one pass.
- A live native-service playtest used a separate `/tmp` save and the installed
  `omarchy-shell hearth-pet care` IPC route. Sleep changed live state; feed,
  pet, clean, and medicine persisted actions and closed their seeded hunger,
  attention, hygiene, and health calls. The final state had no open calls.
- That playtest found two immediate-install races in Omarchy's shell registry:
  a newly copied plugin was not yet discoverable by `plugin enable`, and a
  replacement service could retain its old `--db` property. `hearth-install`
  now requests a plugin rescan before enabling and restarts the shell after a
  replacement. Unit coverage verifies both commands; live reinstallation used
  the intended isolated database. Removal preserved that save.
- The installer now rejects unsafe `--db` values before it can remove or copy a
  plugin. Regression coverage verifies failed new and replacement installs leave
  no new files and no existing plugin removal; the live isolated install likewise
  rejected an unsafe replacement while its stream remained intact.
- A fresh normal-session observation is underway at
  `/tmp/hearth-pet-session-playtest.sqlite3`. Its native stream remained alive
  through the first active ten-minute stretch. Its history recorded manual
  sleep/wake, wash, feed, treat, pet, and play actions, and the final manual
  sleep state had 75.7 energy with no open care calls. Ordinary hunger,
  happiness, energy, and cleanliness drift persisted without a premature care
  call. A later native IPC wake persisted, returned the session to the awake
  idle renderer, and was visible in a live screenshot. Longer unattended timing
  and a naturally opened notification remain pending; no balance values were
  changed.
- While sleeping, the sprite's frame timer continued but every rendered frame
  was identical, making the live bar pet appear frozen. The renderer now applies
  a one-cell two-phase sleep bob every 1.05 seconds and retains the blob's normal
  proportions. It was reinstalled against the isolated session; simulation state
  and care behavior are unchanged.
- A further ordinary daytime observation used the installed plugin's fresh
  `/tmp/hearth-pet-session-playtest.sqlite3` save from 17:16 to 18:10 local.
  Its history showed ordinary care actions and no premature natural call. The
  native `omarchy-shell hearth-pet care sleep` route returned `started`; the
  resulting save immediately recorded both `SLEEP` and `ACTION`, reported the
  sleep renderer mood with 77.1 energy and no open calls, and the live bar
  sprite was visible in a fullscreen capture. No balance values were changed.
  A naturally opened care notification and a longer unattended observation are
  still pending.
- An accelerated isolated native-notification check avoided waiting for wall
  time without bypassing simulation or storage boundaries. A new `/tmp` save
  was advanced through 180 explicit one-minute `Store.transact` calls ending at
  the current time; this opened attention naturally. After installing the
  native plugin against that save, its QML stream claimed the call six seconds
  later. Native IPC `care pet` then persisted `CARE_SUCCESS`. A screenshot did
  not catch the transient toast, so this verifies stream claim and recovery,
  not an additional visually confirmed notification. The plugin was restored
  to `/tmp/hearth-pet-session-playtest.sqlite3` afterward.
- A separate accelerated overnight wake check used a new `/tmp` save, a manual
  sleep action eight hours before the present, and 480 explicit one-minute
  `Store.transact` advances. At the current timestamp it persisted `WAKE`, then
  opened attention; the installed QML stream claimed that call seven seconds
  later and rendered the awake attention state in a screenshot. Native IPC
  `care pet` persisted `CARE_SUCCESS`. The toast had expired before capture, so
  the persisted claim, not the screenshot, is delivery evidence. The installed
  plugin was restored to the passive session database. This verifies the full
  accelerated wake/call/recovery path without establishing real-time balance.
- An isolated bouncy-personality fetch check advanced through normal store
  transactions, woke the temporary pet just before its current-time attention
  call, and used native IPC `care fetch`. The QML stream claimed the
  personality-specific call; fetch persisted its action, `CARE_SUCCESS`, and
  the expected happiness, energy, and affection changes. The installed plugin
  was restored to the passive session database afterward.
- An isolated curious-personality training check seeded two valid practice
  sessions in a new `/tmp` save, then used native IPC `care train` for the third.
  It persisted `TRICK_LEARNED`, `inspect`, training `3`, and the trick renderer
  state. The installed plugin was restored to the passive session database.
- The passive session naturally woke, opened attention, then opened hunger later
  while unattended. Each reached exactly one missed episode; the persisted state
  showed hunger at 70.9, attention and hunger calls open, and the live bar in its
  hungry renderer. No notification toast was captured and no balance values were
  changed from this one observation.
- A fresh isolated default-dog save was installed in the native bar. The dog
  rendered without clipping at the bar's available size; the installed plugin
  was restored to the passive blob session afterward. Further dog-art review is
  visual polish, not a simulation change.
- The dog silhouette was refined to a clear side profile with a projecting head,
  sloped neck, muzzle, visible eye, separated paws, and raised tail. A fresh
  isolated dog exercised fetch, trick learning, and sleep through native IPC;
  tail wag, fetch stride, trick wobble, and tucked sleep tail remain inside the
  16x16 uniform-scaling bounds. The installed plugin now runs a clean fresh dog
  session while the passive blob save remains untouched.
- A fresh isolated cozy dog was installed with the walk interaction and received
  native IPC `care walk`. It persisted the `walk` action, renderer mood, cozy
  wording, no open calls, and the expected 14 happiness, -8 energy, +4 hunger,
  -3 cleanliness, and +3 affection change. The installed plugin was restored to
  the active default-dog session afterward. This is interaction evidence, not
  real-time balance evidence.
- A separate `/tmp` dog session exercised the new 24x24 native panel renderer
  through IPC wake, walk, fetch, and sleep. Screenshots confirmed the detailed
  floppy-eared dog, cocoa/saddle coat, fetch prop, and curled sleep pose at
  panel size; the compact bar renderer remained visible. This was a cosmetic
  integration check only. The plugin was restored to the active dog session
  afterward.
- The active dog session has naturally woken and recorded `BIRTH`, `SLEEP`,
  `WAKE`, and offline `RETURN`, with no care actions, open calls, or notification
  claim. Continue observing it through its first natural call before drawing
  balance conclusions.
- A read-only September 28 status check found the active dog awake with no open
  calls and no notification claim. Its persisted history now also contains one
  bouncy `walk` action at 12:02 local; no action was issued during this check.
  Continue the first-natural-call observation from this post-walk state rather
  than treating the session as a no-care baseline. The full 48-test suite, sprite
  grid/bounds check, and installed-plugin manifest validation passed afterward.
- A later read-only September 28 check at 15:33 MDT found the active dog asleep
  with no open calls or notification claim. Its history had accumulated fetch,
  play, clean, feed, treat, pet, walk, and sleep actions since the earlier status
  check. No natural care call or notification was observed, and no action was
  issued during this check; continue observing this changed session rather than
  treating it as a clean baseline. The full 48-test suite, sprite grid/bounds
  check, and installed-plugin manifest validation passed afterward.
- The atomic backup target now explicitly commits and closes its temporary SQLite
  connection. A regression assertion verifies it emits no `ResourceWarning` on
  cleanup; this does not change backup contents or the live-save boundary.
- The expanded v0.2 hearth feature has source manifest validation, QML syntax
  validation, sprite-grid checks, and unit/CLI coverage. A fresh `/tmp` dog was
  installed in the native bar and received three `care room` IPC actions; cozy,
  night, then sunny persisted in history with unchanged care values. The active
  dog database was restored afterward. A direct popup screenshot is visual
  polish, not additional transaction or IPC evidence.
- The sprite overlay audit found that the feed bowl color nearly matched the
  sunny hearth floor in the detailed popup. Overlay art now lives in a shared
  `Props.js` asset with a contrasting rim, bowl, and food layer. Bounds and
  valid colors are checked for every supported mood/frame in compact and
  detailed dog rendering plus legacy blob overlays; the installed active plugin
  was refreshed without issuing a care action.
- A read-only September 28 observation completed the active dog session's first
  recorded natural call. At 21:24 MDT it opened bouncy Biscuit's attention call;
  the native stream claimed the notification about two seconds later. The call
  reached its single missed episode at 21:54 and remains open after a later feed,
  which does not satisfy attention. The current native snapshot is awake/idle
  with the open attention call, 69.9 energy, 77.0 cleanliness, and notifications
  enabled. No CLI, IPC, or direct SQLite write was used, and this single result
  did not change balance values.
- The UUID-derived keepsake slice passed the full 55-test suite, sprite checks,
  standalone `PetPanel.qml` syntax validation, and source manifest validation.
  A fresh `/tmp` dog received the persistent `sprig` keepsake with all initial
  care values unchanged. After installation against that isolated save, native
  IPC `care room` persisted only the sunny-to-cozy hearth style transition and
  retained the sprig. The active dog database was restored immediately. This is
  transaction/IPC evidence, not a direct popup visual review.
- The toy-basket slice passed the full 61-test suite, sprite checks, QML syntax,
  and source manifest validation. A new `/tmp` save earned two buttons through
  transactional walks on separate local days; installed native IPC `buy rope`
  persisted the rope, its selection, zero remaining buttons, `TOY_ADDED`, and
  `ACTION` history. The active dog database was restored immediately. This is
  deterministic transaction/IPC evidence, not balance or direct popup evidence.
- The furniture slice passed the full 63-test suite, sprite checks, QML syntax,
  and source manifest validation. An isolated temporary pet earned two buttons,
  then native IPC `buy cushion` persisted the auto-placed Cushion and zero
  buttons. Native IPC `place cushion` persisted its placement toggle without
  removing ownership. The active dog database was restored immediately. This is
  deterministic transaction/IPC evidence, not balance or direct popup evidence.
- The popup inventory UI is now consolidated behind one `▦ Inventory` button.
  Its expanded six-item icon grid retains toy selection, shop purchase, and
  furniture placement behavior without changing the model or action boundary.
  Source QML syntax, the full 63-test suite, sprite checks, and manifest
  validation passed; the active dog plugin was refreshed without a pet action.
  A direct visual review remains pending and must use a separate `/tmp` save.
- The v0.3 adapter boundary is now documented before implementation in
  `docs/v0.3-desktop-adapter.md`. It explicitly keeps desktop context volatile
  and outside the simulator, snapshot, SQLite state, history, and notifications;
  it defines fullscreen, lock, idle, unknown, and failure suppression before
  roaming is considered. This design-only checkpoint was checked against the
  current service/model boundary; 63 unit/integration tests, sprite checks,
  source manifest validation, and standalone `PetPanel.qml` lint passed. No
  plugin install or observation-save action occurred.
- The first v0.3 context-stream implementation now reads only the local
  `hyprctl -j activewindow` fullscreen field and `loginctl` session idle/lock
  hints from `integrations/desktop_context.py`, outside `hearthpet/`. It emits
  a validated volatile record to a separate QML process and fails closed to
  unavailable/unknown without retaining previous desktop state. Parser and
  failure-default tests passed. An isolated plugin install started the copied
  context stream and observed active, unlocked, non-fullscreen context; its
  temporary database contained only `BIRTH`, then the active dog database was
  restored. No desktop surface or care behavior uses this context yet, so
  fullscreen/lock suppression for future roaming remains unimplemented and
  unverified. After source validation, the installed plugin was refreshed
  against the active dog database without a pet action.
- The completed v0.3 desktop surface was installed against a fresh `/tmp` dog.
  A fullscreen capture visibly showed the compact dog perched at the focused
  terminal's lower edge with the surrounding output unobscured. The focused
  terminal was toggled into Hyprland fullscreen through its Lua dispatcher; a
  second capture showed the pet surface absent, then the terminal was returned
  to its original tiled state. The temporary save recorded stream-created
  `BIRTH` and automatic nightly `SLEEP`, with no care action. The installed
  plugin was restored to the active dog database.
  This is isolated native rendering/suppression evidence, not balance evidence.
- The roster/egg slice passed 74 unit/integration tests, sprite checks, QML
  syntax, and source manifest validation. An isolated pet earned ten buttons
  through explicit transactional walks; native IPC adopted a dog egg, then a
  121-minute explicit transaction advance hatched it. Native IPC check-in and
  hatch naming created Miso with fresh care state while Biscuit remained in the
  same roster. The active dog database was restored afterward. This verifies
  transactional adoption/hatch naming, not real-time egg balance or popup visual
  layout.

`qmllint` ran, but standalone lint cannot resolve Omarchy's `qs.Ui` and
`qs.Commons` imports without a shell import context. It also warns about
Quickshell's `QProcess::ExitStatus` type metadata. These results are **not** proof
that the UI works. An initially ambiguous `BarWidget` type was changed to
`Ui.BarWidget` using an explicit import alias.

## Known gaps / edge cases to fix

- No packaged dependency metadata.
- Five-minute-gap detection is an offline heuristic, **not AFK detection**. A running
  stream still accrues ordinary care needs while the user is AFK. Hyprland/idle
  integration is scheduled for v0.3; do not claim otherwise.
- Personality affects interaction wording and fetch outcomes so far; it has no
  effect on background need rates, growth, or other numerical care actions.
- Growth is age-based; history-influenced evolution is not implemented.
- One original dog starter species is available; legacy blob art remains only
  for save compatibility. Cat, T-rex dinosaur, alien, and giraffe are planned
  non-adoptable registry entries until original sprites exist. Training teaches
  one signature trick, and the toy basket is deliberately limited to
  ball/rope/bell presentation and fixed Cushion/Shelf/Stool decoration. There is
  no thirst, default desktop roaming, freeform placement, or death.
- Coat colors and patterns are cosmetic groundwork only. The initial weighted
  pools are intentionally small; future species need art masks rather than a
  new save-field design. Do not retune rarity or add collection mechanics from
  this cosmetic slice.
- Balance values and sleep schedule need real user playtesting and settings later.

## EXACT NEXT TASK

**Maintain the completed local v0.1/v0.2/v0.3 roster build and observe balance without
adding speculative care mechanics or a new desktop-state persistence layer.**

1. Read `AGENTS.md`, this roadmap, and inspect the current installer/README.
2. Leave the installed native plugin on
   `/tmp/hearth-pet-dog-default-session.sqlite3` for continued ordinary
   observation. Its first recorded natural attention call was notification-claimed
   and later missed; record future call/recovery timing and visible native state
   without speculative tuning. The passive blob observation remains preserved
   separately as background balance evidence.
3. The popup inventory grid and roster/egg naming flow have source validation
   but no direct visual review. Any popup screenshot must use a new `/tmp` save
   and restore the active dog session afterward. Keep hearth, toys, furniture,
   eggs, and roster selection free of owner ranking, desktop-state persistence,
   and care effects beyond the documented attention walk.
4. If a focused desktop regression check is needed, use a separate `/tmp`
   save and explicit minute-by-minute `Store.transact` timestamps. Restore the
   active dog session database immediately after the check, and label its result
   as deterministic integration evidence rather than balance evidence.
5. The roster/egg and v0.3 desktop presentation are complete. Keep compositor, idle, workspace,
   window geometry, and media state volatile and outside `hearthpet/`, SQLite,
   snapshots, history, notifications, and care values. Observe lock, idle,
   multi-monitor, media-playing, and pointer click-through behavior only on a
   separate `/tmp` save before recording further runtime evidence. Do not add
   automatic care, desktop-state persistence, tracking, or new roaming rewards.
6. Keep distribution local. Do not add a Git remote or publish
   `local.hearth-pet`. The expanded v0.2 set is complete; do not expand the toy
   basket/furniture into consumables, selling, random drops, shop rotation,
   achievements, owner scoring, care effects, rewards beyond its one daily walk
   button, freeform placement, or desktop context. Any future feature requires a
   new narrow design and a separate milestone.
7. If a public source export is later requested, first sanitize local observation
   paths and machine-specific handoff material from `AGENTS.md` and `ROADMAP.md`,
   then review all tracked files and history before adding a remote. Publishing
   the plugin remains a separate decision.
8. Run `/usr/bin/python -m unittest discover -s tests -v`, validate the plugin,
   and update this roadmap after meaningful observations.

The user approved targeting the installed native bar instead of adding Waybar.
Do not ask them to repeat that decision. Keep v0.2 interactions narrow.

## Later milestones

- v0.1: local functional acceptance complete: tested native pet, notifications,
  installation/removal, one natural-call observation, documentation, and simple
  save backup/export. Public packaging and longer balance observation are deferred.
- v0.2: personality effects, default-ball fetch, signature trick training and
  animation, optional walks, a cosmetic hearth, one UUID-derived popup keepsake,
  a bounded toy-basket currency loop, and fixed popup furniture are complete.
  Future additions require a separate, deliberate milestone.
- v0.3: complete: compositor/idle context adapter, click-through roaming,
  focused-window platforms, workspace positions, mouse petting, fullscreen/lock
  suppression, and read-only media/fullscreen cues. Further observations do not
  justify new simulation mechanics or persisted desktop data.
- v0.4: history-influenced evolution, hidden conditions, collectibles, shop, species,
  achievements and additional animations. Classic mode needs deliberate design.
