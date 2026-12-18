Status: resolved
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

## Answer

Updated `docs/gdd/Scenarios.md` (719 -> 740 lines, LF endings and ASCII
kept, tables aligned) for Wave 2, and marked the pool spec done:

- Intro, selection and pin count now state the full shipped pool:
  arcs 1-6 and 8-23 (arc 7 remains parked), twenty-two pin functions,
  Wave 2 ids 16 TUR, 17 BRA, 18 GER, 19 SOV, 20 FRA, 21 ENG, 22 SAU,
  23 POR with GER/SOV/FRA/ENG as second arcs.
- Schema prose now documents the arc-scoped splice forms for
  multi-arc aggressors (`boost_arc`, `boost_variant_arc`,
  `suppress_arc` hold only while their named arc is live; single-arc
  aggressors keep the unscoped forms) alongside the already-documented
  `has_dlc`, `has_dlc_any`, `tree` override and gate
  `civil_war_max_months` (seed-stamped cap, floor 12).
- Ladder table now lists every shipped arc's months (crises 10 ENG6;
  12 GER1/ITA/JAP/CHI/COL; 14 FRA5/BRA/FRA20/ENG21; 16 POL/SOV4/HUN/
  PER/USA/SOV19/POR; 18 YUG/TUR/GER18; 20 ROM/SAU - peaks 20 through
  40 as tabled).
- Casus-belli coverage, settlement broadcasts, world-broadcast range
  (`sandbox_news.1`-`.72`), variant-aware crises examples and repick
  eligibility all updated to arcs 1-6 and 8-23.
- Acceptance checklist gained Wave 2 items: arcs 16-23 pick, hold on
  their regime gates, stamp their civil-war caps (18 for arcs 18/20,
  24 for arc 19) and reach peak; second arcs (GER 18, SOV 19, FRA 20,
  ENG 21) never fire the first arc's splices (arc-scoped in
  `germany.include`, `soviet.include`, `france.include` and
  `uk.include`); DLC-gated Wave 2 arcs (16/17/19/21/23) never pick
  without their DLC. Out-of-scope now lists only the parked draft
  beyond its spec and the full catalog beyond Wave 2.
- `.scratch/expanded-scenario-pool/spec.md`: `Status: planned` ->
  `Status: done` (tables kept as the shipped plan of record).

Verification, run in `_sandbox-r56`:

- `python core/tools/build_scenario_catalog.py . --check` ->
  `23 spec(s), artifacts in sync`, exit 0 (22 wired arcs plus the
  parked draft spec).
- `python core/tools/test_build_scenario_catalog.py` -> `81/81 passed`.
- HSL compile against the Rt56 workshop root
  (`C:\Games\Steam\steamapps\workshop\content\394360\820260968`), with
  `_sandbox-r56` as target: `Recursive compilation completed! Total files
  processed: 0, up to date (skipped): 545`, exit 0, zero errors (no HSL
  source changed in this ticket).
- Static `.scratch/scripts/` guards all pass: `check_cw_fuses.py`
  (vanilla + workshop + mod roots: `ok: no new civil-war fuses
  (241 sites)`), `check_derail_arms.py`, `check_economic_posture.py`,
  `check_focus_splices.py`, `check_if_else.py`, `check_join_lever.py`,
  `check_peak_coverage.py`, `check_peak_timeout_detail.py`,
  `check_pick_gate.py`, `check_repick_gate.py`, `check_sc_labels.py`,
  `check_scorer_self_exclusion.py` - each `problems: 0`, exit 0.
- One known pre-existing finding outside this ticket's edit rights,
  unchanged from ticket 10: `check_acceptance_static.py` fails only
  its sync item because `sandbox-mod-core` localisation is ahead of
  `_sandbox` by design (this mod not edited; coordinator syncs core
  there). Its other checks, including Wave 2 ultimatum coverage,
  pass. The log-based guards (`check_rival_slot_uniqueness.py`,
  `check_rivalry_delta.py`) still read the stale 2026-12-16 session
  extract; a fresh observer extract is needed to re-judge them.

Wave 1 + Wave 2 are complete: 22 wired arcs (1-6, 8-23) plus the parked
arc 7 draft. Nothing else outstanding in this pool.

