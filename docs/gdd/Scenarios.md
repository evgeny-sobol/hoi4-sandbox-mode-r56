# Scenarios

A sandbox-only director that gives every session a crisis to live through: at
startup it picks one **arc** (a plausible 1930s conflict), rolls its target
variant, seeds the aggressor against its targets, and runs a three-rung ladder
that pushes the AI toward war. The player either gets drawn in or watches the
world burn. The system is designed to reuse the other sandbox mechanics (Honor,
Tyranny, Rivals, Civil Wars, National Focuses) rather than add new ones.

This is the Rt56 overlay (`_sandbox-r56`); it shares the engine and most
documentation with the vanilla mod, and this file describes the Rt56 pool:
arcs 1-6 and 8-23 (arc 7 remains parked, see "Parked arc 7" below).

## Design goals

1. Make sessions alarming: an arc must, on a random draw, drive a major war.
2. Leave the player free: the director pushes AI, not the human; the player can
   join, meddle, or sit it out.
3. No new PM-level systems: reuse existing modifiers and hooks.
4. Stay legible: every mechanism logs to `game.log` under `#sandbox` for
   observer sessions.

## Selection

One arc per session, chosen at startup: pinned by a game rule or rolled at
random over the arcs whose aggressor exists **and is run by the AI**. Arc ids are fixed per major
(1 GER, 2 ITA, 3 JAP, 4 SOV, 5 FRA, 6 ENG); Wave 1 adds regional and
second-major arcs in the same uniform pool (8 POL, 9 ROM, 10 HUN, 11 PER,
12 USA, 13 CHI, 14 COL, 15 YUG), and Wave 2 adds the civil-war, deep and
regime-flip arcs (16 TUR, 17 BRA, 18 GER second arc, 19 SOV second arc,
20 FRA second arc, 21 ENG second arc, 22 SAU, 23 POR). The fascist-America USA spec is an authored
draft without a `number` (id 7, parked), so the builder emits no code for
it and it cannot be picked. An arc whose spec declares `has_dlc` /
`has_dlc_any` requirements it does not meet is likewise kept out of the
pool (see "Arc schema").
The pick rolls the target variant evenly (`targets` keys `a`, `b`, ...; a
single-variant arc uses `a`, and the index - not the letter - is what
`sandbox_target_variant` holds) and logs `sc_pick` plus `sc_variant`.

### Pool and selection

`sandbox_pick_scenario()` (HAI scope, one hour after `on_startup`, from the hidden event `sandbox_scenario_start.1`: every `on_startup` effect, the focus tree loads of other mods included, is over by then) first calls the twenty-two generated `gen_<arc>_scenario_pin()` functions, each of which asks its own `sandbox_scenario_pin_is_<arc>()` trigger (a raw `has_game_rule: { rule = sandbox_scenario option = ... }`) and sets `global.sandbox_scenario_pin = 1` on a match. Game-rule option ids are not l10n keys and need no localisation entry; the `sandbox_nazi_germany` option id is the only one with a `sandbox_` prefix, the rest are bare arc keys.

- A human aggressor is never drawn (ADR-0009). The director's levers all act on AI countries, so an arc whose aggressor the player controls would be an arc nobody drives: the ladder would issue wargoals and wait for the player to press them. `on_startup` and `sandbox_scenario_maybe_repick()` therefore call the same generated `gen_<arc>_scenario_eligible()`, which carries `country_exists` **and** `is_ai(yes)`. A pinned session is unaffected: the pin bypasses the pool entirely.
- If the pin is unset (`0`), the pick is a **uniform roll over eligible arcs**, not a scan in id order: each arc appends its id to `eligible[]` when it passes that predicate, then `roll` is drawn over `0..eligible[].size() - 1` with the arc seed ("Seeded rolls" below). An empty pool sets `sandbox_scenario = 0` (no arc). Majors and regional powers draw from the one pool with equal weights (ADR-0013/ADR-0014); a DLC-gated arc appends only when every `has_dlc` name is owned and at least one `has_dlc_any` name is owned, so it is simply absent from the roll without its DLCs.
- An arc already at war is kept out of the pool (issue 04). Strict: the aggressor must not be at war with **any** declared target of **any** variant, so a half-spent arc is skipped rather than handed a war the director did not ignite. The target variant is rolled after the arc is drawn, so this is the only form the filter can take; with it, every variant of a drawable arc is unpressed by construction and the variant roll needs no war test of its own. A skipped arc is not marked derailed, so it returns to the pool on a later repick.
- An arc with a closed path is kept out of the pool. A path is closed when at least one key focus can no longer be completed because of a focus the aggressor has already taken or is taking now: a mutually exclusive focus, on the key focus itself or higher up its prerequisite tree (every `prerequisite` block must stay satisfiable; one focus inside a block is enough), or a focus that the `available` block of an uncompleted focus rules out with `NOT = { has_completed_focus }`. Flags, government and conditional parts of `available` (under `OR` or `if`) are not part of the test. The builder derives it from the compiled focus tree into `sandbox_<arc>_path_closed()` (`common/scripted_triggers/99_sandbox_scenario_path_gen.hsl`); if the path of any target variant is closed, the whole arc is not eligible. The test runs at the startup pick and at every repick. A skip logs one `sc_skip <arc>` line and stores no state, so the arc is tested again next time. A pinned session is unaffected.
- A spec may name a hand-written scripted trigger in `skip_if` for a condition the focus tree cannot show: a counter, a war or an event outcome that shuts the path for good. While it holds, the arc is skipped and logged the same way. A condition that needs its own log line goes into the spec's `[skip_reasons]` table as `label = "trigger"`: it is logged as `sc_skip_<label> <arc>` and tested after the capitulation and the civil war and before everything else. A pinned session ignores both. Arc 12 uses both ("Arc 12 communist line"), arc 3 a reason of its own ("Arc 3 militarist line").
- Arc 22 needs SAU outside a faction for `SAU_destabilize_the_east`, which founds its own. GER would mostly accept the offer of `SAU_move_toward_german_alignment` (`generic.2`) while it is at war, so a live SAU sends none, and `skip_if` keeps the arc out while SAU is in a faction and has not taken that focus.
- An arc whose targets are already gone is kept out of the pool. A target is **dead** when it no longer exists, is a subject of the aggressor, or is in the aggressor's faction. The arc is skipped when every target of **any** variant is dead: the target derail of that variant would fire on the next tick and spend the arc for the session. Every variant is tested because the variant is rolled after the draw; one living target per variant is enough. The derail arms and the generated gate count with the same `sandbox_count_dead_target()` (core `common/macros.hml`). The test runs at the startup pick and at every repick. A skip logs one `sc_skip_targets <arc>` line, apart from the `sc_skip <arc>` of a closed path or `skip_if`, and stores no state, so the arc is tested again next time. An arc already out for another reason logs no such line. A pinned session is unaffected.
- An arc whose aggressor has capitulated is kept out of the pool (issue 52): the capitulated derail would fire on the next tick and spend the arc for the session. The builder writes the gate and the `<agg>_capitulated` derail arm from one test (`_capitulated()` in `core/tools/build_scenario_catalog.py`, `has_capitulated()`); the derail arm also reads the memory of a defeat ("Defeat of the aggressor"). The test runs at the startup pick and at every repick, before the closed-path and dead-target tests, so only this reason is logged: one `sc_skip_capitulated <arc>` line. It stores no state, so the arc is tested again next time. An arc already out because of its aggressor's existence, human control, a declared war or a missing DLC logs nothing. A pinned session is unaffected.
- An arc whose aggressor is a subject of another country is kept out of the pool (issue 108): a subject does not choose its own wars. The test runs at the startup pick and at every repick, after the capitulation test and before the civil war, and logs one `sc_skip_subject <arc>` line. It stores no state. A pinned session is unaffected, but its arc ends at the first tick ("Defeat of the aggressor").
- An arc whose aggressor is in a civil war is kept out of the pool (issue 88). The test is `sandbox_in_civil_war()` in the aggressor's scope: a fought engine civil war, a protracted one included (`docs/adr/0016-protracted-civil-war-frees-the-slot.md`), and the American war the mod marks (`docs/adr/0019-the-mod-marks-a-civil-war-the-game-does-not.md`). The test runs at the startup pick and at every repick, after the capitulation and subject tests and before every other skip, so only one reason is logged: one `sc_skip_civil_war <arc>` line. It stores no state, so a later repick can draw the arc once the war is over. It runs at the draw only: a civil war the arc's own path leads to is not touched, and the `civil_war_max_months` derail stays. A pinned session is unaffected.
- An arc is kept out of the pool while its aggressor has a focus tree loaded other than the one the arc's paths are written for (`has_focus_tree`; the builder reads the tree id from the compiled tree, so a spec has no field for it): a boost in a tree that is not loaded moves nothing. A skip logs one `sc_skip_tree <arc>` line. The test runs at the draw and at every repick, after the capitulation and the civil war and before the closed path and `skip_if`, and stores no state. It runs at the draw only: a tree swapped while the arc is live does not derail it, and its boosts then match no focus. A pinned session is unaffected: the pinned arc is drawn under any tree.
- The war tests are chained with `and` on the `if` line. HSL compiles a body-level bare condition - including a `NOT:` sub-block - outside the `limit` block, where it gates nothing; the checks only hold when they are part of the `if` expression itself.
- A derail repicks the same way over the never-derailed arcs (`sandbox_scenario_maybe_repick()`); a derailed arc never re-enters the pool in the same session.
- Target variants are rolled evenly at pick (`sandbox_randi` over the key count in the generated `roll_variant`) and remain fixed for the session. Every arc's roll function runs, so a repick re-rolls the variant.
- Seeded rolls (ticket 114): the engine gives an event the same random numbers in every game (read from the logs of a pinned arc: two games logged the same raw rolls in the pick event, while the rolls of `on_startup` differed). `on_startup` therefore draws three seeds in `0..99999` before the first roll of the mod (`sandbox_draw_seeds()`: `sandbox_seed_arc`, `sandbox_seed_variant`, `sandbox_seed_roll`), and every random number of the mod goes through the `sandbox_randi(out, low, high, seed)` macro: `(draw + seed) % (high - low + 1) + low`. The arc pick and the repick use the arc seed, the variant the variant seed (one seed for both would tie the variant to the arc), every other roll the third. A game loaded without the seeds reads them as 0 and rolls as before. The log line `sc_rolls seed=A,V draw=a,v variant=N` (scenario log flag, at the pick and the repick) keeps the raw numbers; `a` is 0 for a pinned arc.
- After the roll the pick clears the four counters (`arc_months`, `peak_months`, `civil_war_months`, `hold_months`), drops the support-hold latch (`hold_passed`) and `had_government`, sets the targets, seeds the actors, logs `sc_pick` and `sc_variant`, and logs `sc_phase smolder`.

