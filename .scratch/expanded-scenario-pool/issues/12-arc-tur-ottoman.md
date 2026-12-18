Status: ready-for-agent
Type: task
Blocked by: 11

# 12 - Add Arc 16: TUR Ottoman Restoration (Rt56)

## Goal

Implement Arc 16 (`TUR_ottoman_restoration_scenario`) for Turkey in
`_sandbox-r56` using Rt56's BfB `turkish_focus` tree (dropping the 4 vanilla
IDs absent in Rt56).

## Reference pattern

Mirror `docs/scenarios/GER_nazi_germany_scenario.toml`, events, news,
dispatcher wiring, and localisation. Follow `.agents/rules/r56-overlay.md`.

## Spec details

- `id = "ottoman_restoration_scenario"`, `number = 16`, `status = "ready"`,
  `aggressor = "TUR"`, `key = "ottoman_restoration"`
- `has_dlc = ["Battle for the Bosporus"]`
- `targets = { a = ["GRE", "IRQ"], b = ["GRE", "YUG"] }`
- `paths`: verify exact Ottoman IDs in Rt56 `common/national_focus/turkey.txt`
  (`TUR_purge_the_kemalists`, `TUR_pivot_to_the_past`,
  `TUR_restore_the_divan`, `TUR_return_of_the_sultan`,
  `TUR_reclaim_macedonia`, plus valid IRQ/YUG leaf; do NOT use missing
  `TUR_press_the_austro_hungarian_claim` or `TUR_support_the_golden_square`)
- `ladder`: `crises_at_month = 18`, `peak_at_month = 34`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_ideology"]`

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation against Rt56 workshop root succeeds with zero errors.
