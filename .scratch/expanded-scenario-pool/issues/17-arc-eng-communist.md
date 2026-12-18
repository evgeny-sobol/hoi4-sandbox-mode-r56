Status: ready-for-agent
Type: task
Blocked by: 11

# 17 - Add Arc 21: ENG Communist Britain (Rt56)

## Goal

Implement Arc 21 (`ENG_communist_britain_scenario`) as the United Kingdom's
second arc in `_sandbox-r56` (all 10 MtG IDs are portable in Rt56 `uk.txt`).

## Reference pattern

Mirror `docs/scenarios/ENG_monarchical_great_britain_scenario.toml` and
verify Arc 6 and Arc 21 boosts/suppresses do not collide.

## Spec details

- `id = "communist_britain_scenario"`, `number = 21`, `status = "ready"`,
  `aggressor = "ENG"`, `key = "communist_britain"`
- `has_dlc = ["Man the Guns"]`
- `targets = { a = ["GER"], b = ["USA"] }`
- `suppress = ["ENG_the_kings_party", "ENG_organize_the_blackshirts", "ENG_steady_as_she_goes"]`
- `gate`: `hold_ideology = "communism"`, `hold_max_months = 30`,
  `hold_reason = "no_regime_change"`
- `paths`: `ENG_a_change_in_course`, `ENG_concessions_to_the_trade_unions`,
  `ENG_the_fate_of_the_royal_family`, `ENG_eliminate_the_upper_class`,
  `ENG_for_the_good_of_the_revolution`, `ENG_follow_moscow`,
  `ENG_liberate_the_home_of_marx` (A) / `ENG_crush_the_dream` (B)
- `ladder`: `crises_at_month = 14`, `peak_at_month = 28`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_ideology"]`

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation against Rt56 workshop root succeeds with zero errors.
