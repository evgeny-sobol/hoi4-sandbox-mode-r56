Status: ready-for-agent
Type: task
Blocked by: 01

# 11 - Sync `gate.civil_war_max_months` from `sandbox-mod-core` into `_sandbox-r56`

## Goal

Pull `gate.civil_war_max_months` support from
`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core` into `_sandbox-r56/core/` and
verify the build against Rt56 workshop root.

## Prerequisite

`_sandbox` ticket `08-core-civil-war-max-months.md` must be committed in
`sandbox-mod-core` first.

## Instructions

1. Sync `core/` in `_sandbox-r56` per `.agents/rules/sync-core-first.md`.
2. Run `python core/tools/build_scenario_catalog.py --check`.
3. Compile HSL in `_sandbox-r56` against Rt56 workshop root.

## Acceptance criteria

- `build_scenario_catalog.py --check` passes.
- HSL compilation against Rt56 workshop root succeeds with zero errors.