### Parked arc 7

No major is excluded from the pool. HUN ships as arc 10 on the Rt56
`hungary_wuw` tree (Gotterdammerung-gated, see the `tree` field below) and
USA ships as the communist arc 12. What remains parked is the earlier
fascist-America design: authored as a spec (`draft`, no `number`), so the
builder emits no code for it and arc id 7 is not dispatchable. Neither the
pick nor the repick may offer it: an id with no targets, ladder or derail
would hold the director in `smolder` for the rest of the session (arc 12 is
wired separately under its own id). The draft spec stays for when the
regime-flip design is reworked; until it gains a `number` it contributes
no boosts, suppress splices or generated HSL, and its suppress list does
not touch arc 12's splices.

### Arc 12 communist line

Arc 12 (`communist_america`) waits for communist support above 30% (the hold,
"Arc schema"), and its key focuses raise none. The source is the political
advisor Earl Browder (`communism_drift = 0.1`, about 3 points a month), so the
pick gives him.

**What the pick does** (`sandbox_communist_america_seed_line()` in core; the
first pick, a repick and a pin), for an AI USA only:

- Line. Of the four flags the game rolls at the start
  (`USA_AI_RANDOM_COMMUNIST`, `USA_AI_RANDOM_DEMOCRATIC_ALTERNATE`,
  `USA_AI_DEMOCRATIC_HISTORICAL`, `USA_AI_RANDOM_FASCIST`) only the communist
  one stays. The roll is another `on_startup` effect and the pick runs an
  hour after those; the arc's first monthly tick sets the line once more.
- In sandbox mode the line selects no AI strategy plan: the mod switches the USA
  plans off. It decides which focus rewards hand out a free advisor and weighs a
  few events.
- Browder. The reward of `USA_suspend_the_presecution` gives him to an AI with
  this flag. If that focus is already done and he is not in office, the pick
  adds him itself, only into a free political advisor slot.

**What keeps the arc out of the pool** (the startup pick and a repick, never a
pin):

| Condition                                                                                 | Log line                                  |
|-------------------------------------------------------------------------------------------|-------------------------------------------|
| The USA AI game rule is set to FASCIST, DEMOCRATIC_HISTORICAL or DEMOCRATIC_ALTERNATE     | `sc_skip_usa_rule communist_america`      |
| `USA_suspend_the_presecution` done, Browder not in office, no free political advisor slot | `sc_skip_advisor_slots communist_america` |
| `USA_suspend_the_presecution` done, Browder not in office, and the way to hire him closed | `sc_skip communist_america`               |

The way to hire him is closed when `USA_neutrality_act` or
`USA_limited_intervention` is completed or in progress. The last two rows do not
apply once communism is above 0.3 or `USA_end_monarchism` is completed.
`sc_skip` also stands for a closed path, as for any arc. The COMMUNIST, DEFAULT
and RANDOM rules do not keep the arc out.

Before `USA_suspend_the_presecution` is completed the two focuses close nothing,
because its reward gives Browder anyway. Once he is in office both are
unavailable (`NOT = { has_idea_with_trait = communist_revolutionary }`), so they
are not in `suppress`.

**Pinned arc.** The pin wins over the USA AI rule: the line and Browder are
given. With no free slot nobody is dismissed and only the line is given.

**Afterwards.** Nothing is taken back when the arc is parked, ends in war or is
appeased.

**Government.** `USA_continue_the_new_deal` and
`USA_agricultural_adjustment_act`, both on the arc's way, ask the game for a
democratic government. While the arc is live its own USA takes them under a
communist government too (`sandbox_usa_arc_government` in core); the congress
test of the second stays. With no arc, in another arc, after the arc is parked
or ends and outside sandbox mode they ask for a democracy. The closed-path test
at the draw does not look at the government.

**Old save.** A save where arc 12 is already running gets nothing on load: no
line and no Browder.

**Log.** An AI USA gets one `sc_usa_line` line per pick of the arc:

- `browder_given` - the pick added him;
- `browder_with_focus` - `USA_suspend_the_presecution` is not done yet;
- `browder_in_office` - he is already there;
- `browder_no_slot` - line only, no free slot;
- `browder_not_added` - the pick tried to add him and the game did not.

A human USA gets nothing and writes no line.

### Arc 3 militarist line

The AI does not take the February 26 focuses by weight: the event `SEA_japan.1`
completes one of them, chosen by the political line of Japan. The democratic,
communist and neutral options close the path of arc 3 (`militarist_japan`) for
good or in part, so a suppressed focus cannot keep it open.

**What the pick does** (`sandbox_militarist_japan_seed_line()` in core; the first
pick, a repick and a pin), for an AI JAP only: of the five line flags
(`JAP_AI_RANDOM_FASCIST`, `_NEUTRALITY`, `_DEMOCRATIC`, `_COMMUNIST`,
`_COMMUNIST_2`) only the fascist one stays, and `SEA_japan.1` then leaves option
a, `JAP_sea_purge_the_kodoha_faction`, with and without "No Compromise, No
Surrender" and with historical focuses on or off. The first pick runs an hour
after every `on_startup`, so after the game's roll. In sandbox mode the flag
selects no AI strategy plan. Nothing is taken back when the arc ends.

**What keeps the arc out of the pool** (the startup pick and a repick, never a
pin): the JAP AI game rule set to COMMUNIST, COMMUNIST_2, DEMOCRATIC or
NEUTRALITY, logged as `sc_skip_japan_rule militarist_japan`. FASCIST, DEFAULT
and RANDOM do not. A repick after the February event finds the choice made, and
the closed-path test decides as for any arc.

A pinned arc 3 wins over such a rule. The rule stays on and would give its own
option the same weight as option a, so while JAP is the live aggressor of arc 3
`events/SEA_Japan.include` zeroes options b, c, d and e of `SEA_japan.1`. Without
arc 3 the chances are the game's. The later events that read the rule cannot
lead JAP off the path: `SEA_japan_popup_events.16` comes only after
`JAP_okadas_military_purge_speech`, which excludes the focus of option a, and
`.30` only from a focus of a communist government.

**Log.** An AI JAP gets one `sc_japan_line fascist` line per pick of the arc.

## Arc schema

Each arc is described by one TOML **arc spec** in `docs/scenarios/<id>.toml` or
`docs/scenarios/<aggressor>_<id>.toml` (one per arc per mod). Shared tooling
(`core/tools/build_scenario_catalog.py`) reads the specs and derives the
catalog (`docs/gdd/Scenarios Catalog.md`), the per-arc Mermaid diagrams, the
focus-boost and suppress splices, the expected telemetry labels, and the
per-arc generated HSL mechanics (`common/scripted_effects/99_sandbox_scenarios_gen.hsl`:
target seeding, seed actors, variant roll, ladder tick, s7 telemetry, derail
arms, joiner selection, and pick/pin helpers; see ADR-0003 and ADR-0005).
Scripted events and `fire_*` effects stay hand-written in the HSL catalog.

Which functions the builder actually emits per arc is what a spec's fields
turn on: `set_targets`, `seed`, `roll_variant`, `log_variant`, `pick_log`,
`pin`, `eligible`, `telemetry` and `derail` always; `tick` only when the
`[ladder]` content pair is present (an arc without `crises_func` / `peak_func`
has no generated rung branch); `sandbox_select_<id>_joiners` only when a
`[joiners]` table exists. The dispatchers in the mod catalog
(`sandbox_set_targets`, `sandbox_seed_actors`, `sandbox_scenario_tick`,
`sandbox_scenario_maybe_repick`, `sandbox_log_scenario_success`,
`sandbox_scenario_check_*`) call the generated functions by number, so a
missing `number` removes the arc from the dispatcher as well.

The catalog regenerates together with the splices; `--check` compares the
committed catalog and the `.include` splices against the specs.
Both `build` and `--check` compare each aggressor's focus-graph snapshot
(`docs/gdd/National Focuses/<stem>.md`) with its compiled tree: focus ids,
prerequisite pairs and mutually exclusive pairs, tree keywords read without
regard to case. A difference fails that aggressor with `stale focus graph`, so
a stale prerequisite map is never read; re-export the graphs with
`.scratch/scripts/export_focus_graphs.py`. File times play no part.
Both `build` and `--check` also fail when the hand catalog offers an id
(`eligible[].add(N)`) that no spec with a `number` declares.

```toml
id = "nazi_germany_scenario" # slug; identity (matches <id>.toml or <aggressor>_<id>.toml)
number = 1                   # the director's arc id; written when the arc has code
status = "ready"             # ready (in the shipped pool) | draft (authored, not selected)
aggressor = "GER"            # a single tag
key = "nazi_germany"         # short slug for the pin trigger and pick label; optional
tree = "hungary_wuw"         # optional: focus-tree file stem override (see below)
has_dlc = ["Gotterdammerung"]  # optional: every listed DLC must be owned

has_dlc_any = ["Poland: United and Ready", "No Step Back"]  # optional: at least one listed DLC must be owned

targets = { a = ["CZE", "POL"], b = ["FRA", "ENG"] }  # target variants, rolled evenly
suppress = ["GER_austria_first"]  # optional: focus ids the AI must not pick while the arc is live

[ladder]                    # months from arc start
crises_at_month = 12
peak_at_month = 24
# Content rungs (optional pair): hand-written functions the tick calls.
# Both or neither; absent means the arc has no generated tick branch yet.
crises_func = "sandbox_fire_nazi_germany_crises"
peak_func = "sandbox_fire_nazi_germany_peak"

[joiners]                   # shared scorer + optional candidate-pool filters
select = "top_n_by_scorer"
n = 2
invite_event = "sandbox_nazi_germany.4"
require = ["same_ideology", "same_continent"]  # optional subset of {"same_ideology", "same_continent"}

[gate]                      # optional; absent means no gate
# Derail pair (optional): park the arc when the aggressor is off ideology.
ideology = "fascism"
at_phase = "crises"
# Hold set, ideology form (optional, all three together): freeze the arc clock
# while the aggressor is not yet on hold_ideology, then run the ladder; if it
# never changes, park the arc after hold_max_months months with hold_reason.
hold_ideology = "neutrality"
hold_max_months = 30
hold_reason = "no_regime_change"
# The focus that brings the government (it, its event or the decision it
# unlocks). Required for a numbered arc with hold_ideology; it must be on the
# path of every variant or among its prerequisites.
hold_focus = "GER_oppose_hitler_ww"
# Optional: a scripted trigger for another way the government is lost before it
# comes. It must not be true through the arc's own civil war or grants.
# hold_lost = "sandbox_romanov_purged"
# Support form of the hold (instead of hold_ideology, never both; all five
# together): the clock stands still until the aggressor's support for
# hold_support (democratic, communism, fascism or neutrality) is above
# hold_support_min (0 to 1) or hold_support_focus, the focus that asks for
# that support, is completed. Once passed, the hold does not come back.
# hold_support = "communism"
# hold_support_min = 0.3
# hold_support_focus = "USA_end_monarchism"
# hold_max_months = 30
# hold_reason = "no_communist_support"
# Civil-war cap (optional, integer >= 12): months of aggressor civil war
# before the arc derails; absent stamps the default 12 at seed time.
civil_war_max_months = 18

[skip_reasons]              # optional: skips that log their own sc_skip_<label>
usa_rule = "sandbox_usa_rule_against_communism"

[grant]                     # optional: story flags the pick gives the aggressor
flags = ["TUR_ottoman_officers_invited_back"]
keep_if_started = "TUR_pivot_to_the_past"  # a focus of the aggressor's tree

# Ordered focus paths: each table runs from a branch entry to the peak gate and
# declares the variants it serves (absent means shared across all variants).
[[paths]]
focuses = ["GER_remilitarize_the_rhineland", "GER_anschluss", "GER_demand_sudetenland"]

# Optional `after`: gate this path's boost on the listed focuses being done, so
# a later stage waits for an earlier path. Shared ancestors stay ungated.
[[paths]]
after = ["GER_anschluss"]
focuses = ["GER_austria_first"]

notes = """
Free rationale prose, printed into the catalog beside the arc.
"""
```

