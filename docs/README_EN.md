# Ruins Legacy Collection — 2.0.38 RC3

Release candidate for VCMI 1.8. Not yet an approved public release.

## Install and select an edition

1. Back up your existing `ruins-town` folder and saves. Disable standalone `ruins-092` and `ruins-town-var`.
2. Move the old mod folder out of the active Mods directory, keeping the backup separately. Extract the archive so that `ruins-town/mod.json` is directly inside your Mods directory. Do not overlay the new files onto the old installation: some resources have been renamed and obsolete Stack Experience submods removed.
3. Enable Ruins in the VCMI launcher. Modern is the default. Optionally select one historical submod; never select multiple historical editions together.
4. Choose all submods before starting a new game. Do not change editions, stack experience or compatibility modules during an existing campaign or map. Old standalone saves are not guaranteed compatible.

| Edition | Source version | Selection |
|---|---|---|
| Modern | 2.0.37 | Default, no historical submod |
| Original | 0.92.2 | Original 0.92 |
| Classic | 1.2.5 | Classic 1.2.5 |
| Variation | 1.0.1 | Variation 1.0.1 |

Legacy View is a Modern add-on, restoring a historical town screen and some adventure-map graphics, as well as the historical Veteran Tracker commander for both classes. It is not a fifth independent edition. Monument and Jail remain separate buildings in both Modern views.

## Optional mechanics and HotA

- Stack Experience: built-in, edition-specific tables for Modern and Variation; no separate Ruins submod is needed. The engine Stack Experience module must be active. Original and Classic have no dedicated tables. Do not change it mid-game.
- Additional bonuses icons: independent graphical option for all editions. Hidden edition-specific connectors apply matching icons; Modern and Variation retain the existing SE icon.
- HotA is optional. Connectors depend on the appropriate HotA submods. The engine may automatically enable compatible connectors; check the active preset in the launcher.
- Interference changes Woden from Resistance to Interference; Game Balance – Heroes changes selected creature specialties in Modern and Variation. Myra's HP specialty description requires active HotA First Aid, and the bonus requires an actual First Aid Tent.
- Highlands: the Modern connector lets Hermit's Shack upgrade an existing Evasion skill from Basic to Advanced or Advanced to Expert, never grant it from scratch.

## Selected Modern mechanics

- Guerilla: six mines per battle side, not per stack. Rank-10 Huntsmen resist the mine trigger with SE tables active.
- Spell damage reduction is not immunity to spell effects. Orb of Vulnerability does not remove spell damage reduction.
- Monument: 500 gold and 5 ore, requires Town Hall; +1 Knowledge once per hero per Monument.
- Jail: +1 Defense for a stationed hero; prevents the attacker from retreating or surrendering when a hero defends the town from within. Against a hero-less garrison the engine still allows the attacker to retreat.
- Wickerman: +5,000 gold/day, +50% growth; +20% HP for team-owned Ruins creatures and Expert Sacrifice for allied Ruins heroes. Variation retains its separate owner-only +25% HP bonus.

Consult the in-game creature encyclopedia for edition-specific abilities. Creatures sharing names between editions do not necessarily share mechanics.

## RC1 baseline acceptance and RC3 status

RC2 integrated Stack Experience; RC3 makes Additional bonuses icons independent and restricts its ordinary patches to icons. Engine regression for RC2/RC3 is still pending. RC1 headless tests passed on VCMI 1.8.0.964577d (pin `964577d2965ee50ed26e06db5bb209c670377d3d`). HotA was tested using the December 7, 2026 configuration snapshot. Commercial base-game media and the graphical client were unavailable in the test environment. Client acceptance remains mandatory: see `VISUAL_QA.md`. Include engine version, enabled mods, edition, log and reproduction steps in bug reports.

Credits are retained in the source manifests and descriptions. The original contribution README is preserved. Commercial base-game resources are not included.
