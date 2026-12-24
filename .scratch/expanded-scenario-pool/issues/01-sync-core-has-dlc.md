Status: resolved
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

## Answer

Synced shared core content from `sandbox-mod-core` into `_sandbox-r56` only
(`_sandbox` was not touched; `sync_core.py` normally targets both mods, so
the copy was restricted to `_sandbox-r56` byte-for-byte, no git operations).
Files changed:

- `core/common/macros.hml` and `common/macros.hml`: 1211 -> 1236 lines
  (arc-scoped boost/suppress macros; `civil_war_max_months` derail cap).
- `core/localisation/english/99_sandbox_l_english.yml` and
  `localisation/english/99_sandbox_l_english.yml`: 534 -> 792 lines.
- `core/tools/build_scenario_catalog.py`: 1551 -> 1669 lines (`has_dlc`,
  `has_dlc_any`, `gate.civil_war_max_months`, arc-scoped splices).
- `core/tools/test_build_scenario_catalog.py`: 1118 -> 1419 lines.
- `common/scripted_effects/99_sandbox_scenarios_gen.hsl` (regenerated):
  1021 -> 1027 lines, exactly one `sandbox_scenario_civil_war_max_months = 12`
  stamp per ready arc.

No other shared script, localisation, include, or catalog file changed: a
restricted `sync_core.py` check over all 87 core files reports
`drifted=0` for both `_sandbox-r56` and `_sandbox-r56/core`, the scenarios
catalog is unchanged, every `.include` splice is unchanged, and the
restraint file is byte-identical (its pre-existing LF endings kept). No
existing spec declares `has_dlc` or `has_dlc_any`, so no pick gate gained
a DLC condition and the 6 ready arcs have zero content diff apart from the
new default civil-war stamp.

Verification, run in `_sandbox-r56`:

- `python core/tools/build_scenario_catalog.py .` -> `7 spec(s) built`
  (6 ready arcs plus the draft USA spec).
- `python core/tools/build_scenario_catalog.py . --check` ->
  `7 spec(s), artifacts in sync`, exit 0.
- `python core/tools/test_build_scenario_catalog.py` -> `75/75 passed`,
  exit 0.
- HSL compile against the Rt56 workshop root
  (`C:\Games\Steam\steamapps\workshop\content\394360\820260968`), with
  `_sandbox-r56` as target: `Recursive compilation completed! Total files
  processed: 307, up to date (skipped): 222`, exit 0, zero errors.

