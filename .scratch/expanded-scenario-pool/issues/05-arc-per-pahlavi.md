Status: ready-for-agent
Type: task
Blocked by: 01

# 05 - Add Arc 11: PER Pahlavi Imperial Expansion (Rt56)

## Goal

Implement Arc 11 (`PER_pahlavi_imperium_scenario`) for Persia/Iran in
`_sandbox-r56` using the GoE `persian_focus_tree` (same IDs as vanilla).

## Reference pattern

Mirror `docs/scenarios/GER_nazi_germany_scenario.toml`, events, news,
dispatcher wiring, and localisation. Follow `.agents/rules/r56-overlay.md`.

## Spec details

- `id = "pahlavi_imperium_scenario"`, `number = 11`, `status = "ready"`,
  `aggressor = "PER"`, `key = "pahlavi_imperium"`
- `has_dlc = ["Graveyard of Empires"]` (verify exact DLC string in Rt56
  `common/national_focus/persia.txt`)
- `targets = { a = ["AFG"], b = ["AFG", "IRQ"] }`
- `paths`: `PER_the_pahlavi_imperium`, `PER_legacy_of_greatness`,
  `PER_assessing_the_opposition`, `PER_imperial_expansionism`,
  `PER_tehran_moscow_pact`, `PER_demand_afghan_territory`,
  `PER_war_plan_darius`, `PER_usurp_afghanistan` (A) /
  `PER_demand_iraqi_territory`, `PER_war_plan_cambyses`,
  `PER_path_through_iraq` (B)
- `ladder`: `crises_at_month = 16`, `peak_at_month = 28`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_ideology"]`

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation against Rt56 workshop root succeeds with zero errors.
