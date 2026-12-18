Status: ready-for-agent
Type: task
Blocked by: 11

# 18 - Add Arc 22: SAU Arabian Expansion (Rt56 exclusive)

## Goal

Implement Arc 22 (`SAU_arabian_expansion_scenario`) for Saudi Arabia in
`_sandbox-r56` using Rt56's DLC-free `saudi_focus` tree.

## Reference pattern

Mirror `docs/scenarios/GER_nazi_germany_scenario.toml`, events, news,
dispatcher wiring, and localisation. Follow `.agents/rules/r56-overlay.md`.

## Spec details

- `id = "arabian_expansion_scenario"`, `number = 22`, `status = "ready"`,
  `aggressor = "SAU"`, `key = "arabian_expansion"`
- `has_dlc`: none (Rt56 `saudi_focus` is DLC-free)
- `targets = { a = ["YEM", "OMA"], b = ["IRQ", "PER"] }`
- `suppress`: Western alignment fork (`SAU_western_alignment`) to force
  the German/fascist expansion branch (verify in Rt56 `saudi_arabia.txt`)
- `gate`: `hold_ideology = "fascism"`, `hold_max_months = 36`,
  `hold_reason = "no_regime_change"`
- `paths` (verify all IDs in Rt56 `common/national_focus/saudi_arabia.txt`):
  - Shared: `SAU_the_unifier`, `SAU_diplomacy_in_the_sand`,
    `SAU_seek_german_arms`, `SAU_provide_shelter_for_fritz_gobba`,
    `SAU_move_toward_german_alignment`, `SAU_spread_islam_force`,
    `SAU_destabilize_the_east`
  - Variant A tail: `SAU_war_with_yemen_and_oman`
  - Variant B tail: `SAU_crush_the_golden_square`, `SAU_attack_iran`
- `ladder`: `crises_at_month = 20`, `peak_at_month = 36` (accounts for
  `date > 1937.8.1` gate)
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_ideology"]`

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation against Rt56 workshop root succeeds with zero errors.
