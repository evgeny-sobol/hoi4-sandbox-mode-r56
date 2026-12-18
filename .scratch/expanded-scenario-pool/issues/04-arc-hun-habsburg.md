Status: ready-for-agent
Type: task
Blocked by: 01

# 04 - Add Arc 10: HUN Habsburg Restoration (`wuw_HUN_*`, Rt56)

## Goal

Implement Arc 10 (`HUN_habsburg_restoration_scenario`) for Hungary in
`_sandbox-r56` using Rt56's default Gotterdammerung `wuw_hungarian_focus`
tree.

## Reference pattern

Mirror `docs/scenarios/GER_nazi_germany_scenario.toml`, events, news,
dispatcher wiring, and localisation. Follow `.agents/rules/r56-overlay.md`.

## Spec details

- `id = "habsburg_restoration_scenario"`, `number = 10`, `status = "ready"`,
  `aggressor = "HUN"`, `key = "habsburg_restoration"`
- `has_dlc`: exact Gotterdammerung DLC string (verify in Rt56
  `common/national_focus/hungary_wuw.txt`)
- `targets = { a = ["AUS"], b = ["AUS", "CZE"] }`
- `suppress`: rival regency/fascist forks opposing Habsburg path (verify in
  Rt56 `hungary_wuw.txt`)
- `paths` (verify all IDs in Rt56 `common/national_focus/hungary_wuw.txt`):
  - Shared: `wuw_HUN_subvert_gombos_troops`, `wuw_HUN_crack_down_on_radicals`,
    `wuw_HUN_reach_out_to_candidates`, `wuw_HUN_reinstate_the_pragmatic_sanction`,
    `wuw_HUN_invite_otto_to_the_throne`,
    `wuw_HUN_the_lands_of_the_crown_of_saint_stephen`,
    `wuw_HUN_demand_austrian_restoration`
  - Variant B tail: `wuw_HUN_protect_czechoslovakia`
- `ladder`: `crises_at_month = 16`, `peak_at_month = 32`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_continent"]`

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation against Rt56 workshop root succeeds with zero errors.
