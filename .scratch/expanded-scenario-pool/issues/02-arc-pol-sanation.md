Status: ready-for-agent
Type: task
Blocked by: 01

# 02 - Add Arc 8: POL Sanation / Third Europe (Rt56)

## Goal

Implement Arc 8 (`POL_sanation_revanchism_scenario`) for Poland in
`_sandbox-r56` using Rt56's default DLC-free `polish_focus` tree.

## Reference pattern

Mirror `docs/scenarios/GER_nazi_germany_scenario.toml`, its events,
`events/99_sandbox_scenario_news.hsl`, dispatcher wiring, and localisation.
Compile against Rt56 workshop root per `.agents/rules/r56-overlay.md`.

## Spec details

- `id = "sanation_revanchism_scenario"`, `number = 8`, `status = "ready"`,
  `aggressor = "POL"`, `key = "sanation_revanchism"`
- `has_dlc`: none (Rt56 `polish_focus` is DLC-free)
- `targets = { a = ["LIT"], b = ["LIT", "LAT", "EST"] }`
- `suppress`: `POL_the_sanation_left`, `POL_the_left_chairman`,
  `POL_organize_the_peasants_strike`, `POL_nationalist_constitution`,
  `POL_assemble_the_regency_council`, `POL_restore_the_sejm`,
  `POL_radicalize_the_front` (verify exact IDs in Rt56 `poland.txt`)
- `paths` (note Rt56 capital-R `POL_Polish_Revanchism` and no GER-Anschluss wait):
  - Shared: `POL_complete_april_constitution`, `POL_polish_militarism`,
    `POL_consolidate_sanation_government`, `POL_the_sanation_right`,
    `POL_second_man_of_the_state`, `POL_ozon`
  - Variant A tail: `POL_align_with_the_west`, `POL_lithuanian_annexation`
  - Variant B tail: `POL_Polish_Revanchism`, `POL_Third_Europe`,
    `POL_lithuanian_annexation`, `POL_baltic_ultimatums`
- `ladder`: `crises_at_month = 16`, `peak_at_month = 30`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_continent"]`

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation against Rt56 workshop root succeeds with zero errors.
- All focus IDs exist in Rt56 `common/national_focus/poland.txt`.
