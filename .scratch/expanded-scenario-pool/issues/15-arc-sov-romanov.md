Status: ready-for-agent
Type: task
Blocked by: 11

# 15 - Add Arc 19: SOV Romanov Restoration (Rt56)

## Goal

Implement Arc 19 (`SOV_romanov_russia_scenario`) as the Soviet Union's second
arc in `_sandbox-r56` (all 14 NSB IDs are portable in Rt56 `soviet.txt`).

## Reference pattern

Mirror `docs/scenarios/SOV_soviet_west_scenario.toml` and verify Arc 4 and
Arc 19 boosts/suppresses do not collide.

## Spec details

- `id = "romanov_russia_scenario"`, `number = 19`, `status = "ready"`,
  `aggressor = "SOV"`, `key = "romanov_russia"`
- `has_dlc = ["No Step Back"]`
- `targets`: verify exact wargoal targets of
  `SOV_restore_the_old_eastern_empire` and `SOV_an_empire_in_the_pacific` in
  Rt56 `soviet.txt`
- `suppress = ["SOV_the_path_of_marxism_leninism", "SOV_the_left_opposition", "SOV_the_right_opposition"]`
- `gate`: `hold_ideology = "neutrality"`, `hold_max_months = 36`,
  `hold_reason = "no_regime_change"`, `civil_war_max_months = 24`
- `paths`: `SOV_beaten_but_not_defeated`, `SOV_unification_of_the_exiles`,
  `SOV_the_true_tsars`, `SOV_embrace_the_black_hundreds`,
  `SOV_reconvene_the_zemsky_sobor`, `SOV_romanov_reconstruction`,
  `SOV_restore_the_old_eastern_empire` / `SOV_an_empire_in_the_pacific`
- `ladder`: `crises_at_month = 16`, `peak_at_month = 32`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_ideology"]`

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation against Rt56 workshop root succeeds with zero errors.
