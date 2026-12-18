Status: ready-for-agent
Type: task
Blocked by: 11

# 14 - Add Arc 18: GER Last Conspiracy / Goerdeler (Rt56)

## Goal

Implement Arc 18 (`GER_last_conspiracy_scenario`) as Germany's second arc in
`_sandbox-r56`, using Rt56's default `R56_TREE` branch
`GER_die_letzte_verschwoerung` (Goerdeler).

## Reference pattern

Mirror `docs/scenarios/GER_nazi_germany_scenario.toml` and verify Arc 1 and
Arc 18 focus boosts/suppresses are scoped per arc id without collision.

## Spec details

- `id = "last_conspiracy_scenario"`, `number = 18`, `status = "ready"`,
  `aggressor = "GER"`, `key = "last_conspiracy"`
- `has_dlc`: none (default `R56_TREE`)
- `targets = { a = ["SOV"], b = ["ITA", "USA"] }`
- `suppress`: Nazi root (`GER_remilitarize_the_rhineland` / Rt56 equivalent;
  verify in Rt56 `common/national_focus/germany.txt`)
- `gate`: `hold_ideology = "neutrality"`, `hold_max_months = 30`,
  `hold_reason = "no_regime_change"`, `civil_war_max_months = 18`
- `paths` (verify all IDs in Rt56 `common/national_focus/germany.txt`):
  - Shared: `GER_die_letzte_verschwoerung`,
    `GER_found_the_german_interim_government`,
    `GER_found_the_new_german_state`
  - Variant A tail: `GER_vanquish_the_eastern_threat` (SOV)
  - Variant B tail: `GER_clear_the_facist_lair` (ITA),
    `GER_blitzkrieg_across_the_pacific` (USA)
- `ladder`: `crises_at_month = 16`, `peak_at_month = 32`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_ideology"]`

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation against Rt56 workshop root succeeds with zero errors.
- Arc 1 and Arc 18 boosts/suppresses do not collide.
