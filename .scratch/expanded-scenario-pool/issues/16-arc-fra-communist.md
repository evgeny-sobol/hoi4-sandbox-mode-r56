Status: ready-for-agent
Type: task
Blocked by: 11

# 16 - Add Arc 20: FRA Communist World Revolution (Rt56)

## Goal

Implement Arc 20 (`FRA_communist_france_scenario`) as France's second arc in
`_sandbox-r56`, remapped to Rt56's reworked `french_focus` tree.

## Reference pattern

Mirror `docs/scenarios/FRA_napoleonic_france_scenario.toml` and verify Arc 5
and Arc 20 boosts/suppresses do not collide.

## Spec details

- `id = "communist_france_scenario"`, `number = 20`, `status = "ready"`,
  `aggressor = "FRA"`, `key = "communist_france"`
- `has_dlc`: none (Rt56 `french_focus` is DLC-free default)
- `targets = { a = ["ENG", "GER"], b = ["SPR", "ITA"] }`
- `suppress`: rival monarchist/conservative roots (`FRA_action_francaise`,
  etc.; verify in Rt56 `common/national_focus/france.txt`)
- `gate`: `hold_ideology = "communism"`, `hold_max_months = 30`,
  `hold_reason = "no_regime_change"`, `civil_war_max_months = 18`
- `paths` (verify all IDs in Rt56 `common/national_focus/france.txt`):
  - Shared: `FRA_radicalize_front`, `FRA_work_with_the_cgt`,
    `FRA_ideological_indoctrination`, `FRA_commune_proclamation`,
    `FRA_collectivisation`, `FRA_humanite_unie`
  - Variant A tail: `FRA_strike_empire`, `FRA_fascist_threat`
  - Variant B tail: `FRA_help_the_spanish_republicans`, `FRA_fascist_threat`
- `ladder`: `crises_at_month = 14`, `peak_at_month = 28`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_ideology"]`

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation against Rt56 workshop root succeeds with zero errors.
