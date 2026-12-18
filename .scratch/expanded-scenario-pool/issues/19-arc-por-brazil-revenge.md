Status: ready-for-agent
Type: task
Blocked by: 11

# 19 - Add Arc 23: POR 1821 Brazil Revenge (Rt56 exclusive)

## Goal

Implement Arc 23 (`POR_brazil_revenge_scenario`) for Portugal in
`_sandbox-r56` using Rt56's default `r56_portuguese_focus` tree, gated on
`Trial of Allegiance` per ADR-0013 so US blanket guarantees do not protect
`BRA`.

## Reference pattern

Mirror `docs/scenarios/FRA_napoleonic_france_scenario.toml` (single-variant
arc), events, news, dispatcher wiring, and localisation. Follow
`.agents/rules/r56-overlay.md`.

## Spec details

- `id = "brazil_revenge_scenario"`, `number = 23`, `status = "ready"`,
  `aggressor = "POR"`, `key = "brazil_revenge"`
- `has_dlc = ["Trial of Allegiance"]` (required per ADR-0013 so `BRA` is not
  blanket-guaranteed by `USA`)
- `targets = { a = ["BRA"] }`
- `suppress`: communist and non-expansionist forks opposing
  `POR_restore_valiance_to_the_nation` (verify in Rt56 `r56_portugal.txt`)
- `gate`: `hold_ideology = "fascism"`, `hold_max_months = 30`,
  `hold_reason = "no_regime_change"`
- `paths` (verify all IDs in Rt56 `common/national_focus/r56_portugal.txt`):
  - Variant A: `POR_restore_valiance_to_the_nation`,
    `POR_radicalize_salazars_allies`, `POR_march_on_lisbon`,
    `POR_restore_the_empire`, `POR_strengthen_the_colonial_administration`,
    `POR_avenge_our_overseas_losses`, `POR_destabilize_brazil`,
    `POR_avenge_the_1821_disaster`
- `ladder`: `crises_at_month = 16`, `peak_at_month = 32`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_ideology"]`

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation against Rt56 workshop root succeeds with zero errors.
