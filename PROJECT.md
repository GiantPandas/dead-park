# Dead Park — Project Plan & Handoff

> **Resuming in a new session? Read this file top to bottom first.** It is the source of truth for
> state, plan, and how to get oriented. **Append to the Session log at the bottom of every work
> session** (newest first) so the next session can pick up cleanly. Design vision lives in
> `docs/design.md` (the "kinetic economy" — tricks power combat, momentum is defense, bank cash or
> bail).

## What this is

**Dead Park** — an early-2000s skate game reimagined as a third-person horde shooter roguelike,
built on **ORC BLOOD** (a 3D engine driven from files through one command) in the **Blood**
language. A municipal skate park at golden hour, overrun by the dead: skate it, shoot the horde,
chain tricks for a multiplier. Five waves, one upgrade choice between each.

- **Repo:** https://github.com/GiantPandas/dead-park.git (main = source, gh-pages = playable build)
- **Live:** https://giantpandas.github.io/dead-park/
- **Engine:** `~/orc-blood` (ORC BLOOD 0.11.1). Run it from the project as
  `node ../orc-blood/cli/orc.mjs` (abbreviated **`orc`** below).
- **Skills to load first:** `orc-blood-gamedev` (engine/kit/QA/visual bar) and `blood-lang-dev`
  (Blood syntax — never guess it).

## Current state (what's done and working)

- **Full game loop:** 5 waves, horde AI (shambler/runner/brute), shooting, THPS2-style tricks,
  pick-1-of-3 upgrades, win/lose, restart. An **auto player wins** (`plays/win.play`, ~64 s).
- **Tricks (THPS2 feel):** ollie, 360 spin (FRONTSIDE 1 360 +170), INDY grab (+70), sketchy
  landings (off-axis → stumble), combo multiplier with decay timer, trick popups, mult swell.
- **Controls:** WASD skate, mouse aim (over-the-shoulder `aim_cam`), Space ollie, E grab, A/D spin,
  J/click fire, 1/2/3 upgrade pick, R restart. Hot-aim assist + crosshair with recoil/hit-markers.
- **Art:** weathered park materials (limestone floor, stone walls, rusted rails/cans via `stuff:`
  materials). The rider is **kite** — a guest character imported from BassFighter3d
  (`models/kite.blood` → `assets/kite.glb` via `orc move`; UE-style skeleton; Idle/Walk/Air/Grab/
  Stumble) — **integrated as a `kit.actor`**: stands on the board, raises the gun to aim, spins
  with the board as one unit, reaches to grab. Muzzle flash rides the hand. The original sculpted
  skater (`models/skater.blood`) stays in the repo as a fallback.
- **Publish pipeline:** `orc publish` → orphan gh-pages push → Pages auto-builds (~30–60 s).

### Known gaps / rough edges (honest list — fix these early)
1. **Trick poses are baked but read a touch shallow** — Air/Grab/Stumble `.Act` clips exist (kite +
   skater) and `show.look` picks the pose by air/grab/stumble, so jumps no longer hold the Idle
   stance. The clip sheet says the tuck/grab could commit deeper — polish, not a blocker.
2. **Zombies are still primitives** (box figures) — need sculpted hooded/rotting figures.
3. **Gun partly hidden from the game camera** — `aim_cam` is straight-behind; crosshair/tracer/
   hit-markers carry the shot, but an over-the-shoulder offset would reveal the gun.
4. **Figure limbs are stylized capsules** — reads as a real character, not high-detail.

## Roadmap

Phased so each step is shippable and verifiable. Ideas from `docs/design.md` are woven in. Check
items off as they land; keep this list current.

### Phase 1 — Finish the art integration  ← NEXT
- [x] **Bake trick-pose clips** — Air/Grab/Stumble `.Act` clips baked (kite + skater) and wired
      through a `show.look` state machine. *Removes gap #1.* (Poses could still be deepened.)
- [ ] **Zombie figures** — *handed off:* Raver is making rigged + textured zombie assets by hand
      (not the box primitives, not a `models/zombie.blood` sculpt). Wire them in as `kit.actor`
      when they land. *Removes gap #2.*
- [ ] *(Optional)* **Over-the-shoulder camera offset** so the gun is visible; re-verify aim +
      re-record `win.play`. *Removes gap #3.*

### Phase 2 — Expand the move set
The design's combat-trick synergy assumes a fuller THPS2 set than the current ollie/spin/grab.
Add, each with input + rules + a pose clip + scoring + a popup:
- [ ] **Grind** — snap to rails/ledges, balance meter (L / Triangle).
- [ ] **Manual** — balance on two wheels; becomes the mobile-turret mode (tap up/down).
- [ ] **Flip tricks** — board-rotation flips, directional variations (J / Square).
- [ ] *(Later)* revert, nollie/switch stance, wallride. Charge-to-pop ollie (hold Space).

