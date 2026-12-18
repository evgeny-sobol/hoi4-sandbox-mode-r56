Status: ready-for-agent
Type: task

# 01 - Sync `has_dlc` support from `sandbox-mod-core` into `_sandbox-r56`

## Goal

Pull the `has_dlc` arc-spec support from `C:\Users\evgeny\Repos\HoI4\sandbox-mod-core`
into `_sandbox-r56/core/` and verify existing 6 arcs compile cleanly against
the Rt56 workshop root.

## Prerequisite

`_sandbox` ticket `01-core-has-dlc-gate.md` must be committed in
`sandbox-mod-core` first.

## Instructions

1. Follow `.agents/rules/sync-core-first.md` to sync `core/` in
   `_sandbox-r56`.
2. Run `python core/tools/build_scenario_catalog.py --check`.
3. Compile HSL in `_sandbox-r56` against Rt56 workshop root
   (`C:\Games\Steam\steamapps\workshop\content\394360\820260968`) per
   `.agents/rules/r56-overlay.md`.

## Acceptance criteria

- `build_scenario_catalog.py --check` passes with zero diff on existing 6 arcs.
- HSL compilation against Rt56 workshop root succeeds with zero errors.
