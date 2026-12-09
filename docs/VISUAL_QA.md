# RC3 – checklista odbioru / client acceptance checklist

Use VCMI 1.8 and installed Heroes III data. Test new maps, not an existing save. Record engine build, edition, preset, screenshots and log. Mark each item separately for Modern, Legacy View, Original, Classic and Variation where applicable.

| Check / Kontrola | Expected / Oczekiwane |
|---|---|
| Fresh launcher / świeży launcher | Modern default; historical editions OFF; only one historical variant active at a time |
| Town screen / ekran miasta | Correct background, layered buildings, player-color flags, no misplaced sprites or missing textures |
| Hall / ratusz | Construction icons aligned; Modern and Legacy View separate Monument and Jail, no placeholder icon for Monument |
| Monument | 500 gold + 5 ore; requires Town Hall; clickable icon and structure; +1 Knowledge only once per hero per Monument |
| Jail | Distinct visible building; +1 Defense in town; actual siege UI prevents retreat and surrender with defending hero; field battle after siege unaffected |
| Historical masks / maski | Click target building, not adjacent building/background. Check upgraded forest dwelling, Original upgraded T5 horde and T7; differing dimensions intentionally retained |
| Adventure dwellings / siedliska | Visit each of seven dwellings; Original both accessible entrances; Legacy View T4–T7 right-side entrance |
| Creatures / jednostki | Recruit and inspect creatures; battle movement, attacks, retaliation, death, projectiles, spell icons and sounds; verify alternative T5 where available |
| Palette / paleta | Converted portraits, town graphics and masks display correctly; test at least two player colors and transparency |
| Siege / oblężenie | Walls, towers, gate, moat, Wall Crasher where present; no missing images |
| Optional content / submody | Modern/Variation SE ON/OFF in separate new games; Woden/Myra with matching HotA modules; check encyclopedia and tooltips |
| Save / zapis | Save/reload matching preset; mismatched preset rejected; no promise of legacy standalone migration |
| RMG / losowa mapa | Generate several 36×36 and 72×72 maps, note seed and template if `RoadPlacer::connectRoads()` crashes |

Do not mark client checks as PASS based on offline images or headless validation. A reproducible graphical issue or crash is a release blocker until triaged. Known limitation: Jail cannot prevent retreat against a hero-less garrison under native retreat rules.

- [ ] Additional bonuses icons remains enabled when switching editions in Launcher; check matching icons and unchanged roster with icons on/off in each edition.
