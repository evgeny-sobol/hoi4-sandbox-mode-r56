Status: resolved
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

## Answer

`gate.civil_war_max_months` was already synced into `_sandbox-r56` with
ticket 01 (the sandbox-mod-core `ae83ae1` sync) and confirmed in place:

- Restricted sync check over all 87 core files: `_sandbox-r56:
drifted=0` and `_sandbox-r56/core: drifted=0`; the full `core/` tree
  is also byte-identical to `sandbox-mod-core` (excluding caches and
  `.git`). `core/tools/build_scenario_catalog.py`,
  `core/tools/test_build_scenario_catalog.py` and `common/macros.hml`
  (core and mod root) all hash-match sandbox-mod-core, with
  `civil_war_max_months` present in the builder (validation, seed
  stamping) and in `macros.hml` (`sandbox_check_aggressor_civil_war`
  reading the stamped global, floor 12).
- `python core/tools/build_scenario_catalog.py . --check` ->
  `15 spec(s), artifacts in sync`, exit 0.
- `python core/tools/test_build_scenario_catalog.py` -> `80/80 passed`,
  including all five `civil_war_max_months` tests.
- HSL compile against the Rt56 workshop root
  (`C:\Games\Steam\steamapps\workshop\content\394360\820260968`):
  `Recursive compilation completed! Total files processed: 0, up to
  date (skipped): 537`, exit 0, zero errors.

No files changed in this ticket; Wave 2 arcs (16-23) can now use
`gate.civil_war_max_months` where their design needs a longer cap.