### Phase 3 — Trick-powered combat (the kinetic economy)
Needs Phase 2 moves. Make tricks fuel the arsenal:
- [ ] Flip trick → radial shotgun blast / bouncing sawblades.
- [ ] Grind → electrified rail (shocks nearby dead) / fire trail behind the board.
- [ ] Manual → fire-rate boost (turret mode).
- [ ] Grab at peak jump height → **bullet-time** (slows enemies/projectiles, precision shots).
- [ ] High-multiplier landing → defensive shockwave blast.

### Phase 4 — Cash + shop economy (roguelike meta)
Extend the current pick-1-of-3 (9-slot `up` pool) into the feedback's shop:
- [ ] **Banked cash:** landed combos convert score × mult → $; bailing shatters the mult and drops
      a fraction as pickups. (Cash = Combo Score ÷ 10.)
- [ ] **Between-wave shop** (skate van / vending): spend cash on upgrades.
- [ ] **Rarity tiers** (Common/Rare/Epic/Pro-Model) + price scaling (Base × 1.25^Level).
- [ ] **Three trees:** Deck & Hardware (stats) / Trick Modifiers (synergies) / Weapons & Gadgets.
      Item pool + costs are tabulated in `docs/design.md`.
- [ ] **Duo synergies** (own two matching items → fuse into a passive). Keep the current 9 upgrades
      as the starting pool.

### Phase 5 — Enemy archetypes + park redesign
- [ ] **Ankle-biters** (swarmers): force ollie-overs / flip-trick shockwave clears.
- [ ] **Laser snipers:** ground-level beams; force grinding over the line or timed ollies.
- [ ] **Shield brutes:** immune to frontal fire; force wallride/spine drop attacks.
- [ ] **Arena flow:** THPS competition-park geometry (bowls, spine transfers, circular rails, central
      funbox) so there's always an escape line.

### Phase 6 — Special meter + endgame
- [ ] Special meter (charged by 720°+ spins etc.) → ultimate (R2/RT).
- [ ] 900° Golden Deck-style screen-clearing payoff; boss fights (precision-weapon weak points).

## How to resume (new session checklist)

1. **Read this file** (`PROJECT.md`) — state, plan, gotchas, session log.
2. **Load skills:** `orc-blood-gamedev`, `blood-lang-dev`.
3. **Orient in code** (`~/skate-horde/game/`): `game.blood` (rules, ~1050 ln — Play struct,
   `begins`, `impl kit.Game`, `play`, `aim_cam`, `fire`, tricks, upgrades), `show.blood` (Stage/pose
   + rider stepping), `runner.blood` (skater draw), `picture.blood` (scene/materials/effects),
   `track.blood` (park layout), `hud.blood` (crosshair/popups), `horde.blood` (zombie draw).