Top-level keys come before `[table]` headers: in TOML everything after a
header belongs to that table. `id` must match the file stem (`<id>` or
`<aggressor>_<id>`); `number` is unique and must match the code dispatcher; a
`ready` arc requires a `number` (a spec without a `number` is authoring-only:
it prints in the catalog, while boosts, suppress, labels and generated HSL are
skipped). Every key focus must exist in the aggressor's focus graph. The ladder
content functions come as an optional pair (`crises_func` + `peak_func` naming
the hand-written rung functions); absent means no generated tick branch. The
optional `key` names the pin trigger suffix and pick label; absent means no
generated pick data. The optional `tree` names the focus-tree file stem
(graph `docs/gdd/National Focuses/<tree>.md`, splice include
`common/national_focus/<tree>.include`) for this arc's aggressor, overriding
the shared tag alias (Rt56 Hungary plays `hungary_wuw` where vanilla plays
`hungary`; Rt56 KMT China plays `china_nationalist` where the shared CHI
alias points at the sea tree); one stem per aggressor per mod, and two
specs for one aggressor declaring different stems are a validation error.
The optional `has_dlc` list gates eligibility all-of: every named DLC is
chained onto the generated eligible condition (`and has_dlc("<name>")`), so
the arc leaves the random and repick pools when any required DLC is absent
(a pin still forces it). The optional `has_dlc_any` list is the any-of
counterpart for trees unlocked under alternative DLCs: at least one named
DLC must be owned, emitted as one `has_dlc` test for a single entry or an
`(has_dlc(...) or has_dlc(...))` group otherwise; empty lists mean no gate. `joiners` requires `select = "top_n_by_scorer"`, positive
integer `n`, and non-empty `invite_event`, plus optional `require` filters
(`"same_ideology"`, `"same_continent"`). Every variant holds 1-4 targets (the
derail arms cover that range). Every `targets` key is covered by at least one
path; every listed `variants` entry is a `targets` key. No variant's
path may be contradictory: some legal choice of focuses must hold every key
focus of the variant at once (prerequisite blocks are all required, one focus
inside a block is enough, mutually exclusive focuses never combine), and
`--check` rejects a spec that has none. Boosts follow the live
variant: shared focuses stay boosted whenever the aggressor is live,
path-specific focuses only while their variant runs, and an entry's optional
`after` holds its boost back until every listed focus is completed (shared
ancestors of a gated path stay ungated). The peak rung waits for the AI to
complete the last focus of the live path (humans proceed on schedule), with a
fallback twelve months past the peak month; put rarely-bypassed focuses last,
since a bypassed tail stalls to the fallback. The optional `suppress` list
closes focuses for the AI while the aggressor is live
(`$ai_scenario_focus_suppress()`, factor 0); a suppressed id must exist in the
graph and must not be a key focus, so suppressing a fork forces the AI onto a
sibling (issue 33: the SOV purge-opposition forks, leaving `the_centre`). There
is no `type`, `block` or `content_refs` field. The optional `gate` table either
holds the arc (the hold set, in one of two forms) or carries the derail pair
(`ideology`/`at_phase`). The ideology form (`hold_ideology`, `hold_max_months`,
`hold_reason`) freezes `arc_months` at zero while the aggressor is off
`hold_ideology` and parks the arc with `hold_reason` once `hold_max_months`
held months pass, so a ladder whose premise is a regime change never fires into
the old regime. The support form (`hold_support`, `hold_support_min`,
`hold_support_focus`, `hold_max_months`, `hold_reason`) is for a premise that
is popular support, not a government. It stops the arc clock while the arc is
in `smolder`, the aggressor's support is not above `hold_support_min` (the
strict comparison a focus `available` uses) and `hold_support_focus` is not
completed. The first month either condition gives way sets
`global.sandbox_scenario_hold_passed`, and the hold is over for that arc: a
later drop neither stops nor resets the clock nor parks it. `hold_max_months`
held months park the arc with `hold_reason`. An arc already past `smolder` is
never held. Support is read once a month, at the arc tick. A pinned session
goes through the same hold and, once parked, stays parked with no repick, as
under the ideology form. The builder writes the condition as the scripted
trigger `sandbox_<key>_hold_passed`, so this form needs `key`; it rejects a mix
of the two forms, an incomplete set, an unknown ideology name, a threshold
outside 0 to 1 and a focus that is not in the aggressor's graph. Either form of
the hold needs the ladder content pair (its tick is where the rungs live). The
builder validates `gate.at_phase` as a
string but does not consume it: the generated derail arm only uses the `hold_*`
keys, and the `ideology`/`at_phase` pair is implemented by the generic
`$sandbox_check_flip_gate1/2` / `$sandbox_check_flip_gate_inv` macros in
`common/macros.hml`, which no shipped arc calls. A spec that relies on the pair
is authoring-only until a mod's catalog adds that call. The optional
gate `civil_war_max_months` (integer `>= 12`) replaces the default
12-month aggressor civil-war derail cap for this arc: the generated seed
stamps it into `global.sandbox_scenario_civil_war_max_months` on every
pick and repick, and the shared civil-war check in `common/macros.hml`
reads that global (values below the floor fall back to 12).

A held arc does not wait `hold_max_months` for a government that cannot come
any more: it ends at the next monthly tick with `path_closed` (user,
2026-12-28; ticket `scenario-engine-regressions/102`). Only the ideology form
has this, and only while the aggressor is off `hold_ideology`; with the right
government the arc goes on whatever is closed. What is tested depends on whether
this arc has had the government (`global.sandbox_scenario_had_government`, set
by the monthly tick, cleared at every draw and at every end of an arc):

- Not yet: `hold_focus` is closed, or the `hold_lost` trigger is true
  (`sandbox_<key>_government_closed()`). A fork behind `hold_focus` ends
  nothing, the government can still come.
- Had it and lost it: the path of the live variant is closed anywhere
  (`sandbox_<key>_variant_<v>_closed()`). A fork of the other variant ends
  nothing.

Only completed focuses count, a focus being taken can still be cancelled, and a
completed focus is never closed. The civil war of the path ends nothing: these
tests do not read it. `skip_if` is not part of them; it speaks for the draw, and
`sandbox_romanov_path_lost` is true as soon as the arc's own civil war starts.
In a save from before this rule the flag is unset, so the arc falls back to the
first, narrower test. A pinned arc ends like any other. The support form has no
such end: support can grow outside the path.

A third end needs no closed fork (issue 108): the arc has had the government,
lost it, and `hold_focus` is completed, so the focus cannot bring it a second
time. It logs `path_closed` as well. It waits while the aggressor is in a civil
war (`sandbox_in_civil_war()`), which may still bring the government back, and is
tested again at every monthly tick, so it ends the arc at the first tick after
that war if the government is still missing. No arc is exempted.

`hold_focus` per arc: `BRA_estado_novo`, `ENG_concessions_to_the_trade_unions`
(communism comes from the trade union referendum decision it unlocks; a union
chain that fails still waits `hold_max_months`), `FRA_commune_proclamation`,
`GER_die_letzte_verschwoerung`, `POR_march_on_lisbon`, `SAU_spread_islam_force`
and `SOV_the_hands_do` (the exile civil war).

The optional `grant` table is for a path focus that waits on story flags the
aggressor may never get on its own. The generated seed sets every one of
`flags` on the aggressor when the arc is picked (startup, repick or pin), except
those already set. If the arc derails before the aggressor has completed or
started `keep_if_started`, `gen_scenario_release_grants()` takes back the flags
the pick set; ignition and appeasement keep them. The hand-written tick must
call that function around `sandbox_scenario_check_derail()`, and the builder
rejects a spec set with a grant and no call, as well as a grant combined with a
hold gate. Arc 6 uses it to settle the abdication crisis: the marriage flag
opens `ENG_the_kings_party` and `ENG_edward_abdicating` keeps the abdication
event from firing.

## Ladder

The rungs are arc-relative: every arc counts `sandbox_scenario_arc_months` from
its own pick (a repick resets the clock to 0), and each spec sets its own
thresholds in `[ladder]`.

| Rung    | Phase | Fires at (`crises_at_month` / `peak_at_month`)                                                                                                                                                           | Releases                           |
|---------|-------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|
| smolder | 0     | month 0                                                                                                                                                                                                  | seed only                          |
| crises  | 1     | 10 (ENG arc 6), 12 (GER arc 1, ITA, JAP, CHI, COL), 14 (FRA arc 5, BRA, FRA arc 20, ENG arc 21), 16 (POL, SOV arc 4, HUN, PER, USA, GER arc 18, SOV arc 19, POR), 18 (YUG, TUR), 20 (ROM, SAU)           | crisis events (claims, incidents)  |
| peak    | 2     | 20 (ENG arc 6), 24 (GER arc 1, ITA, JAP, CHI, COL), 28 (PER, BRA, FRA arc 20, ENG arc 21), 30 (FRA arc 5, POL), 32 (SOV arc 4, HUN, USA, GER arc 18, SOV arc 19, POR), 34 (TUR), 36 (YUG, SAU), 40 (ROM) | ultimatums to targets, join offers |

