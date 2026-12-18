Status: ready-for-agent
Type: task
Blocked by: 11

# 13 - Add Arc 17: BRA Estado Novo / South America (Rt56)

## Goal

Implement Arc 17 (`BRA_estado_novo_scenario`) for Brazil in `_sandbox-r56`
using Rt56's ToA `brazil.txt` tree (all 17 vanilla IDs portable).

## Reference pattern

Mirror `docs/scenarios/GER_nazi_germany_scenario.toml`, events, news,
dispatcher wiring, and localisation. Follow `.agents/rules/r56-overlay.md`.

## Spec details

- `id = "estado_novo_scenario"`, `number = 17`, `status = "ready"`,
  `aggressor = "BRA"`, `key = "estado_novo"`
- `has_dlc = ["Trial of Allegiance"]`
- `targets = { a = ["BOL", "URG"], b = ["BOL", "CHL"] }`
- `suppress = ["BRA_cooperation_in_the_americas", "BRA_ban_political_parties"]`
- `gate`: `hold_ideology = "neutrality"`, `hold_max_months = 30`,
  `hold_reason = "no_regime_change"`
- `paths`: `BRA_tribunal_de_seguranca_nacional`,
  `BRA_ensure_continued_military_support`, `BRA_estado_novo`,
  `BRA_the_polaca`, `BRA_domination_of_the_americas`, `BRA_attack_bolivia`
  (A) / `BRA_attack_chile` (B)
- `ladder`: `crises_at_month = 14`, `peak_at_month = 28`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_continent"]`

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation against Rt56 workshop root succeeds with zero errors.
