Status: ready-for-agent
Type: task
Blocked by: 01

# 09 - Add Arc 15: YUG Greater Yugoslavia (Rt56 exclusive)

## Goal

Implement Arc 15 (`YUG_greater_yugoslavia_scenario`) for Yugoslavia in
`_sandbox-r56` using Rt56's DLC-free `yugoslavian_focus` tree.

## Reference pattern

Mirror `docs/scenarios/GER_nazi_germany_scenario.toml`, events, news,
dispatcher wiring, and localisation. Follow `.agents/rules/r56-overlay.md`.

## Spec details

- `id = "greater_yugoslavia_scenario"`, `number = 15`, `status = "ready"`,
  `aggressor = "YUG"`, `key = "greater_yugoslavia"`
- `has_dlc`: none (Rt56 `yugoslavian_focus` is DLC-free)
- `targets = { a = ["BUL"], b = ["BUL", "ALB"] }`
- `suppress`: communist/anti-expansionist forks opposing `YUG_western_focus`
  (verify in Rt56 `common/national_focus/yugoslavia.txt`)
- `paths` (verify all IDs in Rt56 `common/national_focus/yugoslavia.txt`):
  - Shared: `YUG_western_focus`, `YUG_evolution`, `YUG_end_the_regency`,
    `YUG_irredentism_towards_italy`
  - Variant A tail: `YUG_claim_bulgaria`
  - Variant B tail: `YUG_claim_bulgaria`, `YUG_subjugate_albania`
- `ladder`: `crises_at_month = 18`, `peak_at_month = 36` (accounts for
  `YUG_end_the_regency` date gate `1938.09.06`)
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_continent"]`

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation against Rt56 workshop root succeeds with zero errors.
