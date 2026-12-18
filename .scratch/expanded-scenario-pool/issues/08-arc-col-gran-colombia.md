Status: ready-for-agent
Type: task
Blocked by: 01

# 08 - Add Arc 14: COL Gran Colombia Restoration (Rt56 exclusive)

## Goal

Implement Arc 14 (`COL_gran_colombia_scenario`) for Colombia in `_sandbox-r56`
using Rt56's native `colombian_focus` tree, gated on `Trial of Allegiance`
per ADR-0013 so US blanket guarantees are absent.

## Reference pattern

Mirror `docs/scenarios/GER_nazi_germany_scenario.toml`, events, news,
dispatcher wiring, and localisation. Follow `.agents/rules/r56-overlay.md`.

## Spec details

- `id = "gran_colombia_scenario"`, `number = 14`, `status = "ready"`,
  `aggressor = "COL"`, `key = "gran_colombia"`
- `has_dlc = ["Trial of Allegiance"]` (required per ADR-0013 to disable US
  blanket guarantees on Latin America)
- `targets = { a = ["PAN", "ECU"], b = ["VEN", "PRU"] }`
- `suppress`: democratic/internationalism forks opposing
  `COL_nationalism_focus` (verify in Rt56 `common/national_focus/colombia.txt`)
- `paths` (verify all IDs in Rt56 `common/national_focus/colombia.txt`):
  - Shared: `COL_political_effort`, `COL_collectivist_ethos`,
    `COL_nationalism_focus`, `COL_gran_colombia`
  - Variant B tail: `COL_hermano_bolivariano`, `COL_war_with_andeans`
- `ladder`: `crises_at_month = 12`, `peak_at_month = 24`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_continent"]`

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation against Rt56 workshop root succeeds with zero errors.