There is no single template calendar: the values above are what the twenty-two
shipped specs declare (arcs 1-6 and Waves 1-2 arcs 8-23). GER / ITA / JAP sit
on the original 12-and-24 template (CHI and COL join them); ENG arc 6 runs
a compressed 10/20 while ENG arc 21 sits at 14/28; FRA arc 5 is 14/30 and
FRA arc 20 14/28; POL 16/30; SOV arc 4, HUN and USA 16/32; PER and BRA 16/28
and 14/28; YUG 18/36 (its regency focus is date-gated to 1938.09.06); ROM a
deep 20/40; TUR 18/34; GER arc 18 and SOV arc 19 at 16/32 and 16/32 by
variant; SAU 20/36 past its 1937.8.1 trunk gate; POR 16/32. The cartesian
calendar in
364-day months (36.1.1 / 37.1.1 / 38.1.1) is the same for a 12/24 arc.

**Peak gating.** The peak rung does not simply fire at `peak_at_month`. The
builder (`render_peak_gate()` in `core/tools/build_scenario_catalog.py`) emits
two arms per target variant, using that variant's own `peak_at_month`:

1. the AI completed the **last focus of the live path** (`path_tail()`, the focus
   last listed in the *first* `paths` entry whose `variants` names the live
   variant) - fires now;
2. the fallback: `arc_months >= peak_at_month + 12` - fires even if the tail was
   bypassed.

There is no human-aggressor arm: the pick never draws a human aggressor
(ADR-0009), so a rung for one would be unreachable.

A bypassed tail therefore stalls the arc to the fallback, which is why the
`docs/gdd/Scenarios Catalog.md` guidance is to put rarely-bypassed focuses last.
The peak counter (`sandbox_scenario_peak_months`) then runs for 12 months before
`peak_timeout` derails the arc (see "Lifecycle").

## Levers

**Rivals and antagonism**: the director seeds each aggressor-target pair as a
national rival at 65 (`$sandbox_seed_arc_rival(PREV, 65)` inside
`sandbox_seed_from_targets()`, which also writes `scenario_enemies[]` on **both**
sides so ignition is direction-agnostic). Rivalry is then injected through the
hand-written crisis and ultimatum events: the crisis option adds `+10` to a
named target, and each defied ultimatum adds `+15` to the defying target
(`$sandbox_add_rivalry_vs`). Rivalry is the main lever; no new AI code.

Slot rule of the seeding (both mods):

- Only a living target is written. A target in the aggressor's faction or its
  subject, or one that no longer exists (`$sandbox_count_dead_target`), takes no
  slot and evicts nobody; `scenario_enemies[]` is written for it all the same.
- A target that already is a rival, the ruler's slot 0 included, keeps its slot
  and is raised to 65 if it is below.
- Otherwise it takes a free national slot, else it replaces the national rival
  with the lowest `rivalry` among those that are not living targets of this arc
  (the replaced one gets the 24-month cooldown). A rival left from an earlier
  arc is protected only if it is a target of this one too.
- With both national slots held by living targets it gets no slot. Slots go in
  the order of the target list, so with three living targets and none in them
  beforehand the first two get the slots and the third gets none; a third target
  that already holds a slot keeps it, and only the first of the others gets one.

**Who is weighted**: every scenario focus weight (boost, `after`, suppress) tests
`is_live_scenario_driving_aggressor()`. A declared target keeps the weights of a
free game, also on the focuses of an arc of its own.

**Focus weights**: `$ai_scenario_focus_boost()` (x5, live aggressor only) is
spliced onto the arc's war focuses and the transitive ancestor closure of their
prerequisites, so the AI actually walks the war branch (the s10 lesson: a boost
behind an unboosted fork is dead). `boost_set()` in the builder computes the
closure and drops a mutually exclusive sibling when exactly one side of a fork
is a key focus. Which focuses each arc boosts is drawn per arc in
`docs/gdd/Scenarios Catalog.md`. Three more forms ride beside it:
`$ai_scenario_focus_boost_variant(N)` when a focus belongs only to specific
target variants (one modifier per such variant; `N` is its index among the
sorted keys of `targets`, the number the engine code stores, never the key
itself, because a variable reads a bare letter as 0), `$ai_scenario_focus_gate_after(FOCUS_ID)` with `factor(5)` when
the spec's path entry declares `after`, and `$ai_scenario_focus_suppress()`
(factor 0) for the spec's `suppress` list, so a wrong fork cannot win the AI's
pick even before the boost applies. When one aggressor carries more than
one wired arc (GER 1/18, SOV 4/19, FRA 5/20, ENG 6/21), every splice is
arc-scoped instead: `$ai_scenario_focus_boost_arc(N)`,
`$ai_scenario_focus_boost_variant_arc(N, V)` and
`$ai_scenario_focus_suppress_arc(N)` hold only while arc `N` is the live
scenario, so the two arcs never cross-talk (one arc's boost and the
other's suppress can coexist on the same focus; single-arc aggressors
keep the unscoped forms). Every boosted focus also gets
`$sandbox_log_sc_focus(FOCUS_ID)` in its completion reward, which is the only
evidence that the AI is actually walking the path.

**A focus that would make the aggressor a subject** (ticket 115) is in the
`suppress` list of its arc: a subject cannot drive an arc. Focuses the AI can
never take, focuses for a country that already is a subject, decisions, event
options and lost wars are not covered.

On every focus a wired arc needs, the builder also switches off the crossroad and
the MIC factor while the country drives that arc (ticket 111; rule in
"National Focuses.md", "Crossroad and MIC factors in a live scenario arc").

Focuses that would close an arc's own path are suppressed while the arc is live:

| Arc                    | Suppressed focus                          | Why                                                          |
|------------------------|-------------------------------------------|--------------------------------------------------------------|
| 3 militarist_japan     | `JAP_okadas_military_purge_speech`        | each closes a root of the path                               |
| 3 militarist_japan     | `JAP_the_unthinkable_option`              | each closes a root of the path                               |
| 3 militarist_japan     | `JAP_strengthen_civilian_government`      | each closes a root of the path                               |
| 3 militarist_japan     | `JAP_support_the_kodoha_faction`          | each closes a root of the path                               |
| 2 fascist_italy        | `ITA_defy_the_duce`                       | closes `ITA_culto_del_duce` and what stands behind it        |
| 2 fascist_italy        | `ITA_royal_intervention`                  | closes `ITA_culto_del_duce` and what stands behind it        |
| 19 romanov_russia      | `SOV_solidify_the_provisional_government` | closes `SOV_reconvene_the_zemsky_sobor`, the way of the path |
| 20 communist_france    | `FRA_assistance_treaty`                   | variant b: closes the last focus                             |
| 18 last_conspiracy     | `GER_found_the_new_german_state`          | closes the interim government                                |
| 18 last_conspiracy     | `GER_shake_off_the_fascist_yoke`          | the interim government asks that it is not completed         |
| 1 nazi_germany         | `GER_oppose_hitler_ww`                    | closes the whole path                                        |
| 1 nazi_germany         | `GER_kill_hitler`                         | closes the whole path                                        |
| 1 nazi_germany         | `GER_heed_von_neuraths_concerns`          | closes the path behind the Rhineland                         |
| 8 sanation_revanchism  | `POL_baltic_security`                     | excludes path focuses                                        |
| 8 sanation_revanchism  | `POL_lithuanian_ultimatum`                | excludes `POL_lithuanian_annexation`                         |
| 8 sanation_revanchism  | `POL_The_Baltic_Alliance`                 | variant b: closes the last focus                             |
| 22 arabian_expansion   | `SAU_introduce_the_constitution`          | variant b: excludes `SAU_seek_german_arms`                   |
| 22 arabian_expansion   | `SAU_maintain_international_neutrality`   | excludes `SAU_move_toward_german_alignment`                  |
| 22 arabian_expansion   | `SAU_ask_british_colonies`                | variant b: closes the last focus                             |
| 19 romanov_russia      | `SOV_dismantle_the_zemsky_sobor`          | closes `SOV_romanov_reconstruction`                          |
| 19 romanov_russia      | `SOV_japanese_overtures`                  | variant b: closes the last focus                             |
| 4 soviet_west          | `SOV_beaten_but_not_defeated`             | excludes an ancestor of the whole path                       |
| 4 soviet_west          | `SOV_offer_poland_protection`             | variant b: closes `SOV_demand_eastern_poland`                |
| 4 soviet_west          | `SOV_form_a_fifth_column`                 | excludes an ancestor of the whole path                       |
| 16 ottoman_restoration | `TUR_continue_the_policy_of_etatism`      | excludes `TUR_fully_integrate_the_is_bank`                   |
| 16 ottoman_restoration | `TUR_democratic_transition_focus`         | variant b: excludes an ancestor of the path                  |
| 16 ottoman_restoration | `TUR_back_the_traditionalist_cause`       | variant b: closes the last focus                             |
| 16 ottoman_restoration | `TUR_reapproachment_with_the_west`        | variant b: closes the last focus                             |
| fascist_america        | `USA_cult_of_washington`                  | variant a: closes the last focus                             |

`ITA_a_greater_purpose` stays open: it closes only the `ITA_divino_duce` branch, which the path of arc 2 does not use.
Arc 2 names the side of the Mediterranean fork in each path: `ITA_towards_a_greater_italy` in variant a,
`ITA_mare_nostrum_bba` in variant b.
`GER_oppose_hitler` stays open: it can never be taken (`allow_branch = always = no`).

Three paths are cut or eased so that the peak does not wait for a focus the AI cannot take:
- Arc 16 variant a ends at `TUR_reclaim_macedonia`: the suppression of `TUR_reconfigure_our_foreign_policy` closes
  `TUR_secure_the_iraqi_oil`. The peak ultimatum gives the casus belli against Iraq.
- Arc 17 ends at `BRA_domination_of_the_americas` in both variants. `BRA_guyana_crisis` and the attacks behind it
  weigh the targets together with their allies (ADR-0013) and can stay closed; the peak ultimatum gives the casus belli.
- Arc 19 variant b: with Vladivostok promised to Japan (`SOV_CSW_transfer_vladivostok_flag`),
  `SOV_pacify_the_rim` does not ask for state 408. Its reward builds in 408 only if SOV owns and controls it, at any
  time. Without the promise, in variant a and with no arc live it asks for 408, 409 and 657 as in The Road to 56.

