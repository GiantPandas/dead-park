# Dead Park — Design Reference (kinetic economy)

Source: playtest feedback from Raver's buddy (2027-01-01), organised for reference.
This is the design north star. `PROJECT.md` phases it into a buildable roadmap.

## The core loop: kinetic economy

Merging THPS2's deterministic trick-combo physics with a roguelike horde shooter creates a
"kinetic economy": **survival depends on staying mobile, while weapon power and currency come
from how stylishly you risk bailing mid-combat.** Stop moving to shoot safely and you die;
keep carving and tricking and you arm yourself and bank cash.

Three pillars:
1. **Momentum = defense.** Auto-acceleration keeps you weaving through the swarm. Braking makes
   you a sitting duck, forcing reverts / wallrides / quarter-pipes to turn fast.
2. **Tricks power the arsenal.** Stylised risk converts into combat power (see below).
3. **Risk-reward economy.** Unbanked combo points live in a glowing multiplier HUD. Landing clean
   converts score × multiplier into cash for the shop. Bailing shatters the multiplier and drops
   only a fraction as loose pickups.

## Controls

### Keyboard / mouse (current build)
- **WASD / Arrows** — steer on the ground, spin in the air, lean into ramps, brake/manual balance.
- **Space** — ollie (hold to crouch/charge, release to pop — *charge-to-pop is a planned addition*).
- **Mouse** — aim (over-the-shoulder). **Click / J** — fire.
- **E** — grab. **A/D in air** — spin. **1/2/3** — upgrade pick. **R** — restart.

### Proposed additions (from feedback)
- **Hold Space to charge pop, release at the lip for air launch** (currently a flat tap-ollie).
- **J / Numpad4** flip trick · **K / Numpad6** grab trick · **L / Numpad8** grind.
- **Q/E or Numpad7/9** fast air spin.
- **Auto-target cone** (Vampire Survivors / Brotato style): weapons auto-fire at enemies in a
  radius so hands stay on trick combos. **Mouse override** aims a high-damage precision weapon for
  bosses / explosive barrels mid-air. (The build already has hot-aim + an auto player — extend it.)

### Controller (DualShock / Xbox standard) — for a later gamepad pass
| Input | Action |
|---|---|
| Left stick / D-Pad | Steer / lean / balance (D-Pad = crisp digital trick diagonals & manual taps) |
| Right stick | 360° free aim (overrides auto-aim for precision weapons) |
| X / A (bottom) | Crouch / ollie (hold to build pop) |
| Square / X (left) | Flip trick (8 directional variations) |
| Circle / B (right) | Grab trick (hold + direction to tweak; aerial bullet-time) |
| Triangle / Y (top) | Grind / wallride (snap to rails/edges) |
| L1 / LB · R1 / RB | Spin left · spin right (L1+R1 on landing = revert) |
| L2 / LT | Nollie / switch stance |
| R2 / RT | Fire special / heavy weapon (spends Special meter) |

## Trick-powered combat (the synergy that makes it fun)

| Trick | Combat effect (planned) |
|---|---|
| Flip tricks | Radial shotgun blast / ricocheting sawblades on board rotation |
| Grinding rails | Electric railgun beam charge, or a fire trail behind the board (park geometry becomes defensive perimeter) |
| Manuals | Mobile turret mode — extending a manual across flat ground boosts fire rate while testing balance under fire |
| Air time & spins | Slight slow-mo; holding a **Grab at peak jump height** = "Bullet-Time Grab" for precision shots |
| High-mult landing | Defensive blast (shockwave revert) |

## Risk-reward economy (banking)

- Unbanked combo points sit in a glowing multiplier HUD at the bottom.
- **Landing clean** converts Base Score × Multiplier → Cash/XP for the between-level shop.
- **Bailing** (bad landing, or a direct hit mid-trick) shatters the active multiplier; you keep only
  a fraction of base points as loose ground pickups.
- Cash formula (feedback): **Combo Score ÷ 10 = $**. Prices scale **Base × 1.25^Level**.

## Between-level shop & upgrade trees

Spend banked cash at a skate-shop van / vending machine between waves. Three trees, four rarity
tiers (Common white / Rare blue / Epic purple / Pro-Model gold).

