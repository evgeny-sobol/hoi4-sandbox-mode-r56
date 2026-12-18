# Road to 56 fork

This repository is the Sandbox companion for **The Road to 56**, not a vanilla overlay. Honor, Tyranny, and Rivals follow the existing documents in this folder. Do not invent new Honor/Tyranny numbers for Rt56.

Launcher name: `Sandbox Mode Overhaul for The Road to 56`. Depend on the exact string `The Road to 56`. Do not enable vanilla Sandbox Mode Overhaul at the same time.

## Compile and overlay

Compile this folder as `target_dir` against the subscribed workshop copy `C:\Games\Steam\steamapps\workshop\content\394360\820260968` as `vanilla_root`. That workshop tree is read-only.

Unique `99_sandbox_*` names **add** files. A compiled `.include` whose relative path already exists in Rt56 (for example `common/national_focus/germany.txt`) is allowed: the output is the full Rt56 file plus splices, and that replacement is how the overlay attaches. Do not emit a same-path file that was not produced from an `.include` against the workshop copy.

Do not copy `_sandbox` `.include` files until each one is remapped to an Rt56 filename and token set. Missing focus IDs fail the compile (`Block path segment not found`).

## National Focuses

`docs/gdd/National Focuses.md` is the target design. Rt56 trees are overlaid with `.include` files that mirror workshop filenames (`germany.include` -> workshop `germany.txt`, `r56_spain.include`, game-rule trees such as `GER_focus_tree_selection` / `R56_TREE` vs `STANDARD_TREE`).

`.scratch/scripts/generate_focus_includes.py` rebuilds every Rt56 focus include. It keeps the first-pass splices and then, for IDs that still exist in Rt56, copies the matching `_sandbox` extras (party shares, Honor/rival `available`, Tyranny completion, MIC, `$crossroad_modifier`, CW-root weights), skipping scenario-owned splices (`$ai_scenario_focus_*`, `$sandbox_log_sc_focus`) which `build_scenario_catalog.py` re-applies from this mod's arc specs. Heuristics fill the rest:

- `$ai_sandbox_modifier()` on every id'd focus (create `ai_will_do` when the Rt56 focus has none); it is never skipped, because `build_scenario_catalog.py` inserts the scenario boost/suppress splices right after this anchor
- `$root_modifier()` when the focus has no `prerequisite` block
- `$ai_civil_war_ignition_modifier()` when the focus body contains `start_civil_war` (focus ignitions are exempt from the civil-war cap and cooldown per ADR-0006; do not emit `sandbox_civil_war_cap_reached` on focus `ai_will_do`)
- `$sandbox_log_cw_ignition` / `$sandbox_log_cw_root` on those completion rewards (and on the extra event-queued POR/LIT/USA ignition IDs)
- `$ai_civil_war_root_modifier()` on the exclusive ancestor of an ignition focus (not the ignition itself; skip lesson/interven/volunteer IDs)
- `$crossroad_modifier(N)` on concurrent optional exclusive groups that are not political, party-gated, `has_government`-split, or already party/Tyranny/crossroad weighted
- `$ai_mic_modifier()` on `FOCUS_FILTER_INDUSTRY` focuses that are not political
- Honor/rival AI and `available` gates from `create_wargoal` / `declare_war_on` / `add_to_faction` (no rival `available` gate when there are 3+ war targets)
- `$ai_high_tyranny_tilt()` on coup/seize-power IDs; `is_liberal_leader(no)` on purge/secret-police IDs

Do not copy a vanilla include block whose focus ID is absent from Rt56. Country weekly Honor target arrays come from copied `99_sandbox_<TAG>_on_actions.hsl` / `99_sandbox_<TAG>_scripted_effects.hsl` (AFG, CHI, CHL, COG, ENG, EST, GER, HOL, HUN, JAP, NOR, POL, SOV, SPR, USA).

Rt56 keeps the four vanilla parties. `japan_militarism_ideology` exists and still scales MIC with world tension.

## Opinion scale

Road to 56 doubles the engine opinion clamp (`r56_defines.lua`: `MAX_OPINION_VALUE = 200`, `MIN_OPINION_VALUE = -200` vs vanilla `100` / `-100`). To keep normalized opinion math in `[-1.0, 1.0]` without saturating above 100:

- `common/_sandbox_scale.hml` defines `$sandbox_opinion_scale()` as `200` (vs `100` in `_sandbox`), consumed by `$opinion_factor()` and the per-country antagonism precomputes.
- `common/opinion_modifiers/99_sandbox_opinion_modifiers.hsl` doubles all sandbox opinion modifiers (`treacherous_leader -40`, `dishonorable_leader -20`, `honorable_leader +20`, `righteous_leader +40`, `national_rival -40`, `leaders_rival -20`, `scenario_ally +80`, `cw_back_kin +40`, `cw_back_rival -40`).
- `common/scorers/country/99_sandbox_scorer.hsl` doubles the `scenario_join_scorer` opinion staircase thresholds (`> 50` / `> 100` / `> 150` / `< 0` / `< -100`).

Both files are excluded from `sync_core.py` so the Rt56 scale persists across syncs.

Economic posture reads the same scale: its opinion threshold is half of it (100 here, 50 in `_sandbox`), and `check_economic_posture.py` fails on any literal beside `has_opinion`. See `docs/gdd/Economic Posture.md`, "Road to 56".

## Civil Wars