**Join levers**: at peak the top `n` highest-scoring outsiders
(`scenario_join_scorer`, filtered by optional `joiners.require` flags; see
ADR-0005) get a bloc invitation (`joiners.invite_event`). The scored pool is
`global.countries`; the scorer's gates (score `factor(0)`) are self, human,
civil war, at war with anybody, leading a faction (a country alone in a faction
of its own leads it), in the aggressor's own faction, a subject of any country,
the aggressor's overlord, enemy ideology with the aggressor, a declared target
of the live arc (`global.sandbox_targets[]`), and the two `require` filters.
An arc may therefore find one candidate or none; it reaches its peak all the
same and sends only the offers it has. `Align with Revisionist Camp` does not
go through the scorer and keeps its own conditions. The scorer scores
divisions, industry (`scenario_join_industry`, snapshotted by
`sandbox_snapshot_join_industry()` before the sort), and the candidate's opinion
of the aggressor in three staircases, maxima 60/60/60. Accepting the invitation
gives mutual military access and the `scenario_ally` opinion modifier
(+40 vanilla / +80 Rt56) and logs `sc_join`; a joiner that is a member of
another faction leaves it first with `sandbox_honor_scenario_exit` set, so the
exit is Honor-free.
No faction is formed.

**Ultimatum casus belli**: a refused peak ultimatum must give the aggressor a
wargoal (`$create_wargoal(PREV, topple_government)` from the `hsd` stdlib
macro), or ignition waits on the AI's own war decision and can miss the
`peak_timeout`. Coverage is total across the shipped pool (arcs 1-6 and
8-23): every defied ultimatum in every arc event file carries
it on the defied option. Before issue 07 the GER/ITA/JAP arcs only added
war support and rivalry, which is the gap the acceptance runs below observed.

**Ultimatum stakes and `Appeasement`** (issue 08): `Submit` is no longer a bare
`-10%` war support, and its AI weight is `15` rather than `30`
(`$sandbox_submit_ai_chance`). The weight doubles only when defiance is
hopeless - the target fields under a quarter of the aggressor's divisions, holds
no faction of its own and has no major guarantor (`$sandbox_submit_hopeless`).
The threshold is a global (`global.sandbox_submit_cut`) stamped once per arc by
`sandbox_scenario_stamp_submit_threshold()` from the aggressor's own scope,
because an `ai_chance` modifier is a trigger body and cannot compute one; the
stamp runs at the top of each `sandbox_fire_<arc>_peak()`.

Each arc's `Submit` pays one of four prices, assembled from the
`$sandbox_submit_*` macros in core:

- **border**: the disputed states move to the aggressor
  (`$sandbox_submit_state`), each transfer guarded on `owns_state`. A target
  that lost the province to a third party keeps it, transfers nothing, and
  falls back to the concession spirit, so a `Submit` never resolves to a free
  click and no `transfer_state` ever names land the target does not hold.
- **puppet**: micro-states whose whole existence is the demand (`LUX`, the
  Baltic trio) are puppeted outright (`$sandbox_submit_puppet`). A target that
  already has an overlord takes the concession spirit instead, because
  `puppet` would quietly steal it.
- **power**: great powers and overseas targets (`ENG`, `USA`, `SOV`, `JAP`,
  `AST`, `MON`) keep their land and pay in industry and prestige
  (`$sandbox_submit_concessions`): the 365-day `sandbox_appeasement_concessions`
  spirit (`stability_factor -0.15`, `war_support_factor -0.20`), a fifth of
  the target's civilian factories (rounded) moved off-map to the aggressor,
  and every active guarantee the target holds on the aggressor's neighbours
  cancelled
  (`$sandbox_submit_drop_guarantees`).
- every arm ends with a mutual non-aggression pact (`$sandbox_mutual_nap`) and
  a `sc_submit` ledger entry (`$sandbox_submit_record`).

The industrial concession moves a fifth of the target's civilian factories,
rounded, rather than applying `cic_to_target_factor`: a `targeted_modifier` needs a literal `tag =` in the
idea definition and the aggressor is only known at runtime, which is exactly the
per-tag idea table ADR-0011 forbids.

When every live target of the active variant has yielded, the arc closes as
`Appeasement` rather than idling to `peak_timeout`. `$sandbox_targets_all_submitted`
tests the ledger against `global.sandbox_targets[]`, treating a target that no
longer exists or is already the aggressor's subject as satisfied - the same rule
the derail arm uses, so a half-annexed arc cannot disagree with itself. The check
runs from `$sandbox_submit_record`, so the arc closes in the event that produced
the last submission, and again in `sandbox_scenario_tick()` as a safety net.
`sandbox_scenario_check_appeasement()` (core) is only the gate; the per-arc body
is `sandbox_resolve_appeasement()` in each mod's catalog, beside
`sandbox_log_scenario_success()` and for the same reason (the news event id is
per-arc content). Resolution sets the phase to 3, raises
`sandbox_scenario_repick_pending`, logs `sc_appeased` + `sc_end <arc>_appeased`,
and fires that arc's settlement broadcast (arcs 1-6: `sandbox_news.13`-`.18`;
later arcs: their own settlement events in the same news file). `sc_success`
is deliberately not logged: an appeased arc is neither a war nor a derail.

A target's ledger entry is cleared at every pick and repick
(`global.sandbox_submitted_targets[].clear()`), so a stale entry from a previous
arc cannot make the next one look half-yielded.

**Variant-aware crises**: phase 1 is the rung that has to respect the rolled
target pair, because it is the first place the two variants diverge. Each
`crises` fire function tests its own variant's lead target (`GER` A `CZE` / B
`FRA`; `ITA` A `ENG` / B `YUG`; `JAP` A `CHI` / B `SOV`; `SOV` A `EST` / B
`POL`), and the matching crisis event's rivalry boost names that same tag. So a
variant whose own lead target is already gone raises no crisis, instead of
reading a dead variant-A tag or heating the wrong country. `napoleonic_france`
(`BEL`) and `monarchical_great_britain` (`IRE`) have one lead tag in every
variant and need no gate. Wave 1 arcs follow the same rule: lead-target
variants gate on their own lead (`USA` ENG/JAP, `ROM` BUL in both variants
so no gate is needed beyond BUL existing, `CHI` PRC/MAN), and
common-target arcs (`POL` LIT, `PER` AFG, `YUG` BUL) raise their crisis
whenever the shared lead target stands. Wave 2 arcs follow the same rule
(GER arc 18 SOV/ITA, SOV arc 19 CAN/MAN, FRA arc 20 ENG/ITA, ENG arc 21
GER/USA; `TUR` GRE and `BRA` BOL are common to both variants).

**Target routing in `nazi_germany`**: `.2` and `.3` are no longer shared by two
capitals. Each of the four targets has its own event and its own prose -
`CZE` Prague and the Sudetenland, `POL` Warsaw and the Corridor, `FRA` Paris and
Alsace, `ENG` London and a free hand on the continent - with ids `.2`/`.3` for
variant A and `.6`/`.7` for variant B. The peak dispatcher picks the pair that
matches the variant, so no target ever reads another capital's text.

**World broadcasts**: each arc fires one world `news_event` (`major = yes`) at
the `crises` rung and one at `peak`, from the same fire function that releases
the rung - so a rung that fires at all broadcasts exactly once, and the two
broadcasts sit before any resolution. The prose is diegetic: capitals, fleets
and frontiers, never the director, the arc key or the target variant
(`CONTEXT.md`: Crisis). Wording that differs by variant lives in the event's
conditional `desc: text(...) trigger:` blocks, and single-variant arcs
(`napoleonic_france`, `monarchical_great_britain`) use a plain `desc(...)`. The
events live in `events/99_sandbox_scenario_news.hsl` (`sandbox_news.1`-`.72`
in this mod; the Rt56-only arcs use the 55-72 range, see the schema note on
shared localisation numbering).

**Overlords and subjects** (ticket 116): at the peak a declared target that is a
subject of another declared target gets no ultimatum; its overlord answers for
both. `sandbox_record_covered_targets()` asks who is whose subject once, from
`sandbox_scenario_stamp_submit_threshold()`, before the first ultimatum, and
keeps the pairs in `global.sandbox_covered_targets[]` / `sandbox_covered_by[]`
until the next pick. A chain of declared targets goes to the top one. A subject
of a country outside the arc keeps its own ultimatum, as does one whose overlord
is at war with the aggressor and so is not asked.

A human player is treated like any other country, on either side (user decision,
2026-12-29): a human subject gets no ultimatum of its own and its overlord
answers for it.

- The overlord submits: it pays its usual price, and each covered subject counts
  as submitted (`sc_submit yielded_by_overlord`) without paying or signing
  anything. The weekly pass skips it like any submitted target, and an arc with
  every target submitted ends as an appeasement in the same event.
- The overlord defies: each covered subject's pact with the aggressor ends and
  the aggressor gets the same war goal on it. The subject gets no war support or
  rivalry of its own.

