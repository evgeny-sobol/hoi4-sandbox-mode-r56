Status: ready-for-agent
Type: task
Blocked by: 01

# 06 - Add Arc 12: USA Communist Anti-Imperialism (Rt56)

## Goal

Implement Arc 12 (`USA_communist_america_scenario`) for the United States in
`_sandbox-r56` (all 7 vanilla IDs are present in Rt56 `usa_focus`), leaving
the parked Fascist USA draft untouched.

## Reference pattern

Mirror `docs/scenarios/GER_nazi_germany_scenario.toml`, events, news,
dispatcher wiring, and localisation. Follow `.agents/rules/r56-overlay.md`.

## Spec details

- `id = "communist_america_scenario"`, `number = 12`, `status = "ready"`,
  `aggressor = "USA"`, `key = "communist_america"`
- `has_dlc`: verify if `Man the Guns` is required in Rt56 `usa.txt`
- `targets = { a = ["ENG", "FRA"], b = ["JAP", "GER"] }`
- `suppress = ["USA_reestablish_the_gold_standard"]`
- `paths`: `USA_continue_the_new_deal`, `USA_wpa`,
  `USA_agricultural_adjustment_act`, `USA_suspend_the_presecution`,
  `USA_reach_out_to_the_ware_group`, `USA_end_monarchism`,
  `USA_shatter_the_empires`
- `ladder`: `crises_at_month = 16`, `peak_at_month = 32`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_ideology"]`

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation against Rt56 workshop root succeeds with zero errors.
- `USA_fascist_america_scenario.toml` remains parked and unmodified.
