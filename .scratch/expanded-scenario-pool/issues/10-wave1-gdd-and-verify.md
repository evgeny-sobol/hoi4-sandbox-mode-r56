Status: resolved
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

## Answer

Updated `docs/gdd/Scenarios.md` (667 -> 719 lines, LF endings and ASCII
kept, tables aligned) for the Wave 1 pool:

- Intro now describes this Rt56 file and its pool (arcs 1-6, 8-15).
- Selection: arc ids 8 POL, 9 ROM, 10 HUN, 11 PER, 12 USA, 13 CHI,
  14 COL, 15 YUG added in the same uniform pool; fourteen pin functions;
  DLC-gated arcs leave the pool when their DLCs are absent; the
  "Excluded majors" section became "Parked arc 7" (no major excluded;
  HUN ships as arc 10, USA as arc 12, the fascist draft stays parked
  and unwired, its suppress contributing no splices).
- Arc schema example and prose now document: `tree` stem override
  (graph and include stem per arc, one stem per aggressor per mod,
  conflicts are errors; Rt56 uses `hungary_wuw` and `china_nationalist`),
  `has_dlc` (all-of eligibility gate), `has_dlc_any` (any-of gate,
  single entry ungrouped), and gate `civil_war_max_months` (seed-stamped
  civil-war derail cap, default 12). Stale counts fixed throughout:
  ladder table now lists every shipped arc's months (ENG 10/20;
  GER/ITA/JAP/CHI/COL 12/24; FRA 14/30; POL/SOV/HUN/PER/USA 16 with
  peaks 30/32/32/28/32; YUG 18/36; ROM 20/40); ultimatum casus belli
  coverage stated for the whole shipped pool; settlement broadcasts,
  world-broadcast ids and repick eligibility ranges updated to the
  shipped ids 1-6 and 8-15 with 7 parked.
- Acceptance checklist gained Wave 1 items: arcs 8-15 pick and reach
  peak on their ladders (ROM 20/40, YUG past its regency gate), arc 7
  never picks, DLC-gated arcs (10/11/14) never pick without their DLC,
  and every shipped arc has pin option/trigger, settlement broadcast
  and defied-ultimatum wargoal (`ROM`, never `ROU`).
- Out-of-scope updated: Wave 2 arcs (16-23) and the parked draft are
  the remaining work; fourteen arcs ship in this mod.

Verification, run in `_sandbox-r56`:

- `python core/tools/build_scenario_catalog.py . --check` ->
  `15 spec(s), artifacts in sync`, exit 0.
- HSL compile against the Rt56 workshop root
  (`C:\Games\Steam\steamapps\workshop\content\394360\820260968`), with
  `_sandbox-r56` as target: `Recursive compilation completed! Total files
  processed: 0, up to date (skipped): 537`, exit 0, zero errors (no HSL
  source changed in this ticket).
- Static `.scratch/scripts/` guards all pass: `check_cw_fuses.py`
  (vanilla + workshop + mod roots: `ok: no new civil-war fuses
  (241 sites)`), `check_derail_arms.py`, `check_economic_posture.py`,
  `check_focus_splices.py`, `check_if_else.py`, `check_join_lever.py`,
  `check_peak_coverage.py`, `check_peak_timeout_detail.py`,
  `check_pick_gate.py`, `check_repick_gate.py`,
  `check_sc_labels.py`, `check_scorer_self_exclusion.py` - each with
  `problems: 0` (or the scripts' OK line), exit 0.
- Two known non-code findings, both pre-existing and outside this
  ticket's edit rights: `check_acceptance_static.py` fails only its
  sync item because `sandbox-mod-core` localisation is ahead of
  `_sandbox` by design (this mod not edited; coordinator syncs core
  there), and the log-based guards (`check_rival_slot_uniqueness.py`,
  `check_rivalry_delta.py`) read the stale 2026-12-16 session extract
  in `logs/`, whose HUN duplicate-slot rows predate Wave 1; a fresh
  observer extract is needed to re-judge them.

Not done here, by ticket split: Wave 2 tickets 11-19 (core
`civil_war_max_months` sync is ticket 11; the field is already
documented above from the live builder). Nothing else outstanding
for Wave 1.