4. **Verify the build:** `orc check --quick` (types, seconds) → `orc check` (full gate + all plays).
5. **Look before claiming done:** `orc see plays/win.play --at 16s --out .orc/x.png`, then inspect
   the picture. **Rendered looks are the quality bar, never scene numbers** ("what fools the eye is
   what the player sees"). Vision models misread blocky figures — use `--from` profile/zoom views.
6. **Pick the next unchecked roadmap item**, do it, verify (`check` + render), then **update the
   Session log below** and commit.

## Key commands

```
node ../orc-blood/cli/orc.mjs check --quick        # types + build only (fast iteration)
node ../orc-blood/cli/orc.mjs check               # full gate: unit tests, sounds, 1s render, plays
node ../orc-blood/cli/orc.mjs see plays/win.play --at 16s --out .orc/x.png
node ../orc-blood/cli/orc.mjs see plays/win.play --at 16s --from X,Y,Z --to X,Y,Z --out .orc/x.png
node ../orc-blood/cli/orc.mjs see PLAY --strip 8 --for 1s --out .orc/strip.png   # filmstrip
node ../orc-blood/cli/orc.mjs play --auto --seed 7 --write plays/win.play        # re-record win
node ../orc-blood/cli/orc.mjs make skater         # bake models/skater.blood -> assets/skater.glb
node ../orc-blood/cli/orc.mjs make skater --draft # fast clay silhouette sheet
node ../orc-blood/cli/orc.mjs publish             # build publish/ (runs full gate + CREDITS check)
```
- `orc see --at Ns` — **`s` suffix = seconds; a bare number = steps.** `--from eyes` = player view.
- Deploy to Pages: orphan `gh-pages` branch push (`git checkout --orphan gh-pages-new; git rm -rqf .;
  cp -r publish/. .; touch .nojekyll; git add -A; git commit; git push -f origin gh-pages-new:gh-pages;
  git checkout main; git branch -D gh-pages-new`). Pages auto-builds in ~30–60 s; verify with
  `gh api repos/GiantPandas/dead-park/pages/builds/latest`.

## Gotchas (hard-won — don't relearn the hard way)

- **Blood syntax:** no `let mut` (locals are mutable until borrowed); no `if let` (use `is .Some(v)`);
  no `use`/`import`; no `usize`/`as`; explicit float widths (`5.0f32.min(...)`); `@derive(Copy)`;
  `mut` at call sites. The `patch` tool is whitespace-exact (4-space indent).
- **Limb IK is `reach(root, tip, place)`** in `engine/kit/reach.blood` — **NOT** `point` (point/look
  are head glances only; a figure "aimed" with `point` keeps limp arms). Use `reach` for both the
  aiming arm and the grab hand; `stop_reach(root)` to release; call `reach` every step.
- **`Actor.nimble = 0`** so the rider snaps to `way` each step (spin rides the board); default 12
  turns gradually and a fast 360 lags. `way = kit.way_of(yaw + spin, 0.0)`.
- **`fn figure` belongs in `impl carve.Shape`**, not `impl carve.Moves`. `sdf_round_box` /
  `sdf_ellipsoid` are origin-centered (subtract the centre). `carve.layers`/`cells` return f32
  directly (no `.value`).
- **`orc publish` refuses** if `CREDITS.md` is missing a credit line for an `assets/*.glb`.
- **gh:** `gh` is authenticated as GiantPandas (keyring token). **No GPU in this container** — live
  WebGPU can't be fully verified here; the user's real browser works. Judge visuals via `orc see`.
- **Quality bar = rendered looks.** Never defend art with render-pipeline numbers.

## Session log

*(Append one entry per work session, newest first: date, what shipped, what's next.)*

### 2027-01-01 — kite is the playable rider + trick poses baked
- **Shipped:** the rider is now **kite** — a guest character imported from BassFighter3d
  (`art/source/kite_jpeg.glb`; textures converted PNG→JPEG with `art/glb_jpeg.py` because the
  engine's Libpng path rejects the raw export), retargeted with `orc move` onto her UE-style
  skeleton (`models/kite.blood`). Baked **Idle / Walk / Air / Grab / Stumble**, then wired in:
  `game.blood` (`kit.actor("kite.glb", 1.8, …)` + `figures()`), `show.blood` (reach joints
  `upperarm_r`/`hand_r`, `upperarm_l`/`hand_l`), `runner.blood` + `picture.blood` (gun + muzzle
  flash on `hand_r`). The sculpted skater stays in the repo as a fallback. Full `orc check`
  passes (4/4 plays).
- **Verified by render:** kite on the board at 5 s — head/hair/red horns intact, right arm extended
  aiming the gun, feet on the deck, textures clean (front + profile close-ups).
- **Publishing:** `CREDITS.md` now credits `assets/kite.glb` to **Raver + the BassSpace crew**
  (all rights reserved — kept closed because the model carries friends' likenesses, and the consent
  covers making games, not open remixing). `orc check` passes and no longer flags the credit, so
  it's publish-ready. The "What is by others" section was corrected too (kite *is* imported).
- **Live:** published — `orc publish` (all checks + the visitor smoke test pass) pushed to
  `gh-pages` (9e1fd21). Playable at <https://giantpandas.github.io/dead-park/>; kite.glb confirmed
  served (200). Source pushed to `main` (3e85626) as well.
- **Zombies:** Raver is making rigged + textured zombie assets by hand — the box primitives and the
  spacechad zombie-mocap idea stay parked until those land; wire them in as `kit.actor` then.
- **Next:** deepen the Air/Grab/Stumble poses if they read weakly in play (the sheet says they're
  a touch shallow); optional over-the-shoulder camera offset; zombie assets when ready.

### 2027-01-01 — skater integration + plan started
- **Shipped:** sculpted skater integrated as a `kit.actor` (stands on the board, raises the gun to
  aim, spins with the board as one unit, reaches to grab; muzzle flash on the hand). Park weathered
  materials live. Full `orc check` passes (4/4 plays). Published — gh-pages `1400f20`, live.
- **Verified by render:** stance/feet on deck, aim + gun mid-combat (16 s, score 1540), spin filmstrip
  (rider+board rotate together).
- **Added:** this plan (`PROJECT.md`) + `docs/design.md` (kinetic-economy design reference from
  Raver's buddy feedback).
- **Next:** Phase 1 — bake the trick-pose clips (Air/Grab/Stumble) so jumps/stumbles stop holding the
  stiff Idle stance, then sculpt the zombie figures.