The global counter `sandbox_civil_war_count`, the cap of 1 distinct `original_tag`, the 0-12 month `sandbox_civil_war_cooldown`, the focus-ignition exemption, and major-power civil-war backing (`docs/gdd/Civil Wars.md`, ADR-0006) run in this fork. Event/mission/decision/BoP overlays delay fuses; they do not delete `start_civil_war` payloads. Player-started wars stay unrestricted.

Vanilla fuse includes from `_sandbox` are copied when the matching workshop `.txt` exists (`.scratch/scripts/copy_cw_fuse_includes.py`). `Spain.include` drops `spain.10` (deleted in Rt56 `Spain.txt`). Workshop-missing files cannot be spliced (vanilla fall-through at runtime): `events/NSB_Estonia`, `events/NSB_Lithuania`, `common/decisions/EST`, `common/scripted_effects/BLT_scripted_effects`, `common/bop/ITA`. ITA still uses event `BBA_italy_civil_war.1` `+trigger` plus weekly retry. `EST_events.7` weekly retry is a no-op unless `EST_vapsid_takeover` is set (Rt56 `estonia.txt` does not set that flag).

`docs/gdd/Civil Wars.md` acceptance greps still apply. The first `#sandbox` line is `#sandbox Mode Overhaul for The Road to 56 v0.5.1` - note the fork's own banner, so a log-grepping script that expects the vanilla `#sandbox Mode Overhaul v...` string will miss it. Spain 1936 is `cw_event spain.1` / `lar_spain.2` (no `spain.10`). First delivery of a gated event logs `cw_event` even when weekly retry is not the caller (ITA BoP `on_activate`, NSB hours=1, Cedillo `mexico.1`, `bftb_greece.105` / `.218`). Pattern B skips stay silent; the war option logs when taken. Mission timeouts that start a war inline (`POL_peasants_strike`, `AST_veterans_revolt`, `on_daily_AST`) log `cw_event` on fire so a free-slot war is not mistaken for an ungated fuse.

Rt56-only fuses (Patterns A-D, same helpers as vanilla):

- Events: `sfl.1` (Pattern A), `greece.81.b` / `r56.ger.39.b` / `new_ger.90.b` / `MAN_56_event.13.a` / `r56_paraguay.2.a` / `peru.3.c` (Pattern B), `new_ger.1` / `MAN_56_event.3` / `peru.8` / `peru.55` / `prc.105` / `rt56.rom_general_election.5` / `rt56.rom_communist_takeover.3` (`+trigger`). `lithuania.16` / `lithuania.109` and `portugal.44` / `portugal.45` and `new_ger.29` are focus-queued only, so they are un-overlaid under the focus exemption; the NSB Soviet war-starters stay overlaid in Rt56 because `on_daily_SOV` shares them with the focus tree, but each one passes when its own ignition focus is completed, so only the daily roll waits. `new_ger.1` passes while arc 18 is live (ADR-0014).
- Decisions/missions: `AFG_march_on_tehran`, `AFG_the_internal_crisis_mission`, `GER_freikorps_riots`, `EGY_impending_nationalist_uprising`, `LIT_communist_revolution_uprising_mission` in `sandbox_delay_capped_cw_missions_mod()` (weekly `+8` days, alongside the shared core's vanilla/SIA/CHL/stability mission delays); Pattern D on `den_the_second_german_revolution`, AST `start_indonesian_uprising` / `start_malayan_uprising`, and the three Valkyrie decisions that queue `new_ger.1` (exempt while arc 18 is live, ADR-0014)
- BoP: `AFG_total_government_influence` `on_activate` plus weekly retry of the same payload (`sandbox_retry_afg_bop_civil_war_fuse()`)
- Focus ignition added on `POR_ally_anti_colonial_resistance`, `POR_center_stage_against_communism`, `POR_avenge_the_1821_disaster`, `LIT_launch_the_revolution`, `USA_ally_with_the_silver_shirts`, and `USA_union_representation_act` (those rewards queue CW events rather than calling `start_civil_war` in the focus)

Do not overlay `political.21/22/23`. Spy operations stay out of scope. Residual holes: `peru.49` / `.50` / `.51` (`fire_only_once` from untagged callers) and `portugal.60` (POR lights a war in BRA; ignition is on `POR_avenge_the_1821_disaster`).

## Release tracking

The subscribed release is `C:\Games\Steam\steamapps\workshop\content\394360\820260968`.

- 2026-11-08: `GXC_bai_chongxi` was fixed upstream, so the hand-patch in
  `common/ideas/GXC.include` is now an empty documented file. 47 focuses moved
  out of `china_nationalist_sea.txt` into `shared_focus` declarations in
  `r56_ncns_branches_shared_focus.txt`; their splices moved with them into
  `r56_ncns_branches_shared_focus.include`. El Salvador and the central American
  military branch arrived new and are covered. Eleven focus files remain
  uncovered on purpose: none declares a `focus` or `shared_focus` block of its
  own, every one either references ids declared in a file that is already
  covered, or is commented out upstream (`japan_old`, `silesia`) - an include for
  any of them would be empty or fail the compile.
- 2026-10-09: focus id `INS_dominion_of_atjeh` was removed by the Indonesia
  rework; its splice was dropped. Ids in `common/ai_strategy/doctrines.txt`
  gained a `DOCTRINE_` prefix, but this mod does not reference them. No events,
  characters, ideas, decisions, script constants or defines were removed, and
  the opinion defines are unchanged.
- 2026-09-08: previous release.
