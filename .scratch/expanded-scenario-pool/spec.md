# Expanded Scenario Pool (`_sandbox-r56`, Road to 56)

Status: planned
Scope: Road to 56 (`_sandbox-r56`, compiling against Rt56 workshop root)

## Decisions

- **Engine prerequisites**: Shared in `sandbox-mod-core` (`has_dlc` in Wave 1,
  `gate.civil_war_max_months` in Wave 2); `_sandbox-r56` syncs `core/`.
- **Tree policy**: Every arc targets Rt56's default focus tree selection
  (see ADR-0013).
- **Latin America / ToA**: `COL`, `BRA`, and `POR` (targeting `BRA`) require
  `has_dlc = ["Trial of Allegiance"]` so US blanket guarantees are absent.
- **Pool**: 16 new arcs (12 parity with `_sandbox` + 4 Rt56 exclusives:
  `COL`, `SAU`, `YUG`, `POR`). Arc numbers start at 8 (7 remains unused).

## Wave 1: 8 clean arcs (no civil war, after `core/` `has_dlc` sync)

| #  | Tag | Arc concept                       | Tree / remap         | DLC requirement          | Candidate target variants          |
|----|-----|-----------------------------------|----------------------|--------------------------|------------------------------------|
| 8  | POL | Sanation / Third Europe           | Rt56 remap (2 IDs)   | none (DLC-free)          | A: `LIT`; B: `LIT, LAT, EST`       |
| 9  | ROM | Greater Romania / Balkan Entente  | Rt56 `romanian_focus`| none (DLC-free)          | A: `BUL`; B: `BUL, HUN`            |
| 10 | HUN | Habsburg Restoration (`wuw`)      | `wuw_hungarian_focus`| Gotterdammerung          | A: `AUS`; B: `AUS, CZE`            |
| 11 | PER | Pahlavi Imperial Expansion        | GoE `persia.txt`     | Graveyard of Empires     | A: `AFG`; B: `AFG, IRQ`            |
| 12 | USA | Communist Anti-Imperialism        | Portable `usa_focus` | Man the Guns (verify)    | A: `ENG, FRA`; B: `JAP, GER`       |
| 13 | CHI | KMT China Expansion (`KMT_*`)     | Rt56 default         | none (DLC-free)          | A: `PRC, XIC`; B: `MAN, PRC`       |
| 14 | COL | Gran Colombia Restoration         | Rt56 exclusive       | Trial of Allegiance      | A: `PAN, ECU`; B: `VEN, PRU`       |
| 15 | YUG | Greater Yugoslavia                | Rt56 exclusive       | none (DLC-free)          | A: `BUL`; B: `BUL, ALB`            |

## Wave 2: 8 civil-war / deep / regime-flip arcs (after `core/` `civil_war_max_months` sync)

| #  | Tag | Arc concept                       | Tree / remap         | DLC requirement          | Candidate target variants          |
|----|-----|-----------------------------------|----------------------|--------------------------|------------------------------------|
| 16 | TUR | Ottoman Restoration               | Rt56 partial remap   | Battle for the Bosporus  | A: `GRE, IRQ`; B: `GRE, YUG`       |
| 17 | BRA | Estado Novo / South America       | Portable `brazil.txt`| Trial of Allegiance      | A: `BOL, URG`; B: `BOL, CHL`       |
| 18 | GER | Last Conspiracy (Goerdeler)       | Rt56 default (CW)    | none (R56 default)       | A: `SOV`; B: `ITA, USA`            |
| 19 | SOV | Romanov Restoration (Tsar)        | Portable `soviet.txt`| No Step Back             | Eastern / Pacific empire targets   |
| 20 | FRA | Communist World Revolution        | Rt56 `french_focus`  | none (R56 default)       | A: `ENG, GER`; B: `SPR, ITA`       |
| 21 | ENG | Communist Britain                 | Portable `uk.txt`    | Man the Guns             | A: `GER`; B: `USA`                 |
| 22 | SAU | Arabian Expansion                 | Rt56 exclusive       | none (DLC-free)          | A: `YEM, OMA`; B: `IRQ, PER`       |
| 23 | POR | 1821 Brazil Revenge               | Rt56 exclusive       | Trial of Allegiance      | A: `BRA`                           |
