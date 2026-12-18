Status: ready-for-agent
Type: task
Blocked by: 01

# 07 - Add Arc 13: CHI KMT China Expansion (`KMT_*`, Rt56)

## Goal

Implement Arc 13 (`CHI_kmt_china_scenario`) for Nationalist China in
`_sandbox-r56` using Rt56's default DLC-free `china_nationalist_focus`
(`KMT_*`) tree.

## Reference pattern

Mirror `docs/scenarios/GER_nazi_germany_scenario.toml`, events, news,
dispatcher wiring, and localisation. Follow `.agents/rules/r56-overlay.md`.

## Spec details

- `id = "kmt_china_scenario"`, `number = 13`, `status = "ready"`,
  `aggressor = "CHI"`, `key = "kmt_china"`
- `has_dlc`: none (Rt56 `china_nationalist_focus` is DLC-free default)
- `targets = { a = ["PRC", "XIC"], b = ["MAN", "PRC"] }` (verify XIC
  adjacency in Rt56 1936 map; if not adjacent, use `a = ["PRC"]`)
- `suppress = ["KMT_the_foreign_imminent_threat"]`
- `paths` (verify all IDs in Rt56 `common/national_focus/china_nationalist.txt`):
  - Shared: `KMT_nationalism`, `KMT_the_true_enemy`
  - Variant A tail: `KMT_disband_the_bandit_suppression_headquarters`,
    `KMT_march_into_the_communist_basin`
  - Variant B tail: `KMT_military_planning_corps`, `KMT_retake_manchuria`,
    `KMT_prepare_for_the_civil_war`,
    `KMT_end_the_red_menace_once_and_for_all`
- `ladder`: `crises_at_month = 12`, `peak_at_month = 24`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_continent"]`

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation against Rt56 workshop root succeeds with zero errors.