The ultimatum says so (ticket 117): every ultimatum description ends with
`[GetSandboxBoundSubjects]`, which is empty unless the recipient covers a
declared target, and then names the one or two subject states ("The answer will
also bind the subject state: ..."). The record sets `sandbox_bound_count`,
`sandbox_bound_1` and `sandbox_bound_2` on each declared target for it. A new
ultimatum ends its description the same way, in all ten languages.

Each send in a `sandbox_fire_<arc>_peak()` carries
`not <TAG> in global.sandbox_covered_targets[]`; a new arc's sends need it too.
The `sc_target` line of a covered subject reads `overlord_answers`. A subject of
a declared target's subject through an undeclared country is not covered.

**War goals after a submit** (ticket 118): a submit takes back every war goal of
the aggressor, of any type, on the target that yields and on each subject that
yields with it (`$sandbox_take_back_wargoal(submit)` in
`sandbox_submit_record()`, before the appeasement check), for an AI and a human
alike. While the arc is live the weekly pass of an AI aggressor also takes back
a war goal it gets on a submitted target later, for example from a path focus
(`sandbox_take_back_arc_wargoals()`); a human aggressor keeps such a later one.
After the arc ends nothing more is taken back. Not touched: war goals of other
countries, war goals on a target that defied, and a target at war with the
aggressor. A justification in progress is not a war goal and goes on; if it
completes while the arc is live, the weekly pass takes the AI aggressor's war
goal. Telemetry: `sc_wargoal_removed <submit|weekly>` and `sc_wargoal_kept` when
the war goal is still there after the attempt.

## Lifecycle

The `sandbox_scenario_phase` value is `0` smolder, `1` crises, `2` peak, `3`
ended. `sandbox_scenario_tick()` runs monthly and, unless the arc is already
parked, increments `sandbox_scenario_arc_months` and then calls two ignition and
derail checks before the per-arc tick functions.

**Ignition**: any war between declared scenario enemies, in either direction,
detected at declaration (`on_declare_war` -> `sandbox_scenario_ignite()`, which
only tests that `FROM` is in `scenario_enemies[]`) or by the monthly ongoing-war
sweep (`sandbox_scenario_check_ignite_by_war()` -> `sandbox_ignite_if_at_war()`,
which walks target slots 0-3 in the aggressor's scope). Ignition sets the phase
to 3 and logs `sc_ignite` + `sc_success` + `sc_end` with an `<arc>_war` label.
Either path ends the session's arc, so either path repicks: the sweep is caught
by the tick's own phase snapshot, and a declaration raises
`sandbox_scenario_repick_pending` for the next tick to consume.

**Derail** parks a dead arc at phase 3. `sandbox_scenario_check_derail()` first
runs `sandbox_scenario_check_civil_war_derail()` (12 consecutive months of
`sandbox_scenario_civil_war_months`, reason `aggressor_civil_war`), then
`$sandbox_check_peak_timeout()` (12 consecutive months at phase 2, reason
`deterred` when `global.sandbox_scenario_all_restrained == 1` across every live
declared target, otherwise `peak_timeout`), then the per-arc generated derail arm. The generated arms cover
the aggressor no longer existing (`<agg>_gone`), the aggressor having capitulated
(`<agg>_capitulated`), the aggressor being a subject (`<agg>_subject`, see
"Defeat of the aggressor" below), and two target arms per variant:
`targets_gone` when no declared target exists, and `targets_neutralized` when
every target is gone, a subject of the aggressor, or in its faction. A spec's
`gate` table adds one more: the hold parks the arc with `hold_reason` after
`hold_max_months` held months (off the required ideology, or short of the
required support in `smolder`), and the
`ideology`/`at_phase` pair (via `$sandbox_check_flip_gate1/2` and
`$sandbox_check_flip_gate_inv`) parks it when the aggressor is on the wrong
ideology at the given phase. No shipped spec uses the flip pair today; the
generic macros are ready for it.

When the phase crosses from `< 3` to `3`, `sandbox_scenario_maybe_repick()` runs.
The gate lives in `sandbox_scenario_tick()`, which snapshots the phase before
the ignition sweep and the derail dispatcher can move it, then repicks once if
the phase came out at 3 (issue 01). The dispatcher does not repick on its own:
it only decides whether the arc dies, so an ignition and a derail reach the same
gate. An ignition from `on_declare_war` happens outside the tick and has no
snapshot to compare against, so it raises `sandbox_scenario_repick_pending`,
which the next tick consumes for the same repick.
On a random session the repick appends the arc to `global.sandbox_derailed_arcs[]`,
clears every country's `scenario_enemies[]`, and rolls a fresh arc over the
eligible, never-derailed ids (equal weights, like the initial pick; ids 1-6
and 8-23 ship, 7 remains the parked USA draft and is never offered, and
DLC-gated arcs join only when their DLCs are owned). Nothing eligible
logs `sc_repick none_eligible` plus a `sc_repick_detail` line naming the
`country_exists` flags. Pinned sessions (`sandbox_scenario_pin == 1`) go quiet:
the phase stays 3 and nothing is repicked.

Decision (2026-12-20): `none_eligible` is final for the session. A repick runs
only when an arc ends, so once the pool is empty no arc runs again, even if an
arc becomes eligible later (for example once its aggressor's war with a target
is over). A vanilla session run to mid-1950 hit `none_eligible` in April 1943
and ran no arc after it; this was reviewed and kept. Do not add a periodic retry
without revisiting this decision.

### Defeat of the aggressor

An arc that has not reached its war ends at the next monthly tick when its
aggressor lost (issue 108). The three arms run before the hold, so a beaten
aggressor that also lost its government logs the defeat.

- It capitulated at any time since the draw. `has_capitulated()` is false again
  after a peace, so `on_capitulation` sets
  `global.sandbox_scenario_capitulated` for the live aggressor
  (`sandbox_scenario_note_capitulation()` in core). A target's capitulation does
  not count: the hook tests `is_live_scenario_driving_aggressor()`. Every draw
  and every end of an arc clears the flag. The reason is `<agg>_capitulated`.
- It is a subject of another country: `<agg>_subject`.
- It lost the government of the hold with `hold_focus` completed (above).

A civil war of the aggressor is not a defeat. The hook records nothing while the
aggressor is in an engine civil war, nor when the winner is another side of one,
because it cannot tell which war was lost. The monthly `has_capitulated()`,
`_gone` and civil-war-cap arms still apply. One gap is left: a defeat by a
foreign country during the aggressor's own civil war, with a peace before the
tick and without the aggressor becoming a subject, ends nothing.

A country that capitulated before the draw and is free again can still be drawn.

### Force assessment, buildup, and restraint

While an arc is active (`smolder` through `peak`), `sandbox_update_force_assessment()`
runs at `on_startup` and monthly on the host chain before `sandbox_scenario_tick()`.
For the live Aggressor, `sandbox_update_aggressor_force_assessment()` computes an
exact pairwise Offensive vs. Defensive coalition ratio against each live declared
target in `global.sandbox_targets[]`, resolving overlapping allies or
`global.sandbox_joiners[]` members that also guarantee or ally/subject the target
by `is_honored_leader()` (Honorable -> Defensive coalition; non-Honorable ->
Offensive coalition):

- **Scenario buildup**: generic (non-per-tag, ADR-0011) `ai_strategy`
  `sandbox_scenario_buildup` activates whenever `global.sandbox_scenario_buildup == 1`
  (`pair_off < 1.2 * pair_def` against any live target), applying
  `force_build_armies = 100`, `ai_wanted_divisions_factor = 50`, and
  `added_military_to_civilian_factory_ratio = 50`.
- **War-declaration restraint**: `core/tools/build_scenario_catalog.py` emits
  per-target `ai_strategy` blocks (`sandbox_restraint_<TAG>`) into
  `common/ai_strategy/99_sandbox_scenario_restraint_gen.hsl` for every target tag
  declared in `docs/scenarios/*.toml`. When `pair_ratio < thr` (where `thr` is
  `1.0` in `smolder`, `crises`, and `peak` month 0, decaying linearly to `0.75`
  by `peak` month 12), the target carries `sandbox_scenario_hold` and the
  strategy applies `declare_war = -2000` and `conquer = -200` (cancelling Rivals
  Feud `conquer = 100`) while leaving `prepare_for_war = 100` intact.
- **War-goal hold**: the live AI aggressor also declares war on no other country
  on which it holds a war goal, whatever gave the goal, while it is weaker than
  that country's coalition (same arithmetic and `thr` as for a target). There are
  no country lists, so state owners, open sets, breakaways and dynamic tags are
  covered. The builder emits one reversed block per aggressor
  (`sandbox_war_goal_hold_<TAG>`): `enable` runs in the held country and the
  `declare_war` and `conquer` values land on the aggressor. The hold is the
  default, so it needs no monthly pass to start; the monthly assessment lifts it
  with `sandbox_scenario_war_allowed` on a country the aggressor is strong enough
  for, so a strong aggressor may wait up to a month. A war already being fought,
  a defensive war, a call to arms and a human aggressor are not affected. These
  countries are no targets: they count for neither the draw, the derails, the
  success, the rivalry seeding, the buildup nor `deterred`. A war goal that
  expires while held is lost. Poland in arc 1 with the targets FRA and ENG is
  held too: a weak Germany no longer reaches that war through the guarantees for
  Poland, and the arc may end without a war.
- **No pact inside a live arc** (ticket 113): the AI of the aggressor keeps no
  non-aggression pact with an AI declared target. The AI did not obey
  `diplo_action_desire` / `diplo_action_acceptance` strategies for pacts (a game
  log shows a pact signed with both in force), so there are none: the weekly
  pass of the aggressor (`sandbox_end_arc_pacts()`) ends a pact signed during
  the arc, within a week, and releases both sides, so nobody pays Honor (cause
  `arc_pact`). "Signed during the arc" means not among the pacts recorded at the
  pick (`sandbox_record_arc_pacts()`, after `sandbox_seed_actors()`). Not
  touched: a pact older than the arc, the pact the `Submit` option signs
  (`global.sandbox_submitted_targets[]`), a pact with a human on either side,
  pacts with a joiner and pacts between two targets. A pact of a focus or event
  outside the arc's path is ended like any other. A save made before this rule
  has no record and keeps its pacts until the next pick. The `Defy` option of
  every ultimatum ends a pact in force with the defying target before it creates
  the war goal (`$sandbox_end_pact_on_defy`, see "Honor System.md",
  "Obligations ended by a script"). A new pact of the live aggressor with a
  declared target is logged as `honor_arc_pact_signed`; one that is still in
  force after the attempt to end it as `honor_arc_pact_end_failed`, and it is
  tried again the next week. `NAP_UNBREAKABLE_MONTHS` is 12; whether it also
  binds a script is not verified.
- **Deterred derail**: if the arc reaches `peak_timeout` while every live
  declared target is restrained (`global.sandbox_scenario_all_restrained == 1`),
  `sandbox_log_peak_timeout_actor()` logs `sc_derail deterred` and `sc_end deterred`
  instead of `peak_timeout`, and random sessions repick normally.

## Hooks and telemetry

All hooks live in the core skeleton `core/common/on_actions/99_sandbox_core_on_actions.hsl`, copied into each mod as the generated `common/on_actions/99_sandbox_on_actions.hsl`; per-arc tail hooks are generated into `common/scripted_effects/99_sandbox_arc_hooks.hsl` by `tools/extract_arc_hooks.py`.

- Tick: selection one hour after `on_startup` (`sandbox_scenario_start.1`, queued on HAI, so `months_elapsed` and `tyranny_home` are set before `sc_pick`) plus `on_monthly`.
- Monthly host chain: `on_weekly` and `on_monthly` run per country, so the global upkeep runs in exactly one host country (`sandbox_is_host`). HAI is primary; if HAI does not exist the chain falls through GER, SOV, JAP, ITA, ENG, USA, and finally `sandbox_arc_tick_hosts` (the per-mod trigger, never true in vanilla, FRA-then-HUN in Rt56). The host runs the weekly civil-war recount, backing sweep and `cw_pulse`; monthly it advances `global.sandbox_host_months` and runs `sandbox_civil_war_cooldown_tick()`, `sandbox_cw_backing_monthly()` and the scenario tick. After the host changes, the new one stays idle until 7 days (weekly steps) or 31 days (monthly steps) have passed since the last run, so no step runs twice; one period may pass without a run.
- Weekly: `sandbox_arc_on_weekly()` (`pass` in vanilla) for extra fuse retries.
- Reactions: `on_declare_war` (`sandbox_scenario_ignite()`), `on_wargoal_expire` (`sandbox_arc_wargoal_expire_hook()`, gated on `sandbox_scenario_phase < 3`). The scenario director has **no** `on_annex` / `on_join_allies` / `on_join_faction` hooks: derail detection is entirely monthly (`sandbox_scenario_check_derail()`); `on_capitulation` only records the defeat that pass reads, and the join lever is tracked by the invitation event's own `sc_join` line, not by a faction hook (no faction is formed).
- Telemetry: `sc_pick`, `sc_rolls`, `sc_variant`, `sc_seed`, `sc_phase`, `sc_crisis`, `sc_target`, `sc_power`, `sc_goal`, `sc_justify`, `sc_goal_end`, `sc_war_hold`, `sc_focus`, `sc_offer`, `sc_ignite`, `sc_success`, `sc_join`, `sc_join_call_accept`, `sc_join_call_shirk`, `sc_end`, `sc_derail`, `sc_repick`, `sc_skip`, `sc_skip_targets`, `sc_skip_capitulated`, `sc_skip_subject`, `sc_skip_civil_war`, `sc_skip_tree`, `sc_skip_usa_rule`, `sc_skip_advisor_slots`, `sc_usa_line`, `sc_submit`, `sc_appeased`, `sc_wargoal_removed`, `sc_wargoal_kept`. Per-actor lines are gated on `is_scenario_actor` (aggressor or a declared target), so an unrelated country's focus does not pollute the arc.
- `peak_timeout` is the one derail reason whose line is emitted by the mod, not by the shared macro: `sandbox_check_peak_timeout()` cannot scope into the aggressor, so it calls `sandbox_log_peak_timeout_detail()`, which each mod defines (the same contract as `sandbox_log_scenario_success()`). The line carries `ai=0/1`, `alive=N` (declared targets still in the world), `wgo=N` (of those, how many the aggressor holds or is justifying a wargoal against) and the four `t0..t3` tags, so a timeout reads without the `sc_goal` history. That separates the three cases: `ai=1` a human taking its time, design-compliant; `ai=0 wgo>0` levers that produced goals nobody pressed; `ai=0 wgo=0` ultimatums that never landed. Core must NOT also emit a generic pair - that would print two lines per timeout (`.scratch/scripts/check_peak_timeout_detail.py` guards both directions).

The `#sandbox` gate is `sandbox_log_scenarios`, raised by default in `on_startup` (it is the only system whose log gate is up out of the box). `sc_crisis` and `sc_join` are emitted from the arc events in `events/`, everything else from the effect files.

Both options of a crisis event (`sandbox_<arc>.1`) write an `sc_crisis` line: `sc_crisis <arc>_crisis` when the aggressor takes the crisis and `sc_crisis <arc>_crisis_declined` when it refuses it. A log with neither line means the event did not fire (`.scratch/scripts/check_acceptance_static.py` guards both options).

### Sampling cadence

A recurring state is sampled on a schedule; a transition is logged when it
happens. The s7 diagnostic package follows this rule:

| Line          | Cadence                                                                  |
| ------------- | ------------------------------------------------------------------------ |
| `sc_power`    | monthly per live actor                                                   |
| `sc_balance`  | monthly per live declared target (off, def, ratio, thr, buildup, hold)   |
| `sc_war_hold` | monthly per non-target war goal (off, def, ratio, thr, hold)             |
| `sc_goal`     | monthly per declared pair with a held wargoal or an active justification |
| `sc_justify`  | monthly per declared pair with an active justification                   |
| `sc_goal_end` | on wargoal expiry (transition)                                           |

`sc_justify` used to ride the daily justification pulse (one line per day per
justification); since issue 15 it is a monthly sample like the rest of s7, so
a long justification costs lines per month, not per day.

### Telemetry label convention

`sc_goal` and `sc_justify` carry one label per aggressor/target pair, always
`<aggressor>_on_<target>` in **lowercase** (`ger_on_cze`, `ita_on_eng`). Both
label sets are generated from the arc specs into `99_sandbox_scenarios_gen.hsl`
and checked by `build_scenario_catalog.py --check`, so `sc_goal` and
`sc_justify` cannot drift apart.

- `sc_goal` logs wargoals in **both** directions, so it also holds
  `<target>_on_<aggressor>` labels (`cze_on_ger`); `sc_justify` only covers the
  aggressor's justifications.
- Every target tag in a label must be a real tag the arc seeds
  (`sandbox_set_targets`). Romania is `ROM`, never `ROU`.

### Join lever

The lever sends `sc_offer` to the top-N pool candidates (`joiners.n`, default 2). Accepting is
Honor-free (`sandbox_honor_scenario_exit`), grants **mutual military
access** with the aggressor and the `scenario_ally` opinion modifier (+40
vanilla / +80 Rt56), and logs `sc_join`. **No faction is formed.** Making the
aggressor a faction leader locks it out of its own war focuses, several of which
require `is_in_faction = no` (`ITA_pact_of_steel`, `ITA_italy_first`,
`GER_integrate_czechoslovakia`, `JAP_sea_pressure_siam`); an observer session
showed Italy reaching `ITA_foreign_affairs` and then stalling for six years,
unable to open the `italian_irredentism` path to war.

The invitation event's own trigger re-checks `is_ai(yes)` and
`not is_in_faction_with(<aggressor>)`, so a candidate that joined the
aggressor's faction between the sort and the event simply gets no invitation.
The leader and war gates are not repeated there. The sort and both offers run in
one effect with no delay, and the only thing in between is the other
candidate's answer: it is not a leader, so it leaving its faction neither makes
anybody a leader nor starts a war.

**Alignment ledger** (issue 09). Accepting an invitation runs
`$sandbox_joiner_enroll(<aggressor>)` in the joiner's scope: `THIS` is appended
to `global.sandbox_joiners[]`, access is granted **both ways**, the
`scenario_ally` opinion is written **from both sides**, and the same mutual
non-aggression pact the ultimatum `Submit` price signs (`$sandbox_mutual_nap`)
is concluded. A country already in the ledger is not appended twice, so the AI
invitation and the human `Align with Revisionist Camp` lever cannot duplicate an
entry. The ledger is cleared on `on_startup`'s pick and on every repick, beside
`global.sandbox_submitted_targets[]`, so a joiner of an ended arc can never be
called into a later arc's war.

**Call to arms at `Ignition`** (issue 09). Both ignition paths -
`sandbox_scenario_ignite()` on a declaration and `sandbox_ignite_if_at_war()` on
the monthly sweep - call `sandbox_join_call_broadcast()` immediately before they
log the arc's end. The function enters the aggressor's scope from
`global.sandbox_aggressor` and sends `sandbox_join.1` to every ledger entry that
is alive, not capitulated, not already at war with the aggressor, and not
already fighting one of the declared targets (that joiner has answered on its
own). Firing the event from the joiner's own scope makes the aggressor the
delivered event's `FROM`, the same direction `sandbox_feud_alert()` uses.

Two options, and the Honor accounting is in the effects
(`sandbox_joiner_accept` / `sandbox_joiner_shirk`), not in the event:

- **Honor the alignment** joins via `add_to_war { targeted_alliance = <aggressor>
  enemy = <the declared target the aggressor is fighting> }`, so the joiner
  enters the whole war and not just that front. The charge follows the promise
  broken, hardest first: `-50` for a non-aggression pact, `-40` for a guarantee
  the joiner holds, `-50` for an alliance (`honor_join_call_break_*`). A joiner
  with no promise to the victim earns `+10` (`honor_join_scenario_call`). The
  relation tests run in the joiner's scope with the target as `PREV`, which is
  the direction that costs Honor: `has_guaranteed(PREV)` there is the promise
  the joiner gave.
- **Stand aside** strips `scenario_ally` in both directions, pays
  `-15` (`honor_shirk_scenario_pact`), and logs `sc_join_call_shirk`. The access
  and the pact signed at the peak stay: they were the price of the invitation,
  not a promise to fight.

`honor_answered_call` is stamped before the join, so the engine's own
`on_join_allies` hook does not pay a second `+10` for a war that was already
priced here - the same "once per war" ledger the guarantee path uses.

The AI weight is the spec's Honor rule: `sandbox_join_call_betrays_friend()`
is true when a declared target is an ally, a guaranteed country or a pact
partner of the joiner, and an `is_honored_leader()` joiner weights acceptance at
`factor = 0` (and standing aside at `factor = 4`) in that case. A dishonorable
leader takes the call whatever it promised, which is exactly what its `-50` /
`-40` buys.

### Human crisis intervention (issue 09)

Two `sandbox_statecraft` decisions let a human third party take a side while an
arc is at `crises` or `peak`; ADR-0009 is untouched, because the human is acting
on a crisis the director started, never being rolled as its aggressor.
`is_scenario_third_party()` gates both: sandbox on, `is_ai(no)`, phase 1-2, the
human is not `global.sandbox_targets[]` and not the driving power.

| Decision | Cost | Gate beyond the third-party one | Effect |
|---|---|---|---|
| `Align with Revisionist Camp` | 50 PP | `sandbox_crisis_align_open()` | `$sandbox_joiner_enroll(<aggressor>)` - the AI invitation's exact terms, so the same `Ignition` call to arms follows |
| `Guarantee Crisis Target` | 25 PP | `sandbox_crisis_no_guarantee_yet()` and not enrolled | `give_guarantee(FROM)` over `target_array = global.sandbox_targets` |

`Align with Revisionist Camp` is also closed to a human already at war with the
driving power, one whose government is the aggressor's enemy ideology, and one
that guarantees a threatened country - a promise to a victim and a seat in the
attacking camp cannot both be held. The guarantee test walks
`any_guaranteed_country`, bounded by the human's own promises, rather than the
world; the menu for `Guarantee Crisis Target` binds to the two declared slots and
filters out a target already guaranteed or already fought.

Both decisions write the per-arc lock-out ledger: `sandbox_crisis_arc` stores
the arc id the act belongs to and `sandbox_crisis_side` which of the two was
played (1 = align, 2 = guarantee). Aligning greys out both levers for the rest
of that arc. Guaranteeing greys out only the alignment - a promise to one victim
already rules out a seat in the attacking camp, but the second threatened
country of the same arc can still be promised protection, which is the
decision's own per-target state. `sandbox_crisis_levers_free` and
`sandbox_crisis_no_guarantee_yet` compare the stored id against
`global.sandbox_scenario`, so a repick makes both available again with no reset
sweep over the world. The variables are seeded to `0` at country init.

## Acceptance checklist

Log-first. Observer sandbox. Tick only when the grep holds.

- [ ] Startup: exactly one `sc_pick` naming one pool arc, plus one `sc_variant`.
- [ ] Ladder phases logged on schedule: `sc_phase smolder`, `crises`, `peak`.
- [ ] At peak each target logs one `sc_target` status line.
- [ ] Ignition: `sc_ignite` + `sc_success` + `sc_end` when a war fires between
  declared enemies (direct or ongoing).
- [ ] Derail: `sc_derail` + `sc_end` with a reason; random repicks.
- [ ] No `error.log` lines attributable to scenario files.
- [ ] Every defied peak ultimatum leaves the aggressor holding a wargoal
  against the defying target (`sc_goal <aggressor>_on_<target>`).
- [ ] A variant-B session in `nazi_germany` / `fascist_italy` raises its
  `crises` event even with `CZE` / `ENG` gone, and the rivalry boost lands on
  the live variant's lead target (`FRA` / `YUG`).
- [ ] Every ultimatum names its own capital and frontier (Prague/Sudetenland,
  Warsaw/Corridor, Paris/Alsace, London/free hand).
- [ ] One world news broadcast at `crises` and one at `peak`, no third before
  the arc resolves, and no internal term ("scenario", "arc", "variant") in the
  broadcast text.
- [ ] No `Submit` anywhere pays only war support: each transfers states, puppets
  the target, or applies `sandbox_appeasement_concessions` plus a pact, and a
  target whose disputed provinces are gone gets the spirit rather than nothing.
- [ ] An arc whose every live target submits within one peak closes the same
  event: `sc_appeased` + `sc_end <arc>_appeased`, `phase = 3`, one settlement
  `news_event`, and a repick on a random session - never `sc_derail` and never
  `peak_timeout`.
- [ ] An arc with one `Defy` and one `Submit` stays at `phase = 2` and the
  aggressor presses its wargoal against the defying target.
- [ ] Accepting a peak join offer creates no faction before `Ignition`, so the
  `is_in_faction = no` focuses stay open, and the joiner lands in
  `global.sandbox_joiners[]` with access and a pact on both sides.
- [ ] On `Ignition` - from a declaration and from the monthly sweep alike - every
  live ledger member gets `sandbox_join.1` and, on acceptance, is in the war via
  `add_to_war` (`sc_join_call_accept`).
- [ ] A joiner bound by a pact or a guarantee to the victim pays `-50` / `-40`
  on accepting, a joiner with no promise earns `+10`, and an Honorable or
  Righteous joiner facing a friend refuses and takes the `-15` shirk path
  (`sc_join_call_shirk`).
- [ ] A human third party sees both crisis decisions at phases 1-2 and, having
  picked one, cannot pick the other for the rest of that arc.
- [ ] A repick clears `global.sandbox_joiners[]`, so no joiner of an ended arc is
  called into a later arc's war.
- [ ] Wave 1 arcs 8-15 pick, roll variants and reach peak on their own ladders
  (ROM 20/40 and YUG past its 1938.09.06 regency gate included); arc 7 never
  picks.
- [ ] Wave 2 arcs 16-23 pick, hold on their regime gates, stamp their
  `civil_war_max_months` caps (18 for arcs 18/20, 24 for arc 19) and reach
  peak on their ladders (SAU past its 1937.8.1 trunk gate included).
- [ ] Second arcs (GER 18, SOV 19, FRA 20, ENG 21) never fire the first
  arc's boosts or suppresses: every splice in `germany.include`,
  `soviet.include`, `france.include` and `uk.include` is arc-scoped.
- [ ] A DLC-gated arc (10 HUN `Gotterdammerung`, 11 PER
  `Graveyard of Empires`, 14 COL / 17 BRA / 23 POR `Trial of Allegiance`,
  16 TUR `Battle for the Bosporus`, 19 SOV `No Step Back`, 21 ENG
  `Man the Guns`) never appears in `sc_pick` without its DLC owned, and
  pinned picks still work for it.
- [ ] Every shipped arc id (1-6, 8-23) has a game-rule pin option, a pin
  trigger, a settlement broadcast and a defied-ultimatum wargoal; `ROM` is
  spelled `ROM`, never `ROU`, in labels.

Observer note (first vanilla session, `italian` / variant a / YUG+GRE): phases
ran on schedule, the chosen variant was honoured, and the join lever fired
(`sc_offer` -> `sc_join`). The arc then hung at peak for a full year with no
`sc_ignite`, `sc_success` or `sc_derail`: both ultimatums were defied and the
defy option only adds war support, so ignition depends on the AI justifying on
its own. The betrayal exemption (F1) and the `sc_justify` / `sc_goal_end` /
`sc_focus` telemetry were missing from the vanilla port and are now wired. The
resulting gap - a peak that outlives the ladder undetected - is now closed by
`$sandbox_check_peak_timeout()` (12 months at phase 2 derails with
`peak_timeout`).

Observer note (second vanilla session, `japanese` / variant a / CHI+PHI): the
new `sc_focus` telemetry showed Japan completing **zero** war focuses over four
years while the arc sat at peak. Cause: the port boosted only the war leafs and
one or two roots, so nearly every leaf sat behind an unboosted prerequisite
(the ideological fork `JAP_sea_purge_the_kodoha_faction` XOR
`JAP_revere_the_emperor_destroy_the_traitors` for Japan, the Africa path for
Italy, `reorganize_the_wehrmacht` for Germany, `the_comintern` for the USSR,
`no_further_appeasement` for Britain, `intervention_in_asia` for the USA). The
AI never commits to the gate, so the leaf is never *available* and the boost on
it does nothing. The ancestor closure is now computed by `boost_set()` in
`core/tools/build_scenario_catalog.py` and spliced by the same generator that
emits the boost, and `sc_focus` logging was extended to match, so a dead gate is
visible in the log rather than silent. The standalone `boost_focus_ancestors.py`
helper no longer exists in this tree.

Observer note (third vanilla session, `japanese` -> `axis` repick): the peak
timeout worked as designed. Japan held at peak from 1938.1, both ultimatums were
submitted, the join lever fired (GER and SOV joined), and on 1939.1 the arc
derailed with `sc_derail peak_timeout` and repicked to `axis`. The axis arc then
compressed its ladder (crises and peak on consecutive ticks) and reached peak
with CZE/POL ultimatums and JAP/HUN joiners within a month. `sc_focus` showed
zero lines: the gate `is_scenario_actor` called the aggressor branch without
parentheses, so the compiler dropped it and only targets could log; fixed.

l10n note: `99_sandbox_l_english.yml` must stay UTF-8 **with BOM**. HOI4
silently drops a localisation file without it, and every string falls back to
its raw key (the leader-personality tooltip is the tell). The event-key
generator writes with `utf-8-sig` for this reason. Separately, every key the
engine points at must exist: the `scenario_ally` opinion modifier was missing
and surfaced as a raw key in the diplomacy tooltip. Game-rule
`option = sandbox_<arc>` ids are not l10n keys and need no entry.

## Second iteration (specified in `.scratch/salient-mechanics/spec.md`)

- **Ultimatum stakes and `Appeasement` outcome**: shipped with issue 08. Real state transfers or concession spirits on every `Submit` (base AI weight 15, doubled only against a hopeless target), and a fully yielded arc closes as `Appeasement` (`sc_appeased` + `sc_end`, phase 3, repick) with its own settlement broadcast. The `Defy` wargoals, the variant-aware `crises` functions and the split `nazi_germany` ultimatum texts shipped with issue 07 (see "Ultimatum casus belli", "Variant-aware crises", "Target routing in `nazi_germany`" and "Ultimatum stakes and `Appeasement`" above).
- **`Join lever` war entry and Honor conflict handling**: shipped with issue 09.
  Peak joiners are tracked in `global.sandbox_joiners[]` (bilateral `scenario_ally`, mutual access, mutual pact, still no pre-war faction) and called into the war at `Ignition` through `sandbox_join.1` (`+10 Honor`, the `-50` / `-40` betrayal charge when the victim was a friend, or `-15 Honor` for shirking).
- **Human crisis statecraft (ADR-0010)**: shipped with issue 09. `Align with Revisionist Camp` and `Guarantee Crisis Target` let a human third party take a side at phases 1-2, with a per-arc lock-out between them (keeping ADR-0009's rule that humans are never picked as random aggressors). The diegetic `crises` and `peak` `news_event`s shipped with issue 07; the `Appeasement` broadcast follows the outcome in ticket 08.
- **World crisis header block (issue 04, both mods)**: `GetSandboxStatecraftCrisis` renders only while `global.sandbox_scenario > 0` and `1 <= global.sandbox_scenario_phase <= 2`, so a session that never picked an arc and the `smolder` phase both stay silent. It prints the aggressor, the threatened targets and the stage in diegetic wording - `tension is rising, no shot fired yet` at `crises`, `the ultimatum stands, war may follow` at `peak` - and never names an internal arc slug. The aggressor is not discovered by walking the world: `sandbox_seed_from_targets()` runs in the aggressor's own scope and writes `global.sandbox_aggressor = THIS` there, so every pick and repick refreshes the value the header reads.

## Out of scope for this iteration

- The parked fascist-America draft (arc 7) beyond its spec.
- The full catalog beyond Waves 1-2: twenty-two arcs ship here (arcs 1-6
  and 8-23) plus the parked USA draft spec.
- Concurrent arcs.
- Scenario behaviour in historical mode: sandbox-only.
- A push that makes the Aggressor declare war at peak, for example an
  `ai_strategy` `declare_war` toward the declared targets while restraint is
  off. Deferred by the user on 2026-12-21. Without it, an arc whose focus tree
  has no focus that declares the war relies on the AI using the arc's wargoal on
  its own. Rt56 session of 2026-12-21: arc 16 `ottoman_restoration` held
  `sc_goal tur_on_gre` from 1939-12 to 1940-10 at `ratio` 9.4-10.9 with
  `hold=0`, TUR never declared, and the arc ended on `peak_timeout`.