### A. Deck & Hardware (core physics & survival)
| Item | Rarity | Base | Effect |
|---|---|---|---|
| ABEC-9 Ceramic Bearings | Common | $150 | +15% top speed, +20% crouch accel |
| Hollow Titanium Trucks | Common | $175 | +20% ollie height, +25% air spin speed |
| Laser-Cut Grip Tape | Common | $150 | +25% grind & manual balance sweet-spot width |
| Shock-Absorbing Risers | Rare | $300 | Massive drops deal AoE shockwave instead of bailing on steep angles |
| Waxed Curb Block | Rare | $275 | +35% grind speed; grinding restores +2 HP/s |
| Carbon-Fiber Deck | Epic | $500 | Flip tricks 30% faster (double/triple flips on low hops) |
| Magnetized Baseplates | Epic | $450 | Doubles grind snap radius; pulls nearby XP/health drops |

### B. Trick-Triggered Weapons (active combat)
| Item | Rarity | Base | Trigger & effect |
|---|---|---|---|
| Sawblade Kickflip | Common | $200 | Every flip trick launches 3 bouncing sawblades |
| Tesla Grind Coils | Common | $225 | Grinding electrifies the rail, shocking enemies within 4 m |
| Napalm Tail-Block | Rare | $325 | Manuals leave a burning trail that ignites chasers |
| Bullet-Time Nosegrab | Rare | $350 | Holding any grab slows enemy projectiles 60%, +40% crit |
| Orbital Shuvit | Epic | $525 | Pop shuvit spawns 2 orbiting laser drones for 8 s |
| Spine-Transfer Mortar | Epic | $550 | Spine transfer / acid drop calls an artillery strike on the landing zone |

### C. Passive Arsenal & Utility (auto-fire & economy)
| Item | Rarity | Base | Effect |
|---|---|---|---|
| Under-Deck Sawed-Off | Common | $180 | Auto-fires short-range buckshot forward every 1.2 s |
| Sponsor Sticker Pack | Common | $200 | +25% cash from landed combos; +1 shop reroll per wave |
| Bail-Out Airbag | Rare | $300 | Prevents 1 bail/wave (keeps 50% of combo multiplier on impact) |
| Combo-Meter Overdrive | Epic | $500 | Every 5× milestone: +10% global fire rate until you land or bail |
| 900° Golden Deck | Pro-Model | $900 | 720°+ spin in one jump = screen-clearing shockwave + fills Special meter |

### Duo synergies (own two matching items → fuse into a passive)
- **High-Voltage Railgun** (Tesla Grind Coils + Magnetized Baseplates): while grinding, fire a continuous piercing lightning beam toward right-stick aim.
- **Chainsaw Blender** (Sawblade Kickflip + Carbon-Fiber Deck): double/triple flips spawn +6 giant orbiting sawblades for 3 s.
- **Ring of Fire** (Napalm Tail-Block + Shock-Absorbing Risers): landing a 10×+ combo detonates all active fire trails.
- **Untouchable Air** (Bullet-Time Nosegrab + Hollow Titanium Trucks): invulnerable to ranged projectiles while holding a grab above 3 m.
- **Corporate Sellout** (Sponsor Sticker Pack + Combo-Meter Overdrive): +1% weapon damage per $100 unspent.

## Enemy archetypes that force skate mechanics

- **Ankle-Biters (swarmers):** slow melee; force ollie-overs or flip-trick shockwave clears.
- **Lasers / Snipers:** project ground-level laser beams across the park; force grinding over their
  line of fire or timed ollies.
- **Shield Brutes:** armored, immune to frontal gunfire; force wallrides / spine transfers to drop
  attacks from above.

(Current build's SHAM/RUNNER/BRUTE map loosely onto these; the plan deepens them into mechanics,
not just hp/speed dashes.)

## Arena flow

Levels designed like THPS Competition Parks — bowls, spine transfers, circular rails, central
funboxes — never flat empty fields, so there's always a line to escape crowds and chain manuals.
(Current build: a flat municipal park with QP/bank/snake/stair/bench/ledge; Phase 5 adds flow.)