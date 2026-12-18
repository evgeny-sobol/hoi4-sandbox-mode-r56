Status: ready-for-agent
Type: task
Blocked by: 02, 03, 04, 05, 06, 07, 08, 09

# 10 - Wave 1 GDD update and full verification (`_sandbox-r56`)

## Goal

Update `_sandbox-r56/docs/gdd/Scenarios.md` for Wave 1 (Arcs 8-15 and
`has_dlc`) and verify the full `_sandbox-r56` build.

## Instructions

1. Update `_sandbox-r56/docs/gdd/Scenarios.md` with `has_dlc` schema docs and
   arc ids 8-15 (7 remains unused/parked).
2. Run `python core/tools/build_scenario_catalog.py --check`.
3. Compile HSL against Rt56 workshop root and run any `.scratch/scripts/`
   verification checks.

## Acceptance criteria

- `docs/gdd/Scenarios.md` matches live schema and arc list.
- `build_scenario_catalog.py --check` and HSL compilation pass cleanly.
