Status: ready-for-agent
Type: task
Blocked by: 01

# 03 - Add Arc 9: ROM Greater Romania / Balkan Entente (Rt56)

## Goal

Implement Arc 9 (`ROM_balkan_dominance_scenario`) for Romania in
`_sandbox-r56` using Rt56's reworked `romanian_focus` royal dictatorship path.

## Reference pattern

Mirror `docs/scenarios/GER_nazi_germany_scenario.toml`, events, news,
dispatcher wiring, and localisation. Follow `.agents/rules/r56-overlay.md`.

## Spec details

- `id = "balkan_dominance_scenario"`, `number = 9`, `status = "ready"`,
  `aggressor = "ROM"`, `key = "balkan_dominance"`
- `has_dlc`: none (Rt56 `romanian_focus` is DLC-free)
- `targets = { a = ["BUL"], b = ["BUL", "HUN"] }`
- `suppress = ["ROM_clamp_down_on_extremism", "ROM_exile_or_execution"]`
  (avoid civil war; verify exact IDs in Rt56 `romania.txt`)
- `paths` (verify all IDs in Rt56 `common/national_focus/romania.txt`):
  - Shared: `ROM_a_flawed_democracy`, `ROM_tatarescus_regime`,
    `ROM_the_general_election_r56`, `ROM_dissolve_the_parliament`,
    `ROM_enforce_royal_dictatorship`, `ROM_preservation_of_greater_romania`,
    `ROM_strengthen_the_balkan_pact`
  - Variant A tail: `ROM_preempt_the_bulgarian_threat`
  - Variant B tail: `ROM_formalize_the_balkan_entente`,
    `ROM_deal_with_the_hungarians`
- `ladder`: `crises_at_month = 20`, `peak_at_month = 40` (deep Rt56 tree)
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_continent"]`

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation against Rt56 workshop root succeeds with zero errors.
- Tag is `ROM`, never `ROU`.
