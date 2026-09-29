# Hearth development

Read `ROADMAP.md` first. It contains verified status, known gaps, and the exact next task.

- Build iteratively. The pet should feel alive; keep numeric needs under the experience.
- Python standard library + SQLite for simulation/state; native Omarchy QML for UI.
- Keep simulation free of GUI/Hyprland calls. Supply timestamps explicitly in tests.
- All writes/actions go through the store's transaction boundary; never rewrite saves
  on errors. Never introduce an owner-score UI.
- Keep art separate from the engine. Placeholder assets are original code-native art.
- Use `/usr/bin/python` on this machine to avoid mise environment differences.
- Test with temporary databases or `--db`; don't mutate the user's real pet for tests.
- Run `/usr/bin/python -m unittest discover -s tests -v` after simulation/store changes.
- Desktop edits require reading the available Omarchy skill and its plugin guide.
  `/usr/share/omarchy` is reference-only. Use supported user plugin/config paths.
- User approved native Quickshell bar as primary; Waybar is a compatibility target.
- No subagent delegation requested. Keep the work in this agent unless user asks.
- Update ROADMAP.md at meaningful checkpoints; distinguish runtime verified from scaffolded.
- Keep distribution local-only: do not add a Git remote, push, or publish the
  plugin. After local v0.1 completion, GitHub source sharing is an option only
  after reviewing history and files for private machine data.

## Current handoff

- The installed plugin intentionally runs the fresh default-dog session at
  `/tmp/hearth-pet-dog-default-session.sqlite3`. The passive blob observation
  remains preserved at `/tmp/hearth-pet-session-playtest.sqlite3`; do not
  replace it or issue care actions unless conducting a separately documented
  isolated test.
- A fast-forwarded desktop notification test must use a new `/tmp` database,
  advance only through `Store.transact` with explicit one-minute timestamps,
  and restore the active dog database through `./hearth-install install --replace
  --db /tmp/hearth-pet-dog-default-session.sqlite3` afterward.
- The complete accelerated wake path is verified: an eight-hour manual sleep
  reached `WAKE`, opened attention at the current timestamp, was claimed by the
  native stream, and was resolved through native IPC. Treat this as integration
  evidence, not real-world balance evidence.
- v0.2 now includes UUID-assigned `curious`, `cozy`, and `bouncy` personalities
  plus the default-ball `fetch` action. Personality changes interaction wording
  and fetch outcomes only; do not let later features turn it into an owner score.
- Three cooldown-spaced `train` actions teach the personality-signature Inspect,
  Snuggle, or Spin trick. Training persists pet progression only; it must never
  become an owner rank, score, currency source, or inventory system.
- New pets default to the original code-native `dog` species. The legacy `blob`
  species remains supported for persisted saves. The sprite uses 16x16 compact
  bar art and 24x24 detailed panel art with uniform available-space scaling;
  keep future art inside its selected grid and never stretch it non-uniformly.
- The active dog session reached its first observed natural call at 21:24 MDT
  on September 28: bouncy Biscuit opened an attention call and the native stream
  claimed its notification two seconds later. The call was missed at 21:54; a
  subsequent feed did not resolve it, as intended. A read-only SQLite check found
  the pet awake with the attention call still open, notifications enabled, and an
  ordinary idle native snapshot. This is one observation, not balance evidence;
  continue observing without speculative tuning.
- The optional `walk` action is transactional and expressive, with bounded
  companionship benefits and small energy, hunger, and cleanliness costs. It
  has no desktop-context integration, owner ranking, or room mechanics. Its
  first successful local-day use finds one pet-owned button for the toy basket.
- The expanded v0.2 slice includes a versioned, persistent sunny/cozy/night
  cosmetic hearth. It is displayed only in the detailed popup and cycles through
  the same transactional CLI/IPC boundary as care actions. It must never alter
  care rates, rewards, inventory, currency, or owner ranking. Its native IPC
  cycle is verified on a new `/tmp` save; any further visual review must use a
  separate save before restoring the active dog session.
- New pets receive one persistent UUID-derived popup-only hearth keepsake:
  sprig, teapot, or lamp. Existing version-one room saves normalize to `none`,
  preserving their prior appearance. Keepsakes are not earned, selected,
  collected, or placeable, and must never affect simulation, rewards, care, or
  owner standing. An isolated native IPC room cycle retained the temporary
  pet's sprig while the active dog session was restored afterward.
- v0.2 now includes a small pet-owned toy basket: every pet starts with a ball,
  the first successful walk of each local day finds one button, and rope/bell
  toys cost two/three buttons. Toys only change play/fetch wording and props;
  they never affect care values, growth, health, personality, or owner standing.
  Existing saves normalize to the starter ball. Native IPC `buy rope` persisted
  the isolated pet's inventory before the active dog session was restored.
- The toy-basket shop now also carries popup-only Cushion, Shelf, and Stool
  furniture for two/three/four buttons. Purchases place the item at its fixed
  hearth spot; `place` toggles it without changing ownership. Existing rooms
  normalize to an empty version-three layout. Furniture has no grid, freeform
  placement, care effect, reward effect, owner rank, or desktop context. Native
  IPC `buy cushion` then `place cushion` persisted its ownership and placement
  toggle in an isolated save before restoring the active dog session.
- The popup inventory is consolidated behind `▦ Inventory`. It expands to a
  six-item icon grid for toys and furniture, retaining the same transactional
  buy/select/place actions. Source QML syntax, the full 74-test suite, sprite
  checks, and manifest validation passed before the active dog plugin refresh.
  A direct visual review must still use a separate `/tmp` save before restoring
  the active dog session.
- v0.3 now has a volatile desktop adapter and click-through native roaming
  surface. It reads active window/workspace/monitor geometry and session
  idle/lock hints outside `hearthpet/`, perches on the focused window, shifts
  across workspace slots, and uses existing media playback only as a visual
  cue. It is hidden for idle, lock, fullscreen, unavailable, and unknown
  context. The only desktop interaction is an explicit pet click through the
  existing transaction boundary. A fresh `/tmp` native test rendered the pet
  and visually confirmed fullscreen suppression; its save recorded `BIRTH` and
  an automatic nightly `SLEEP`, with no care action, before the active dog
  database was restored. Lock, idle, multi-monitor,
  playing-media, and pointer click-through still need ordinary isolated visual
  observation, not speculative feature changes.
- The roster/egg slice supports three total pets and eggs. Dog eggs cost ten
  pet-owned buttons, remain inert for two hours, always notify at hatch, and
  require a popup check-in name before becoming a pet. The isolated native IPC
  path adopted a dog egg, advanced it through explicit one-minute transactions,
  checked in, and named Miso; Biscuit and Miso persisted separately before the
  active dog database was restored. Cat, T-rex dinosaur, alien, and giraffe are
  planned non-adoptable registry entries pending original sprite work.
