Status: ready-for-agent
Type: task
Blocked by: 12, 13, 14, 15, 16, 17, 18, 19

# 20 - Wave 2 GDD update and full verification (`_sandbox-r56`)

## Goal

Update `_sandbox-r56/docs/gdd/Scenarios.md` for Wave 2 (Arcs 16-23 and
`gate.civil_war_max_months`) and verify the full `_sandbox-r56` build.

## Instructions

1. Update `_sandbox-r56/docs/gdd/Scenarios.md` with `gate.civil_war_max_months`
   and arc ids 16-23 (7 remains unused/parked).
2. Run `python core/tools/build_scenario_catalog.py --check`.
3. Compile HSL against Rt56 workshop root and run all `.scratch/scripts/`
   verification checks.

## Acceptance criteria

- `docs/gdd/Scenarios.md` matches live schema and arc list.
- `build_scenario_catalog.py --check` and HSL compilation pass cleanly.
