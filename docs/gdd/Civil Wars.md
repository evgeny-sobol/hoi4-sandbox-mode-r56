# Civil wars

A civil war is the most expensive way a country can change its politics: it splits the tag, burns divisions, and pulls neighbours in. In a randomised sandbox world a few of these are flavour. A dozen at once is noise - the player cannot tell a story in a map that is already on fire.

This document is about **how often** the AI starts one and **how major powers react** when one runs. It does not redesign vanilla civil-war content (Spanish Civil War, Cedillo, Vaps, second Finnish war). Those scripts stay. Sandbox only changes whether the AI walks into them, whether the AI is allowed to start another while one is already burning, and which side major powers back.

Civil wars are **not**:
- Honor. Starting a civil war does not cost Honor; Honor is about promises to *other* countries (`docs/gdd/Honor System.md`).
- Tyranny as a value. A purge or a coup may raise Tyranny; the civil war itself is a method, not a Tyranny source (`docs/gdd/Tyranny System.md`). Unconstitutional focuses that happen to start a war still use the existing tyranny tilt.
- A substitute for the revolution events `political.21/22/23`. Those already have an AI-only peaceful referendum; do not touch them here.

Sandbox-only: every rule below runs under `is_sandbox_mode_on()`. Historical mode is unchanged.

This is the Rt56 mod. The counter, the cap, the cooldown, the focus-ignition
exemption and the major-power backing are the vanilla rules; the fork differs in the
fuses it overlays and in the ids its per-mod catalog adds to the weekly mission-delay
loop (see `docs/gdd/Road to 56.md`, "Civil Wars", for the list).

## Why this is needed

`$ai_sandbox_modifier()` (`docs/gdd/National Focuses.md`) sets every focus to weight 40 and historical AI plans are aborted. Political roots that vanilla AI almost never takes - `USA_america_first`, Baltic "break the silence" / Vaps, Norwegian fascist and communist openers - now compete with industry. Party-popularity factors then pull those roots. By 1936-37 several AIs complete the focus that actually fires `start_civil_war` in the same window.

The first pass zeroed `ai_will_do` on ignition **focuses** once three distinct `original_tag`s were at war. That did not stop the pile-up. Observed sandbox observer game (v0.1.1, `historical=0`, through Feb 1938): `cw` reached **8**. After `cap=1` / `ignition_base=0` the extra wars were still `cw_declare` from rebels (AST, GRE, then MEX, LIT, PER, POL, ITA) - missions, MTTH/plot events, BoP, `on_daily` - not tagged focuses (`cw_ignition` never fired). The counter was honest; the fuse was not on a focus.

Spain is the scripted 1936 war: it is exempt from the cap and cooldown and fires on its vanilla schedule (ADR-0012), and it takes no slot (ADR-0015). The others are alt-history fuses that vanilla fires without asking the focus AI.

What does **not** cause this pile-up (leave it alone in this iteration):
- Generic `prepare_for_*_civil_war` decisions: `ai_will_do = 0`.
- Revolution events `political.21/22/23`: AI picks the hidden referendum.
- Spy coup operations (`00_operations.txt`).

## Design goals

1. At most one event/mission civil war runs for the AI at a time. A focus ignition or the Spanish Civil War may run beside it, so the map can still show two or more wars; a new event/mission ignition waits until the slot frees and its cooldown ends. A protracted civil war (12 months in the slot) frees the slot without ending, so one stalled war cannot hold the optional ones back for years (ADR-0016).
2. A civil-war focus is a rare political beat, not a peer of "build civilian factories". The AI may still take it, especially a high-Tyranny ruler on an ideological branch.
3. Weight the **root** of a civil-war branch, not only the last focus. The cooldown, not the root weight, now stops the AI from detonating the moment a slot frees.
4. Do not cancel or rewrite vanilla `start_civil_war` payloads (states, ideology, OOBs, character splits). The cap applies to *new* AI-started wars from **any** script that lights the fuse - focus, event, mission, decision, BoP range, `on_action`. Wars already running continue.
5. Player-started wars are unrestricted. Cap and the 0.25 factor are AI-only (`ai_will_do` / `ai_chance` / `is_ai = yes` on the overlay). A human Spain still gets 1936; a human Mexico still gets Cedillo if they let the mission expire.

## Model

### Active-war counter

Country-agnostic global `sandbox_civil_war_count`: number of **distinct `original_tag`** that are currently in a civil war (a fought engine war, see "A civil war counts only while it is fought", or the war the mod marks, below; `sandbox_in_civil_war`), without `SPR` (the Spanish Civil War takes no slot, ADR-0015) and without a protracted civil war (see "Protracted civil war", ADR-0016).

Both sides of one engine civil war share an `original_tag` (a Baltic government and its rebel). Counting tags, not countries, means one war is 1, not 2-4. The sides of the war against the USA do not: CSA and USA are static tags, and the counter folds them into one entry itself (see "The civil war the mod marks" below).

**Exception: a war made by `add_civil_war_target`.** The effect turns an ordinary war into a civil war: the engine documentation says it "adds a country as a civil war target (added to both sides)", and `has_civil_war` is true for a participant "as revolter or target". Between two countries with different original tags such a war takes two slots. This mod has three such pairs (below).

The cap reads only `sandbox_civil_war_count >= 1`, and the cooldown rolls when the count reaches 0, so event and mission gating is the same as for one war. What differs:

- `cw_count` and `cw=` read 2, and each side has its own 12-month clock.
- Backing treats the two sides as one war (ADR-0018, "Backing across a pair of static sides" below, for the pairs the mod lists); before that rule `cw_support` printed `rival=0` and a major matching both sides backed both.
- The log may have no `cw_declare` and no `cw_end` for it: `cw_declare` needs both sides to read `has_civil_war` in `on_declare_war`, and `cw_end` comes only from `on_civil_war_end`.

The pairs of this mod:

| Pair      | Made by                                                        | Under the cap                     |
|-----------|----------------------------------------------------------------|-----------------------------------|
| PAL / ISR | `MPL_trigger_collapse_PAL` / `_ISR` at `mandate_palestine.510` | deferred while capped (Pattern C) |
| EGY / SUD | `egypt.39.c`; `EGY_calculate_sudanese_separatism`              | AI choice gated; mission delayed  |
| VEN / VCW | `venezuela.33`, queued by the focus `VEN_rebellion`            | focus ignition, exempt            |

Seen in two Rt56 sessions. The first, of 2026-12-21: `cw_event mandate_palestine.510` on 9 November 1936, `cw_count 0->2` at the weekly recount of 15 November, `cw_count 2->0` on 5 September 1937, and no `cw_declare`, `cw_end` or `cw_protracted` line. All these scripts declare the war first and call `add_civil_war_target` after it, which would leave neither side marked at the declaration (an inference; when the engine runs `on_declare_war` for a scripted declaration is not established). The second, of 2026-12-22: `.510` on 5 June 1938, `cw_count 0->2` on 12 June with `cw_support` naming the other side as `rival=` (ADR-0018), and PAL gone on 25 March 1939, again with no `cw_declare` or `cw_end` line. A script ended that war: `game.log` has the lines of the event `israel.112` (`events/israel.txt`), in which EGY takes two states and JOR annexes PAL once both have joined the war. `on_civil_war_end` wrote nothing for that end; whether it fires when one side defeats the other is not established. How the war of the first session ended is not established either. EGY/SUD and VEN/VCW have not been seen in a run.

`declare_war_on` with `type = civil_war` and no `add_civil_war_target` also occurs between different tags (VIN on FRI after a peace conference, KAT in `WUW_Congo`); whether that alone makes a side read `has_civil_war` is not established.

Rebuild every `on_weekly` (and on `on_civil_war_end` so a slot frees without waiting a week). Also rebuild on `on_declare_war` when **both** ROOT and FROM have `has_civil_war` (so a new slot is visible the same day, without treating Italy intervening in Spain as a new civil war):

```
sandbox_civil_war_count = 0
seen[] cleared
every_country:
  if sandbox_in_civil_war and original_tag != SPR and not the CSA of the marked war:
    t = original_tag
    if t not in seen[]:
      start month of t = now, if t has none yet
      if t has occupied the slot for less than 12 months:
        seen[].add(t)
        sandbox_civil_war_count += 1
      else if t is newly protracted:
        log cw_protracted for t
clear the start month of every t that no longer has a civil war
```

**Cap: 1.** Scripted trigger `sandbox_civil_war_cap_reached`: `is_sandbox_mode_on()` and `sandbox_civil_war_count >= 1`.

While the cap is reached, the AI must not start another event/mission civil war. Wars already running continue. The player may still ignite another. A **focus ignition** is exempt (see "Focus exemption").

AI-blocked helper (events, missions, on_actions, BoP - anything that is not `ai_will_do`):

```
sandbox_civil_war_ai_blocked:
  is_ai = yes
  OR:
    sandbox_civil_war_cap_reached()
    sandbox_civil_war_cooldown_active()
```

`sandbox_civil_war_cap_reached` already requires sandbox mode. Do not fold `is_ai` into the cap trigger: aiview should still show the cap as a country-level fact.

### A civil war counts only while it is fought

`has_civil_war` alone does not show that a war runs. A civil-war target can outlive its war: PAL kept `civil_war_target="ISR"` through its annexation and release, and read `has_civil_war` at peace (Rt56 save of 1941-01-01). So `sandbox_in_engine_civil_war` asks for both:

- `has_civil_war`, and
- an enemy that is another side of the war (`sandbox_cw_other_side`): a country of the same original tag, two rebel tags included, or the listed partner of a pair (ADR-0018).

The engine does not show a new war inside `on_declare_war`, so that hook lists the two sides in the temp array `sandbox_cw_new_sides[]` and the recount takes them from there. A side with several opponents stays in the war until the last is gone. A side at war only with unrelated countries is not in a civil war. A pair that is not on the list is not counted and not backed. In vanilla and the Road to 56, the only `add_civil_war_target` calls between different original tags are the three pairs on the Rt56 list; the others join sides of GER, ROM and Spain.

The mod's own fuses and the game scripts they guard still read `has_civil_war`.

### The civil war the mod marks

The uprising against a left-leaning USA (`mtg_usa_civil_war_fascists.*`) is a civil war, but `.21` only runs `declare_war_on`, so neither side reads `has_civil_war`. The mod marks it itself (ADR-0019). USB, the neutral bloc of the same chain, is no side of it.

- **Mark**: the global flag `sandbox_usa_civil_war`, set by `sandbox_marked_civil_war_start()` after the declaration in `.21`. A side is the USA or the CSA while the flag is set and the two are at war (`sandbox_in_marked_civil_war`). A human who switched to CSA in `.20` changes nothing.
- **End**: every recount first removes the flag for good when the two are at peace or one is gone (`sandbox_marked_civil_war_prune`). A recount runs weekly, and at once from `on_annex`, `on_capitulation` and `on_peaceconference_ended`. A later war between USA and CSA, or a CSA made by a peace deal, is not counted.
- **One question**: every mod rule asks `sandbox_in_civil_war` (a fought engine war or the mark): the counter, backing eligibility and pick, the prune, the monthly grant, the arc derail and target status, the join scorer. Reads that guard a game script (the ITA, ETH, SOV, GRE, PER and EST fuses, the Soviet focus overlays) stay on `has_civil_war`.
- **Counter**: one entry under the USA and one slot. The protracted rule and the cooldown apply unchanged.
- **Cap**: `.20` waits for the AI while the slot is held or the cooldown runs, when `.2` came from `.1` option b or from `.32`. It logs `cw_defer` and tries again in 7 days; nothing is split off meanwhile (`sandbox_usa_uprising_20`). When `USA_full_desegregation` or `USA_union_representation_act` called `.2` directly it is a focus ignition, exempt: the focus sets `sandbox_usa_uprising_focus`. A human is never held back.
- **Backing**: the other side is the rival. A major that matches both sides backs the USA; the CSA is not offered to it. One side per war. A major at war with the side it matches does not take it, and at war with the USA does not pass to the CSA when it matches both. The USA and the CSA take no side in any civil war while this one runs.
- **Arc 12** (`communist_america`) derails after 18 months of civil war (`gate.civil_war_max_months`).

Known gaps:

- The count rises at `.21`, three days after `.20`. A fuse that fires in those days still finds the slot free.
- A peace and a new war between the two inside one week, with none of the hooks above, keeps the mark.
- A save in which `.2` already ran from a focus before this rule has no focus flag, so its `.20` is held like an event route.
- A save in which the war is already running has no mark, and the war stays uncounted.
- A war of this kind made by another script has to be found and added by hand.

### Focus exemption

A war that starts from a national-focus completion reward, directly or through a script the focus always calls, is a **focus ignition**. It is exempt from both the cap and the cooldown: the AI chose that branch on purpose, and the observed pile-up came from event/mission fuses, not focuses. A running focus ignition still counts in `sandbox_civil_war_count`, so it occupies the slot and blocks event/mission ignitions until it becomes a protracted civil war (ADR-0016). Do not add a cap modifier to an ignition focus's `ai_will_do`; keep `$ai_civil_war_ignition_modifier()` (0.25) alone. No origin is recorded: the exemption lives at the ignition site, not in the counter.

### Spanish Civil War exemption

The Spanish Civil War is exempt from the cap and the cooldown (ADR-0012), whichever route starts it: no-LaR `spain.1` / `spain.10`; with LaR, `lar_spain.2` from the military-plot missions `SPA_military_plot_nationalists` / `SPR_military_plot_republicans`, from `SPR_disband_the_army_mission` or from the `SPR_disband_the_army` focus. It is the scripted 1936 anchor that the late-1930s content reacts to, not an alt-history fuse, so the AI never holds it back. It takes no slot either (ADR-0015): `update_sandbox_civil_war_count()` skips every country whose `original_tag` is `SPR`, which covers both sides, every rebel tag (`SPA` to `SPD` are aliases of it) and a later civil war in Spain, run by the AI or a human. So one AI event/mission war may run beside it, and its end rolls no cooldown. Majors still back its sides. The overlays on `spain.1` / `spain.10` / `lar_spain.2` only log `cw_event`; nothing delays the plot missions, and there is no `cw_defer spain`. In `game.log`, `cw_event` is the start marker: the count does not move, so no `cw_count` line follows, and the first outbreak may write no `cw_declare` either. The `cw_declare` of a later side and `cw_end` carry the same number on both sides of the arrow.

### Live-arc exemption

A civil war that the live arc cannot advance without is exempt from the cap and the cooldown (ADR-0014). The exemption is per arc and per war, and holds only while that arc is live and the country is its driving aggressor; every other event/mission ignition of that country still waits.

| Arc                  | Trigger                               | Exempt fuses                                                                                                                                 |
|----------------------|---------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| 18 `last_conspiracy` | `sandbox_arc_requires_valkyrie_war()` | `GER_sideline_goerdeler_decision`, `GER_unite_the_right_decision`, `GER_the_center_reforged_decision`, `new_ger.1`                           |
| 19 `romanov_russia`  | `sandbox_arc_requires_soviet_war()`   | `NSB_Soviet_fascist_civil_war.001` from the daily roll, `sandbox_retry_sov_civil_war_fuse()` (the focus route is exempt as a focus ignition) |

The war still counts in `sandbox_civil_war_count`: it occupies the slot until it becomes a protracted civil war (ADR-0016), and the cooldown follows its end or that moment. `cw` above `cap` right after its `cw_event` line is expected.

### Protracted civil war

A civil war that has occupied the slot for 12 months is a **protracted civil war** and no longer counts in `sandbox_civil_war_count` (ADR-0016). The war runs on; only the slot frees.

- Every counted war is covered, whatever started it: a focus ignition, an event/mission ignition, a war the live arc requires, a war a human runs. Spain is never counted (ADR-0015).
- The clock is per `original_tag`. It starts at the first recount that sees the war (up to a week after it breaks out) and is cleared when that tag no longer has a civil war, so a later war of the same country gets its own 12 months.
- 12 months is hard-coded. It is not a game rule and does not follow an arc's `civil_war_max_months`: that limit decides when the arc derails, not when the slot frees.
- If the count drops to 0 this way, the cooldown is rolled as for a war that ends.
- The war still gets civil-war backing, and the arc derail keeps its own month count.
- A save loaded while a war runs: that war has no start month yet, so it gets a full 12 months from the first recount after loading.
- The cost: in a long session several protracted wars can run side by side, about one more per year plus the cooldown. Accepted.

### Cooldown

After a capped civil war ends, the slot is not free at once. A global `sandbox_civil_war_cooldown` holds the months left: it is set to `randi(0, 12)` at session start and every time `sandbox_civil_war_count` drops to 0 (a war ended or became protracted), and decremented once a month. `sandbox_civil_war_cooldown_active` is `sandbox_civil_war_cooldown > 0`. The cooldown gates event/mission and decision ignitions; a focus ignition, the Spanish Civil War and a war the live arc requires ignore it. Spain is not counted, so the end of its war rolls no cooldown, and the end of the last counted war rolls one even while Spain fights on.

### Civil-war backing

For every ongoing civil war, each eligible AI major power backs at most one side, its **kin side**. Eligibility is `sandbox_cw_backer_eligible` (`is_major = yes`, `is_ai = yes`, `not sandbox_in_civil_war()`, `$has_stability(0.2)`). `sandbox_cw_kin_candidate` picks the side among those whose ruling government group matches the major's own (ADR-0017):

- **One side of the war matches**: that side.
- **Two or more match**: the **legitimate government**, the side whose tag is the war's original tag. When it is not among the matching sides, the major backs no side of that war.

The sides of one war share an original tag, so the legitimate government is the one side that is not a dynamic country (`is_dynamic_country = no`; dynamic tags are `D01`-`D50`, the civil-war breakaways). A war whose original government is gone, for example one inside a country that earlier rebels took over, has no legitimate government: two or more matching sides there mean no backing.

The picked side must also not be at war with the major; a matching legitimate government at war with the major does not pass the backing to a rebel. And the major must hold no side of that war yet.

#### Backing across a pair of static sides

Some wars are made between two static tags with `add_civil_war_target`, so their sides have different original tags and neither is a legitimate government (ADR-0018). Each mod lists its pairs in `sandbox_cw_pair_partner` (`common/scripted_triggers/99_sandbox_scenario_triggers.hsl`, a per-mod file that `sync_core.py` does not overwrite; THIS = the other side, PREV = the side asked about). Here it lists PAL / ISR, EGY / SUD and VEN / VCW (the table under "Active-war counter" above); the partner must read `has_civil_war()` and be at war with the side asked about. For a listed side:

- It is not offered when its partner rules the major's government group, or when the major's ledger holds the partner. A major that matches both sides backs neither, the same outcome as a war with no legitimate government.
- Its rival side is its partner. The walks by original tag run after it and override it, so a war with dynamic sides keeps its rival.

The list is exact, with no false positives, and it is a list: a pair that is not on it is not seen as a civil war (not counted, not backed) until someone adds it. A major that matches both sides of EGY / SUD or VEN / VCW backs neither, so the real government gets no backing from it. The counter, the cap, the cooldown and the `cw_declare` / `cw_end` lines are not part of the rule. A backing taken before it keeps until its war ends.

The sweep (`sandbox_cw_backing_sweep()`) runs weekly in the host country (`docs/gdd/Scenarios.md` "Monthly host chain"), fans out to every eligible major, and each major runs its own pass (`sandbox_cw_backing_for_major()`).

The choice is **frozen: only a war end drops it.** There is no ongoing check that the side still matches the backer's government. A backer that changes its own government mid-war re-evaluates on `on_government_change` (`sandbox_cw_backing_on_gov_change()`), which runs the same pass in strict mode: it drops any kin side it no longer matches, logging `cw_withdraw`, and runs the same pick again without waiting for the weekly sweep. Nothing else re-evaluates: a side that changes its government mid-war neither moves a backing nor adds a second one.

Per backed war, from the major's scope:

- **Opinion**: `cw_back_kin` (+20 in vanilla, +40 in Rt56) toward the kin side, and `cw_back_rival` (-20 in vanilla, -40 in Rt56) toward the **rival side**: a side of the same war that is at war with the kin side, one of another government group when there is such a side (found by walking `every_country_with_original_tag`, and for a listed side its pair partner first). The ledger is per major: `cw_back_kin[]` / `cw_back_rival[]` hold the two sides of each backed war, index-aligned, with `0` in `cw_back_rival[]` when no side of the war fights the kin side; `cw_support` then prints `rival=0`.
- **Access and AI pressure**: `give_military_access` to the kin side, `send_lend_lease_desire` (`value = 200`), and `send_volunteers_desire` (`value = 200` when the backer is fascist or communist).
- **Material aid**: `sandbox_cw_backing_monthly()` sends `infantry_equipment` monthly to each backed kin side, `clamp(5 * num_of_military_factories, 100, 2000)` with a floor of 100 when the backer has no military factories. It runs monthly in the host country, so the grant repeats while the war runs and stops once the prune drops the ended war.
- **Lifecycle**: backing is logged once per (backer, war) as `cw_support`, and a war the pick skips writes no line; the weekly sweep is the prune and drops a backing (with everything it gave, see "What ends with a backing") once the kin side is no longer in a civil war (`sandbox_in_civil_war`).

Gaps to know about: an ally-of-the-war check exists only in the sense above (backer vs the kin side); and a backer that is at war with the *rival* side is unaffected, since the shield reads the kin side.

#### Lifecycle of a backing for an ineligible AI country

Eligibility gates taking a new side and the monthly equipment, not the upkeep of the ledger. An AI country that holds a ledger and fails `sandbox_cw_backer_eligible` (no longer a major, a civil war of its own, or stability below 20%) runs the prune alone. `sandbox_cw_prune_only_backer` (ledger not empty, not eligible) selects it, and selects a human backer too; the ledger is tested first.

| Pass              | Eligible AI                   | Ineligible AI with a ledger |
|-------------------|-------------------------------|-----------------------------|
| Weekly sweep      | prune (not strict), then take | prune (not strict)          |
| Government change | prune (strict), then take     | prune (strict)              |
| Monthly equipment | sent for each live backing    | none                        |

- A war's end drops the entry at the next weekly sweep, with everything the backing gave.
- A government change drops a kin side the country no longer matches, with `cw_withdraw`. It is strict while the country is still ineligible, because the later weekly sweep is not strict.
- A live, matching backing stays in the ledger. Once the country is eligible again it receives the monthly equipment for it.

Not covered:

- An annexed country is in no walk, so its ledger is not pruned while it does not exist. If the tag returns, the next weekly sweep prunes it (not strict).

#### What ends with a backing

A backing ends by the prune (war over, or a government change; eligible or ineligible AI, or human) or by `Withdraw Backing`. Both run `sandbox_cw_back_teardown()`, so what the enrolment gave is taken back the same way.

| Given at enrolment                | Taken back                                                                                  |
|-----------------------------------|---------------------------------------------------------------------------------------------|
| `cw_back_kin` / `cw_back_rival`   | removed                                                                                     |
| Military access to the kin side   | only if the backing gave it (`cw_back_gave_access[]`); access already there is left         |
| `send_lend_lease_desire` 200      | always, by adding -200                                                                      |
| `send_volunteers_desire` 200      | only if the backing gave it (`cw_back_gave_volunteers[]`), by adding -200                   |

The access given at enrolment is the kin side's access to the backer's territory. It is cancelled from the kin side's scope, `diplomatic_relation` naming the backer: run from the backer's scope, the cancel does nothing (Rt56 save of 1941-01-22).

The current government is not consulted: a backer that stopped being fascist or communist still loses the volunteer strategy it was given.

Two rules are the user's choices (2026-12-22):

- **A kin side that no longer exists: nothing is reversed for it, and its records are dropped.** The rival's opinion modifier is still removed if the rival exists. No source says whether the engine keeps a strategy aimed at an annexed country. If it does, the +200 stays on a returning or reused tag, a new backing stacks to 400, and access that survived is read as someone else's and never removed. A backed side that loses its war is normally annexed, so this is a common path.
- **A backing from a save older than the records: the opinions and lend-lease are taken back, access and volunteers are not.** They linger, and a new backing of the same side stacks the volunteer strategy to 400.

**A kin side that loses to rebels.** The records are erased by the value stored for the side, so none stays for it. The rest of the teardown follows what the stored reference opens. Inferred from saves and from the treaty lists (see "Obligations ended by a rebel victory" in the Honor System), not from a source: it opens the winner, although the stored value does not change. The teardown then adds `send_lend_lease_desire` -200 towards the winner, takes no access from it and does not cancel a volunteer strategy. Whether the engine moves the old +200 strategies to the winner is not known.

#### Human backing (Statecraft, issue 06)

The auto-enrol above is **AI only**. A human major takes two decisions in the
`sandbox_statecraft` panel instead; once enrolled, its backing is maintained by
exactly the same passes.

- `Back Kin Side` (25 PP) is a targeted decision over `cw_kin_candidates[]`:
  every country `sandbox_cw_kin_candidate` passes for the human, the same pick the
  AI makes: at most one side per war, and none for a war already backed. The
  pool is rebuilt in the human's own scope on the weekly tick,
  on a civil-war `on_declare_war` and on `on_civil_war_end` (vanilla has no
  `on_civil_war_start`), and once at startup. `available` is
  `sandbox_cw_human_backer_eligible` (`is_ai = no`, `is_major = yes`, not in a civil war,
  `$has_stability(0.2)`); `target_trigger` re-runs `sandbox_cw_kin_candidate` per
  element, so a side that leaves the war drops out of the menu between rebuilds.
- `Withdraw Backing` (0 PP) is a targeted decision over `cw_back_kin[]`, gated by
  `sandbox_cw_human_backer` (`is_ai = no`, `cw_back_kin[] != null`). Free on
  purpose: aid the player cannot afford to stop is a trap, not a lever.

Both completions call the same helpers the AI path uses - `sandbox_cw_back_enrol()`
(side scope, PREV = backer) and `sandbox_cw_back_withdraw()` (backer scope,
FROM = side) - so opinion, military access, AI pressure, the rival-side pairing
and the `cw_support` / `cw_withdraw` lines are identical, with `ai=0` on a human
backer. There is no second copy of that logic to drift.

Maintenance, unchanged from the AI rules except that nothing enrols for a human:

- **Monthly equipment**: `sandbox_cw_backing_monthly()` grants to
  `sandbox_cw_human_backer` as well as to `sandbox_cw_backer_eligible`, so a
  human's stockpile feeds the war it chose at the same rate.
- **Weekly prune**: `sandbox_cw_backing_sweep()` runs `sandbox_cw_backing_prune()`
  (not the enrol half) for every human backer (`sandbox_cw_prune_only_backer`), so an ended war and its two
  opinion modifiers are dropped the same week.
- **Government change**: `sandbox_cw_backing_on_gov_change()` prunes strictly for
  a human backer - a kin side that no longer matches the new government is
  dropped with `cw_withdraw` - and enrols nothing. The human re-picks from the
  panel if they want the new kin side.

`sandbox_cw_human_backer` is deliberately loose: no major test and no stability
floor. It is a maintenance predicate, not an eligibility one - a human who loses
major status still needs the ledger pruned and the withdraw lever visible.

### Civil-war focus (definition)

A focus is a **civil-war ignition** focus if its `completion_reward` (or a scripted effect / event it always calls) can `start_civil_war` for ROOT.

A focus is a **civil-war root** if it is the first mutually exclusive pick that commits the tree to a branch whose later ignition focus is the normal outcome (not a rare random_list). Examples: `USA_america_first`, `USA_union_representation_act`, `FIN_the_second_finnish_civil_war`, `BALTIC_overthrow_the_government`, `EST_march_on_talinn`'s exclusive opener toward the Vaps, the Norwegian fascist / communist / "democratic to civil war" openers.

A focus that merely *reacts* to someone else's war (`SPR_lessons_from_the_civil_war`, intervention, volunteers) is neither. Do not tag it.

### Event and mission ignition (definition)

An **event/mission ignition** is any vanilla script **outside** a national-focus `completion_reward` that can `start_civil_war` for ROOT (or for FROM / a scripted target) and thereby occupy a new `original_tag` slot.

Surfaces:
- Country events with MTTH / `trigger` (no-LaR `spain.1` / `spain.10` are this kind, but exempt: see "Spanish Civil War exemption").
- `is_triggered_only` events whose `immediate` or only option always starts the war (`mexico.1`, `PER_revolution_events.1`).
- Events with an AI-chosen civil-war option (`election.11.b` / `election.12.b`, some GRE/BFTB options).
- Decision `complete_effect` / mission `timeout_effect` / `complete_effect` (Cedillo, Polish peasant strike, AST veterans).
- `on_action` / `on_daily_TAG` (`on_daily_AST` veterans revolt).
- BoP `on_activate` that fires a civil-war event (ITA grand council total-control range -> `BBA_italy_civil_war.1`).

Not ignition (do not overlay):
- Intervention, volunteers, "lessons from the Spanish Civil War".
- Character/OOB follow-ups that run **after** `has_civil_war` is already true.
- `political.21/22/23` (AI civil-war options already have `ai_chance = 0`).

Spain's 1936 war is an event/mission ignition by surface (no-LaR: `spain.1`; LaR: election `lar_spain.1` then military-plot **missions**), but it is **exempt** from the cap and cooldown (ADR-0012, "Spanish Civil War exemption"). It fires as vanilla for the AI and a human alike, and it takes no slot once the war starts (ADR-0015).

A war started **by another tag** (ENG decision lighting AST, LIT event lighting POL) is still an ignition for the **target**'s `original_tag`. Gate the AI actor. The player taking that decision is unrestricted.

## AI weighting (focuses)

Macros in `common/macros.hml`, patterns in `docs/gdd/National Focuses.md`. Unchanged from the first pass.

**Ignition** (`$ai_civil_war_ignition_modifier()`), next to `$ai_sandbox_modifier()`:

```
macro ai_civil_war_ignition_modifier():
  factor(0.25)
  is_sandbox_mode_on()
```

No cap modifier sits on the ignition focus: a focus ignition is exempt from the cap and cooldown ("Focus exemption"). The weight is only:

```
      +modifier:
        $ai_civil_war_ignition_modifier()
```

`factor(0.25)` applies even with an empty map: civil war is uncommon, not "only when the cap is hit". Combined with party/Tyranny factors the ignition focus is still takeable for a fascist/communist despot on an empty cap.

**Root** (`$ai_civil_war_root_modifier()`): same 0.25, **no cap**. Neither root nor ignition is capped now: a focus ignition is exempt, so a branch the AI committed to can always fire. The cap and cooldown stop event/mission ignitions only.

Tyranny: ignition focuses that are also unconstitutional already have `$ai_high_tyranny_tilt()` / fork macros. Keep those. Do not add a second tyranny factor on the same block.

## Event and mission overlays

Do **not** wrap `start_civil_war` in a generic scripted effect: the payload (ideology, size, states, characters) is different at every call site. Overlay around the call. Delay; do not delete the fuse.

`is_triggered_only` events and mission timeouts often set "already revolted" flags in `immediate` **before** `start_civil_war`. If you skip the war after those flags, the revolt is eaten forever. Gate **before** the flag, or restart the mission / re-fire the event without setting the flag.

### Pattern A - MTTH / daily trigger

The event re-evaluates every day. Add `NOT sandbox_civil_war_ai_blocked()` to `trigger` (or an equivalent `OR = { is_ai = no NOT cap }`). When the cap frees, vanilla MTTH continues. A failed trigger cannot log: a weekly `cw_defer` line from `sandbox_log_waiting_cw_fuses()` (`on_daily_AST`), from `sandbox_log_waiting_jap_sfl_fuse()` (`sfl.1`) or from a retry helper is what proves the AI is waiting. When the event actually fires, `cw_event <event id>`.

Spain used to be this pattern's example (`spain.1` / `spain.10`, plus the LaR military-plot missions). Since ADR-0012 its overlays only log `cw_event`.

### Pattern B - AI-choice option (elections, some country events)

On the option that calls `start_civil_war`:

```
ai_chance:
  +modifier:
    factor(0)
    sandbox_civil_war_ai_blocked()
```

The peaceful / other option stays. Player still sees both. If **every** option starts a war (ITA `BBA_italy_civil_war.1`), this pattern cannot save it - use C at the **caller** (BoP `on_activate`, focus, mission). `ai_chance = 0` cannot log a skip; the civil-war option logs `cw_event` when taken.

### Pattern C - Forced fuse (immediate, timeout, on_daily, BoP)

```
if:
  sandbox_civil_war_ai_blocked()
  # defer: activate_mission again, or country_event = { id = X days = 7 }, or skip this on_daily tick
  log("#sandbox ... cw_defer ...")
else:
  # vanilla start_civil_war / country_event unchanged
```

For `on_daily_AST` veterans: add `NOT sandbox_civil_war_ai_blocked()` to the existing `if` limit. Next day, if stability is still low and a slot is free, it fires. Do not clear `AST_veterans_revolt_active` on a deferred tick.

For ITA BoP: do not fire `BBA_italy_civil_war.1` while blocked; check again when the range is still active and the cap frees (weekly / next `on_activate` if the range re-triggers; if it does not, a short hidden event on `on_weekly` while the range is active).

### Pattern D - Decisions the AI can take

Same as focuses: `ai_will_do` `factor(0)` via `$ai_civil_war_decision_cap()`, which fires when `sandbox_civil_war_cap_reached()` OR `sandbox_civil_war_cooldown_active()` (the cooldown gates decision ignitions too). `available` unchanged (player). Includes ENG decisions that `start_civil_war` on a dominion.

## Coverage

### Focuses (first pass, keep)

Tag every vanilla focus whose reward contains `start_civil_war` (or `effect_tooltip` of one that the actual reward then runs). Known list in `common/national_focus/*.txt` as of 1.19:

- Direct `start_civil_war` in the focus: `AFG_the_faqirs_revolt`, `AFG_return_of_the_emir`, `AFG_parliamentary_democracy`, `AFG_socialist_coup`, `ARG_viva_la_revolucion`, `BALTIC_overthrow_the_government`, `BALTIC_arm_baltic_reds`, `BRA_ban_political_parties`, `BRA_launch_the_revolution`, `BUL_overthrow_the_tsar`, `BUL_abolish_the_monarchy`, `BUL_depose_the_tsar`, `CHL_avenge_the_pacification_of_araucania`, `COG_strike_while_the_rion_is_hot`, `COG_uniao_dos_povos_do_norte_de_angola`, `CZE_kohler_faction`, `DEN_seize_power`, `DEN_ask_for_support`, `EST_march_on_talinn`, `FIN_the_second_finnish_civil_war`, `FIN_a_fascist_regime`, `FRA_destroy_the_counter_revolution`, `wuw_HUN_reviving_the_spirit_of_1848`, `RAJ_give_me_blood_and_i_will_grant_you_freedom`, `RAJ_indian_peoples_army`, `RAJ_indian_national_army`, `IRQ_kurdish_revolt`, `JAP_cast_the_die`, `JAP_pre_emptive_coup`, `PER_strengthen_iranian_parliament`, `PER_force_abdication`, `PER_iranian_socialist_revolution`, `PER_march_on_saadabad`, `POR_reorganization_of_the_communist_party`, `lar_portugal_iberian_workers_united`, `POR_allow_free_elections`, `POR_ditadura_militar`, `POR_restoration_of_the_monarchy`, `SIA_the_kings_gambit`, `SIA_and_spring_the_trap`, `SIA_unseat_the_government`, `SAF_support_the_german_coup`, `AAT_Sweden_nationalists`, `TUR_restack_the_officer_corps`.

- Event / scripted-effect ignition **from a focus**: tag **root + ignition** on NOR / EST / LAT / LIT / POL / USA / MEX. A focus ignition is exempt from the cap, so the overlay must not block the event/mission the focus fires. Un-overlay the events reachable only from an ignition focus (`PER_revolution_events.1` in both mods; r56 `lithuania.16`, `portugal.44` / `portugal.45`; the vanilla NSB war-starters `.001` / `.003` / `fascist.001`). Where a non-focus fuse shares the event (the r56 NSB war-starters, which `on_daily_SOV` reaches through `NSB_soviet_civil_war_common.003`), keep the overlay and let the completed ignition focus pass it: the focus ignition is exempt, the daily roll waits. The r56 USA focuses that fire `mtg_usa_civil_war_*` are untagged; tag them with `$ai_civil_war_ignition_modifier()`.

Do not tag intervention / "lessons from the Spanish Civil War" / volunteer focuses.

### Events, missions, decisions, on_actions (this pass)

Walk vanilla `start_civil_war` outside `common/national_focus/`. Overlay every ignition. Known holes from the v0.1.1 playtest, plus the same-family scripts:

- **Spain**: exempt (ADR-0012) and not counted (ADR-0015). `spain.1` / `spain.10` / `lar_spain.2` carry only the `cw_event` log; no plot mission is delayed.
- **Mexico**: `MEX_mission_cedillos_rebellion` timeout -> `mexico.1`; Cristiada / second-revolution missions -> `mexico.28` / `mexico.30`.
- **Australia**: `on_daily_AST` veterans revolt; `AST_veterans_revolt` mission timeout; TAOG paths that call `AST_instigate_civil_war_in_target` on AST itself.
- **Greece**: BFTB events that `start_civil_war` (`bftb_greece.105` via `bftb_greece.100` else_if + weekly retry, `.218` from `.207.b` Pattern B - not the "start a war in Turkey" options unless TUR is the target slot).
- **Poland**: sanation decisions (`POL.txt` -> `POL_sanation_left_opposition_up` / `POL_sanation_right_opposition_up`, Pattern D), `NSB_poland_monarchist_events.5` (Pattern B), and the peasant-strike timeout (Pattern C). The sanation path was the prime ungated hole; the peasant strike was gated only at `activation`.
- **Baltic**: LIT/LAT/EST decisions and NSB events that start a war in ROOT (and LIT events that start one in POL - gate the actor, count the target). `EST_vaps_down_effect` (same pattern as Iron Wolf). `EST_events.7` trigger + weekly retry (`sandbox_retry_est_civil_war_fuse`). `LAT_events.8` (both options war; mission `available` + event trigger). `LIT_events.10` / `EST_events.9` Pattern B. The mission delay covers `EST_vaps_uprising`, `EST_stomp_the_vaps`, `EST_vaps_crackdown` (non-historical AI with Vaps at idea 3/4 starts the war on timeout), `LAT_perkonkrust_uprising`, `LIT_iron_wolf_partisans` and `BALTIC_belarus_uprising`.
- **Persia**: `PER_revolution_events.1` (event trigger + weekly retry, `sandbox_retry_per_civil_war_fuse`) and ignition on `PER_revive_old_ways`; `PER_civil_war_imminent` mission delay.
- **Italy**: BoP `ITA_grand_council_total_control_range` -> `BBA_italy_civil_war.1` (event trigger + weekly retry). Overlays use `sandbox_civil_war_ai_allowed()` (`= yes`), not `scripted_trigger = no`.
- **Ethiopia**: BoP total-control ranges -> `BBA_ethiopia_balance_of_power_events.01`; weekly retry while the range is still live.
- **Siam**: `siam.8` (Songsuradet, delayed from `siam.7`); `SIA_war_fervor_coup` mission; the khana-ratsadon coup missions `SIA_khana_ratsadon_military_coup_mission` / `SIA_khana_ratsadon_civilian_coup_mission` (activation gate + mission delay). `SIA_war_fervor_coup_dummy` has no caller in vanilla and is unreachable.
- **The remaining ids in the shared delay loop** (Mexico is covered above): the four `ENG_support_imperialist_coup_in_{canada,south_africa,australia,new_zealand}_mission_1`, `GRE_civil_war_imminent` plus `_1`..`_4`, `HUN_the_incoming_fascist_civil_war_mission`, `GUAY_military_coup_mission`, `CHL_nacista_coup_attempt`, `ARG_military_coup_attempt`, and the two `RAJ_communist_unions_promised_*_mission` ids. The list lives in `sandbox_delay_capped_cw_missions()` in core plus the per-mod tail; `MEX_mission_second_cristiada` and `MEX_mission_second_revolution` are there too, beside the Cedillo mission.
- **Soviets**: ignition focuses `SOV_left_opposition_coup` / `SOV_coup_detat` / `SOV_the_hands_do`, plus the events they queue.
- **Lithuania**: `LIT_iron_wolf_partisans` / `LIT_iron_wolf_down_effect` (Iron Wolf idea tick at bad_4). `EST_vaps_down_effect` is the same family.
- **Elections**: `election.11.b` / `election.12.b` - Pattern B.
- **UK/dominions**: ENG decisions that `start_civil_war` on CAN/SAF/AST/NZL.
- **Stability crises**: `common/decisions/stability_war_support.txt` missions - Pattern C. The v0.2 playtest showed they cluster, so they are now under the cap. The ids the weekly delay loop actually holds are `draft_dodging_mission`, `strikes_mission`, `mutiny_mission`, `demob_economic_mission` and `demob_manpower_mission` (the GDD previously named the missions without their `_mission` suffix).
- **Decisions**: the CHL / BUL / GUAY / HUN / USA / RAJ_GOE / SWE / BALTIC decisions that `start_civil_war` - each AI path verified and gated (Pattern D). CHL / BUL / SWE now have overlays; GUAY / HUN / RAJ_GOE go through the mission delay; USA / BALTIC were already gated. CHL also has the `CHL_nacista_coup_attempt` mission (978-day timeout -> `CHL_political_events.14`) - Pattern A + C. The `ignite_the_*_civil_war` decisions are player-only (`ai_will_do factor = 0`).
- **Uprising against the USA**: `mtg_usa_civil_war_fascists.20` (Pattern C, event routes only). `USA_full_desegregation` and `USA_union_representation_act` log `cw_ignition` and are exempt when they call `.2` themselves. `USA_full_desegregation` has no ignition weight modifier.
- **Spy coups**: `common/operations/00_operations.txt` (`operation_coup_government`) and the LaR_FRA coup can start an AI civil war past the cap. Deliberately left ungated (see Out of scope).
- **Ethiopia (BBA)**: the BoP `.01` event - Pattern A (a Pattern B `ai_chance` gate did not stop the forced option). The fascist `.02` / `.03` / `.04` events only carry `custom_effect_tooltip` tooltips, not a real `start_civil_war`, so they are not gated; `.07` is focus-queued and exempt.
- **Bulgaria (BFTB)**: `bftb_bulgaria_fatherland_front.2` (Pattern A; the weekly `on_weekly_BUL` retry re-fires `BUL_ff_tries_to_stage_a_coup_effect`).
- **Yugoslavia (DOD)**: `DOD_yugoslavia.701.b` (Pattern B; the resist option runs `YUG_start_peters_coup`). `DOD_yugoslavia.1` has no caller in vanilla.
- **Japan (SEA)**: `SEA_japan_popup_events.22` / `.29` are queued only by the Japan focus tree, so they are focus-exempt and left ungated.
- **Focus-queued ignitions**: a focus whose reward queues a civil-war event is a focus ignition (exempt). Log `cw_ignition` on the focus (`$sandbox_log_cw_ignition`) plus the `$ai_civil_war_ignition_modifier()`, so the acceptance run can tell an exempt ignition from a leak. Tagged this pass: `GER_oppose_hitler_ww` (queues `wtt_germany.1`), `ETH_declare_for_italy` (`BBA_ethiopia_fascist_events.07`), `ITA_defy_the_duce` (`BBA_italy_civil_war.300`), `JAP_revoke_the_peace_preservation_law` (`SEA_japan_popup_events.22` / `.29`), `LIT_king_of_poland` (`NSB_poland_monarchist_events.5`), `SPR_portuguese_anarchism` / `SPR_support_french_communists`, `ARG_march_to_la_casa_rosada`, `TUR_democratic_capstone_focus` / `TUR_support_the_golden_square`, `GRE_ally_tito`, `POR_the_empire_of_brazil`, `JAP_ignite_the_korean_peninsula`, `AST_support_indonesian_uprising`. `USA_ally_with_the_silver_shirts` / `USA_voter_registration_act` -> `mtg_usa_civil_war_democrats.20` belongs here too: `.20` is triggered only, only `.2` queues it, and `.2` comes from the two focuses or from `.32`, which needs the flag those focuses set through `.1`. Its overlay only logs `cw_event`. (`CZE_exclude_the_slovaks`, `BEL_adriaan_martens_crisis` / `BEL_snap_election`, `YUG_purchase_foreign` `MAN_tsr_a_new_dawn_over_manchuria`, `ARG_joint_military_exercises` (queues `ARG_political_events.90`, air and navy experience for the USA) and `ENG_isolate_the_mediterranean_threat` (queues `mtg_britain.23`, which only decides whether GER stays with ITA), and in this mod `GER_rally_the_nation` (`wuw_GER_civil_war.3` adds popularity and a spirit), `POR_ally_anti_colonial_resistance` (no event or decision; `portugal.45` and `.81` read it for resistance and `.47` for its cost) and `POR_center_stage_against_communism` (opens two decisions that shift popularity) were checked and are NOT ignitions, so they are not tagged.)
- **Self-rearming / countdown missions**: `POL_sanation_left_irritation` / `POL_sanation_right_irritation` start the war in their `timeout_effect` and re-arm. The Pattern C mission delay alone did not hold (observed POL 1937-09, PER 1937-11), so the `timeout_effect` is replaced (`-timeout_effect:` + `+timeout_effect:`) with a gated version that skips the war while `sandbox_civil_war_ai_allowed()` is false but keeps re-arming. `PER_civil_war_imminent` gets the same `timeout_effect` gate. `BUL_impending_zveno_coup` gets only an activation gate (it auto-activates on `BUL_impending_zveno_coup_flag`); its 236-line `timeout_effect` is not expressible in the overlay DSL, so a cap that fills mid-mission relies on the Pattern C delay alone. The `-name:` removal is a new overlay capability, used only here.
- **Indonesia (TAOG)**: the fuse is the decision `INS_launch_revolution` (Pattern D). Its war is option a of `INS_communist_events.1` in the target country, which logs `cw_event INS_communist_events.1`; option b gives up without a war and logs nothing. The steps before the launch (`INS_instigate_in_country`, militias, propaganda) start no war and stay free. `INS_communist_events.4` is only the notice to the target's overlord and is not gated.
- **Event / idea / on_action families** (Pattern A unless noted, all confirmed not focus-queued): `france.14`, `germany.65` / `germany.73`, the eight `SEA_japan_foreign_policy.*` war events, `wuw_GER_civil_war.6` / `wuw_GER_diplomacy.75` / `wuw_GER_realpolitik.27-29`, `mtg_britain.33` / `.55`, `mtg_netherlands.73`, `mtg_news.58`, `AAT_Sweden_communism.4` / `AAT_Sweden_flashpoints.53`, `AUS_political_events.89`, `ARG_political_events.11`, `tfv_canada.30`, `south_american_news.8`, `GOE_RAJ.46`, `lar_low_stability_civil_war.1` / `.2`, `wtt_germany.31-34`, `britain.23`, `CHL_political_events.83` / `.85`, `ss_recruitment_event.14` / `.26`, `stability.33`, `DOD_yugoslavia.184.a` (Pattern B).
- **Player-only, not gated**: `political_decisions.txt` `ignite_the_*_civil_war` (`ai_will_do factor = 0`), the spy coups (`common/operations`), and the commented-out `soviet.24` / `.36` / `czech.14` sites.
- **Congo (WUW_Congo, r56 `events/WUW_Congo.include`)**: the fuses `congo_independence_struggle.15` / `.24` are gated by a trigger (`sandbox_civil_war_ai_allowed()`, discards while capped). `.14` and `.19` are AI choices (Pattern B). `.9` re-queues itself after 7 days while COG is blocked (Pattern C, logs `cw_defer`). `.20` keeps only the fuse discard, because it fires `.24` from FROM and cannot be re-queued in place; a capped `.20` path ends. Both fuses are in the vanilla baseline, so `check_cw_fuses` never flagged them.
- **Focus-queued, earlier pass**: `wtt_germany.28`, `germany.61` / `.66` / `.92` and `denmark_fascist_event.3` are now tagged through their focus roots listed under Pass 2 (`GER_return_of_the_kaiser_ww`, `GER_remilitarize_the_rhineland`, `DEN_ask_for_support`). `SEA_warlords.39` / `.46`, `SEA_japan_popup_events.38` and `SEA_china_democratic.5` have no focus root (see Pass 2).

  The focus lists in this section are the vanilla inventory and do not hold in the fork. Re-derive the set instead of trusting the list: walk every file in the workshop `common/national_focus/`, split it into `focus = { ... }` blocks by brace matching (a plain "next `id =`" scan tears on `event_target:` / `add_ideas` ids and on `relative_position_id`), keep the blocks that contain `start_civil_war`, and read the `id`. At the subscribed release that yields **66** focuses against the 40 named here. Five of the 40 are vanilla-only - `AAT_Sweden_nationalists`, `FRA_destroy_the_counter_revolution` (the closest Rt56 focus is `FRA_embrace_the_counter_revolution`), `SAF_support_the_german_coup`, `RAJ_indian_national_army` and `RAJ_indian_peoples_army` - so their overlay would be dead code. The Indian pair was renamed rather than dropped: `RAJ_the_indian_national_army`, `RAJ_the_peoples_liberation_army` and `RAJ_the_revolutionary_army_marches` all exist, but none of them calls `start_civil_war` any more (they `add_ideas` instead), so they need no ignition tag.

  The 31 the list misses are the fork's own tree: `AFG_depose_the_king`, `AFG_waaidu`, `AUS_revolution`, `CHI_the_jihad_successfull`, `CUB_overthrow_the_menocal_government`, `EGY_storm_abdeen_palace`, the four `ENG_*_revolution` focuses, `FRA_cagoule_coup`, `GER_collapse_our_institutions`, `HUN_revolt_of_the_arrow_crosses`, `ITA_royal_intervention`, `JOR_revolt`, `MEN_the_second_bailingmiao_uprising`, `MON_sabotage_great_khural`, `PAL_raise_red_banner`, `PER_recreate_the_persian_socialist_soviet_republic`, `POR_workers_of_iberia_unite`, `PRC_the_permanent_revolution`, `ROM_exile_or_execution`, `SOV_an_oceangoing_navy` (a war inside YUG, not a SOV civil war), `SOV_overthrow_weak_king` plus its `_old` twin, `SWE_delegation_to_berlin`, `SWE_launch_red_coup`, `TIB_the_qinghai_expedition`, `TIB_topple_the_feudal_regime`, `TUR_overthrow_inonus_government` and `TUR_storm_the_grand_national_assembly`.

  The event / decision / on_action ids in this section are not overridden by Rt56, so they hold unchanged.
- **Not ignitions, do not overlay**: `political.5` / `.7` (every `start_civil_war` is commented out) and `political.21` / `.22` / `.23` (AI war options already `ai_chance = 0`; the AI takes the referendum).
- **Soviets (NSB)**: the war-starter events are queued only by the SOV ignition focuses in vanilla (exempt); in Rt56 `on_daily_SOV` shares them, so Rt56 keeps the overlay for the daily roll only. Each event passes when its own ignition focus is completed (`docs/gdd/Road to 56.md`).
- **Norway**: `NOR_start_communist_civil_war` / `NOR_fcw_effect_*` are reached only from the focus tree, a debug decision, or player-only paths, so no AI-reachable non-focus fuse remains.
- Pattern B (`ai_chance` 0) blocks on `sandbox_civil_war_ai_blocked()` (cap OR cooldown), not `sandbox_civil_war_cap_reached()` alone, so a cooldown also steers the AI off the war option.

### Pass 2 - remaining fuses (decisions, missions, exempt focus chains)

- **Decisions (Pattern D, `common/decisions/*.include`)**: AI-weighted decisions that start a civil war now carry `$ai_civil_war_decision_cap()` in `ai_will_do` (appended to an existing block, or a created `ai_will_do` where the vanilla decision had none, so the AI weight defaults on). ARM / GEO national government (`ARM_establish_national_armenian_government`, `GEO_establish_national_georgian_government`); `HUN_form_swedish_democratic_government_in_exile` / `SWE_form_hungarian_democratic_government_in_exile`; `HON_bboat_diplomacy`; `ISR_impending_uprising` / `ISR_window_of_oppertunity`; `LIE_launch_monarchist_coup_in_AUS`; `MON_launch_an_uprising` / `MON_liberate_country`; `MPL_syria_peace`; `NOR_ignite_the_monarchist_civil_war`; `PAL_islamist_resistance` / `PAL_ignite_civilwar`; `RAJ_rally_the_INA` (its add modifier for the AH allegiance flags is covered by the cap modifier appended after it); `ROM_the_iron_guard_insurrection`; `SAU_rebellion_in_yemen` / `SAU_rebellion_in_oman`; `MEN_imminent_japanese_invasion`; the ten PRU propaganda decisions (`r56_raise_*`, `r56_support_*`, PRU is the AI actor).
- **Decisions already gated by the vanilla AI weight**: `AZR_establish_national_azerbaijani_government` (`ai_will_do factor = 0`, vanilla comment: AI oil use); the POL `ignite_the_*_civil_war` family (liberal, nationalist, stalinist, falangist, socialist77, all `factor = 0`).
- **Austria, `austria.0` (Pattern A)**: `r56_bundeslaender_trigger_war` is `visible = is_debug`, but it is not the only way in. `austria.0` is a pulse event (`trigger` + `fire_only_once`, no `is_triggered_only`): it fires on its own once AUS is at war with GER, sits in GER's faction without being its subject, or carries `AUS_civil_war_triggered`, and both options run `r56_bundeslaender_civil_war_outbreak`. A playtest hit it (AUS vs D08, 1938-09-09, over the cap). The cap now sits in its trigger (`events/Austria.include`); a pulse event re-checks its trigger, so while capped it waits and fires once a slot opens, if the situation still holds.
- **Mission timeouts (Pattern C, delay tail)**: `sandbox_delay_capped_cw_missions_mod()` in `common/scripted_effects/99_sandbox_scenarios.hsl` now also delays `POL_bop_impending_sanation_left_uprising` / `_right_uprising` (random_list timeout, no gate before), `AFG_the_internal_crisis_mission` (timeout starts the war), `EGY_impending_nationalist_uprising` (timeout calls `EGY_fire_civil_war`; activated by the EGY headquarters decisions), `LIT_communist_revolution_uprising_mission` (activated by the LIT fourth-Seimas election mission timeout) and `r56_CHL_nationist_uprising_1` (`activation = tag CHL`; timeout fires `chile.39` / `chile.40`). The Pattern D missions `ISR_impending_uprising`, `ISR_window_of_oppertunity`, `PAL_islamist_resistance`, `MPL_syria_peace`, `ROM_the_iron_guard_insurrection` and `MEN_imminent_japanese_invasion` are in the tail too: `ai_will_do` only gates the moment the AI selects the mission (or nothing, when the mission has an `activation` block), and the timeout fires months later whatever the cap says. A playtest showed it (PAL / ISR, 1936-10-18, `cw_count` 1 -> 3 at cap 1). Rule: a mission whose `timeout_effect` starts a war always needs the delay tail, whatever gates its selection. Each is fire-once or re-armed by the same weekly add-days loop. The vanilla `POL_sanation_left_irritation` / `POL_sanation_right_irritation` ids are not in this tail: Rt56 commented those decisions out, and the delay on the missing ids only wrote `Invalid decision in has_active_timed_decision` to `error.log`. `EGY_sudanese_agitation` is in the tail too: a re-arming mission whose timeout runs `EGY_calculate_sudanese_separatism`, which starts the EGY vs SUD war with `add_civil_war_target` once Sudan is ready to rebel.
- **Events (Pattern A / B, and Pattern C for the two heimwehr-style fuses)**: `austria.104` and `r56_afghanistan.70` carry no trigger; the caller defers them, so neither is discarded. `austria.104` is fired by the `AUS_high_heimwehr_control` range `on_activate` (`common/bop/AUS.include`): while `sandbox_civil_war_ai_blocked()` it sets `sandbox_aus_heimwehr_deferred` and logs `cw_defer`; the range `on_deactivate` (`sandbox_aus_heimwehr_on_deactivate()`) logs `cw_drop` if the flag is still set, so a deferred war that the range takes away is dropped and logged, then clears the flag. `r56_afghanistan.70` is queued by the `AFG_march_on_tehran` timeout through `sandbox_afg_march_on_tehran_timeout()` (both branches, PER scope); while blocked it sets `sandbox_afg70_deferred`. Both flags are retried weekly by `sandbox_retry_aus_heimwehr_fuse()` and `sandbox_retry_afg70_fuse()` (called from `sandbox_arc_on_weekly()` in the r56 scenarios catalog); each retry clears its flag before it fires, so the event fires once and only after the cap clears. `r56_paraguay.1` option `r56_paraguay.2.a` and `greece.81` option `greece.81.b` (Pattern B) now use `sandbox_civil_war_ai_blocked()`, so a cooldown also steers the AI off the war option. `egypt.39` option `egypt.39.c` (queued by the `EGY_election_day` timeout; it declares war on SUD with `add_civil_war_target`, while options a and b release SUD in peace) is Pattern B too (`events/egypt.include`). The event had no `ai_chance`, so the option gets a created one: base 1, factor 0 while `sandbox_civil_war_ai_blocked()`.
- **Focus-queued, tagged (this pass)**: each focus below carries `$ai_civil_war_ignition_modifier()` in `ai_will_do` (a created `+ai_will_do:` where vanilla had none; where vanilla has one, a plain `ai_will_do:` splice with `+modifier:` into that block, never a second block) and `$sandbox_log_cw_ignition(<focus>)` in `completion_reward`. Focus -> chain: `AUS_federalize_transleithania` -> `austria.118`; `ALG_peasant_strike` -> `algeria.2` -> `algeria.3` / `algeria.4`; `CZE_handle_the_communist_power_grab` -> `cold_war.6`; `ITA_request_civil_war_support` -> `cold_war.46` -> `cold_war.47`; `DEN_The_Stolen_Kingdom` -> `christian_denmark.7`; `GER_remilitarize_the_rhineland` -> `germany.60` -> `germany.61` -> `germany.63` / `germany.64` (the same focus also reaches `germany.66` via `germany.63`, and `germany.92` via `germany.65` -> `germany.64`); `GER_return_of_the_kaiser_ww` -> `wtt_germany.3` -> `wtt_germany.28`; `INS_limited_autonomy` -> `indonesia.8` -> `indonesia.56`; `INS_launch_the_revolution` -> `indonesia.54`; `MAL_the_nation_6` -> `malaysia.13`; `MON_seize_the_power` -> `mongol.39`; `MON_prepare_leftist_takeover` -> `MON_choibalsan_plot` (mission) -> `mongol.39`; `MON_strong_leader_genden` -> `MON_soviet_backed_coup` (mission) -> `mongol_democratic.2`; `NOR_traditions_worth_fighting_for` -> `naw_norway.75` -> `naw_norway.76`; `SWE_rally_worker_unions` -> `SWE_worker_revolt_militia` (mission) -> `sweden_soviet.40`; `LIT_vote_on_monarchy` -> `lithuania.109`; `POR_march_on_lisbon` -> `portugal.44`; `POR_storm_the_national_assembly` -> `portugal.45`; `ROM_the_romanian_civil_war` -> `rt56.rom_general_election.5`; `PRU_strengthen_nationalist_rhetoric` / `PRU_red_pachamama` / `PRU_crown_an_inca` -> `peru.49`; `PRU_launch_the_coup` -> `peru.50` / `peru.51`; `TUR_traditionalize_the_ataturk_legacy` / `TUR_democratic_transition_focus` -> `bftb_turkey.22` (the Rt56 roots of the event; vanilla queues it from `TUR_democratic_capstone_focus`, which Rt56 dropped). `bftb_turkey.22` starts the war only while a disloyal Kemalist-officers idea is active; a playtest hit it untagged (TUR, 1937-10-28, over the cap). `GER_political_turmoil` -> `r56.ger.25` (both options run `GER_civil_war_declare_wars`, an `add_civil_war_target` war); `VEN_rebellion` -> `venezuela.33` (`add_civil_war_target = VCW`). `GER_shake_off_the_fascist_yoke` -> `new_ger.29`, the KPD uprising: the focus needs a running German civil war, which itself holds the slot, so the event must stay ungated. Already tagged before this pass: `DEN_ask_for_support` (`denmark_fascist_event.1` -> `.3`), `LIT_launch_the_revolution` (`lithuania.16`), `POR_avenge_the_1821_disaster` (`portugal.60`), `MON_sabotage_great_khural` (`mongol_democratic.1`). No focus root found: `SEA_warlords.39` / `.46` (their caller `SEA_warlords.36` has no caller in the workshop, so the cluster is unreachable), `SEA_japan_popup_events.38` (no caller), `SEA_china_democratic.5` (fired from the `CHI_republican_agitation` idea `on_remove`, and the idea is removed by events, not a focus). Spy operations `r56_australia.30` / `.32` stay exempt by decision.
- **Spy operations, exempt**: `r56_australia.30` / `r56_australia.32` are fired by the AST spy operations `start_indonesian_uprising` / `start_malayan_uprising` (`common/decisions/r56_AST.txt`, top-level `operations`). They are the spy system's outcome, the same class as the spy coups in the Out of scope list.
- **BoP (Pattern C, AFG total control; Rt56 only)**: the `AFG_total_government_influence` range `on_activate` (`common/bop/AFG.include`) calls `sandbox_afg_bop_on_activate()` (r56 scenarios catalog) instead of the vanilla payload, which now sits in `sandbox_afg_bop_fire_payload()` (`start_civil_war` fascism, size 0.8, army 0.8, air 0.8, capital 267, then `AFG_had_civil_war_bop`). It runs while `sandbox_civil_war_ai_allowed()` and the vanilla limits hold (NOT fascism, NOT flag, `has_war = no`, `has_civil_war = no`). While the cap or cooldown blocks the AI and the payload would fire, the `on_activate` sets `sandbox_afg_bop_deferred` and logs `cw_defer`; the range `on_deactivate` (`sandbox_afg_bop_on_deactivate()`) logs `cw_drop` if the flag is still set, then clears it. `sandbox_retry_afg_bop_civil_war_fuse()` (weekly, AFG scope, called from `sandbox_arc_on_weekly()`) logs `cw_defer` while still blocked. Once the cap clears it clears the flag first, then fires the payload once, only if `sandbox_afg_bop_cw_fuse_ready()` still holds (range live and the vanilla limits). If that state has gone (fascism, war or civil war), the fuse is dropped: the flag is cleared, no payload fires, and the retry logs `cw_drop` (fuse id `AFG_total_government_influence`, no `cw_event`). Outside sandbox mode the `on_activate` is the vanilla payload.
- **MPL collapse (Pattern C, Rt56 only)**: `mandate_palestine.510` ends the Mandate of Palestine collapse chain (`.501` / `.502`, queued by the `MPL_jews_revolt` / `MPL_arabs_revolt` BoP ranges and the MPL mission timeouts, then through `.509`). Its option ran `MPL_trigger_collapse_PAL` / `MPL_trigger_collapse_ISR`, which release ISR and PAL and start their war with `add_civil_war_target`, not `start_civil_war`, so the fuse guard never listed it. A playtest hit it (PAL / ISR, 1936-10-11, over the cap). The option's vanilla if/else is replaced (`events/mandate_of_palestine.include`, `-if:` / `-else:`; the tooltips stay) with `sandbox_mpl_collapse_on_510()` (r56 scenarios catalog). While `sandbox_civil_war_ai_blocked()` holds on MPL it sets `sandbox_mpl_collapse_deferred` and logs `cw_defer mandate_palestine.510`; otherwise it clears the flag, runs the payload (`sandbox_mpl_collapse_fire_payload()`) and logs `cw_event mandate_palestine.510`. `sandbox_retry_mpl_collapse_fuse()` (weekly, MPL scope, called from `sandbox_arc_on_weekly()`) logs `cw_defer` while still blocked; once the cap clears it clears the flag first, then runs the payload once. The collapse takes two slots (PAL and ISR are two original tags), and the gate leaves no headroom for the second one: a collapse that starts one below the cap ends one above it, which is accepted. Outside sandbox mode the option is the vanilla payload.
- **Soviet purge chain (old tree only)**: `soviet.28` and `soviet.49` to `soviet.52` are pulse events that each `start_civil_war`. All need `sov_old_focus_tree`, which `oldsov_on_actions.txt` sets on startup only when the game rule `SOV_focus_tree_selection` is not `STANDARD_TREE` (the default), so a default game never reaches them. Under `OLD_TREE` there are two paths. (1) Focus: `SOV_great_purge` sets `SOV_purged_1`..`_3` unless every purge was carried out (`_4`), and `soviet.50` / `.51` / `.52` follow (MTTH 90 days, plus `SOV_fourth_international_fired`). The focus carries `$ai_civil_war_ignition_modifier()` and `$sandbox_log_cw_ignition(SOV_great_purge)` (`common/national_focus/soviet_old.include`); the events stay ungated, like every focus-started chain. (2) No focus: an SOV that has not done `SOV_great_purge` gets the pulse `soviet.48` once `NSB_news.200` sets `SOV_fourth_international_fired` (date-driven); option a queues `soviet.49`, option b `soviet.28`. These two carry the cap in their trigger (Pattern A, `events/SovietUnion.include`), so while capped they wait. Vanilla 1.20.2 has the same ids commented out, so `_sandbox` needs nothing.
- **No caller in the effective tree (dead)**: `chile.29`, `DOD_yugoslavia.1`, `rt56.rom_communist_takeover.1` (so `.3` is unreachable), and the scripted effect `AFG_fascist_civil_war`. They stay ungated; re-check if a caller appears.
- **Vanilla overlays ported from `_sandbox` (v0.5.3)**: the Pass 1 event and decision gates above were written in `_sandbox` and never reached this mod, so the vanilla fuses that Rt56 still ships ran ungated here. Ported as `.include` (the workshop ships the file): events `AAT_Sweden`, `BFTB_Bulgaria`, `Britain`, `DOD_Yugoslavia`, `France`, `Germany`, `GOE_Raj`, `LaR_France`, `MTG_Britain`, `MTG_Netherlands`, `MTG_NewsEvents`, `MTG_USA`, `NSB_Poland`, `SEA_Japan`, `stability_events`, `TAOG_Indonesia`, `TOA_Argentina`, `TOA_Chile`, `TOA_Generic_Events`, `WTT_Germany`, `WUW_Austria`, `WUW_Germany`; decisions `ARG`, `BUL`, `CHL`, `INS`, `SWE`, `USA`. `TFV_Canada` is not ported: Rt56 has no `tfv_canada.30`. Rt56 does not ship eight vanilla files, so the game loads vanilla ones; they are hand-kept `.txt` copies compiled from `_sandbox` (whitelisted in `.gitignore`, no `.include` source, re-derive after a vanilla patch): `events/BBA_Ethiopia.txt`, `events/NSB_Estonia.txt`, `events/NSB_Lithuania.txt`, `events/ss_recruitment_event.txt`, `common/bop/ITA.txt`, `common/decisions/EST.txt`, `common/decisions/BEL.txt` (not a civil-war gate: the faction guard of ticket scenario-engine-regressions/99), `common/scripted_effects/BLT_scripted_effects.txt`. After a `_sandbox` gate change, diff the two mods' overlay sets. `common/national_focus/romania_ttbe.txt` is one more vanilla file Rt56 does not ship, but it has a source, `romania_ttbe.include.vanilla`: rebuild it with `tools/compile_hand_copy.py <mod_dir> <vanilla root>` of the core and verify it with `--check`; a gate change in `_sandbox`'s `romania_ttbe.include` is ported into that source.
- **Already gated at the site (checked by option, not by block)**: `peru.3`, `peru.8`, `peru.55`, `prc.105`, `sfl.1`, `new_ger.90`, `r56.ger.39`, `MAN_56_event.3` / `.13`, `AFG_march_on_tehran` (both branches, now through `sandbox_afg_march_on_tehran_timeout()`), `den_the_second_german_revolution` (`ai_will_do`), `GER_freikorps_riots`, `ELS` (`custom_cost_trigger`). `new_ger_flavor.2` is a news event from `new_ger.1`; its callers are the Valkyre Pattern D decisions and a focus, so it is covered by them. `new_ger.1` and those decisions pass the gate while arc 18 is live (see "Live-arc exemption"). Though only the focus `PRU_empower_benavides` queues it, `peru.3` waits, by a decision of the user of 2026-12-27, because the war is one of three choices of the event.

If unsure whether a `random_list` can skip the war, still overlay: the cap only delays the AI, it does not delete the reward.

## Honor, Tyranny, Rivals

No Honor change when a civil war starts. The winner still rolls Honor/Tyranny on `on_civil_war_end` as today.

Rivals: `on_civil_war_end` already re-rolls the winner's personal rival. No extra rule. A civil-war opponent is not auto-added as a rival (they are at war; `$is_rival_of()` already treats that as rivalry for gating).

## Implementation notes

- Counter and `seen[]` live in global scope. `seen[]` is a temp rebuild of the counted tags, not a persistent list of old wars.
- The start months of a protracted civil war (ADR-0016) are the counter's only state: `sandbox_civil_war_wars[]` holds one entry per running war and `sandbox_civil_war_starts[]`, at the same index, the month the war was first seen on `global.sandbox_host_months`, or `-1` once it is protracted and logged. An entry names the static country of the war's original tag, even when only `Dxx` sides are left, because the engine hands an annexed `Dxx` tag to a later war. Each recount moves both arrays into temps and writes back only the wars it still sees, so a tag with no civil war left is cleared without a step of its own. A save without the arrays gives every running war its 12 months from the first recount.
- A side is matched to an entry as `PREV->original_tag(PREV)` inside the entry's scope: the side's original tag against the static country. Written the other way round it may compare with a rebel's own `Dxx` tag.
- The 12 months are 12 ticks of `global.sandbox_host_months`: a war drops out at the first recount after the twelfth. The host advances it once a month, and it is seeded from HAI's `months_elapsed` when first read, so the start months an older save holds stay comparable. `months_elapsed` itself is per country and stops for an annexed one.
- `sandbox_civil_war_cap_reached` is a scripted trigger so focus files do not read the variable with a raw `compare`. Vanilla overlay `limit` / `trigger` blocks use `sandbox_civil_war_ai_allowed()` (`NOT` of `sandbox_civil_war_ai_blocked`). Do not write `sandbox_civil_war_ai_blocked = no`: custom `scripted_trigger = no` does not reliably invert.
- `$ai_civil_war_ignition_modifier` is `factor(0.25)` alone. Do not add a `factor(0)` cap block: a focus ignition is exempt from the cap and cooldown.
- `$ai_sandbox_modifier()` stays on those focuses. Order: sandbox 40, then 0.25, then party/Tyranny as today.
- Rebuild the counter on `on_weekly`, `on_civil_war_end`, and civil-war `on_declare_war`. Do not wait a week after a counted war ends to open a slot.
- `original_tag` of a rebel is usually the parent's. A dynamic `Dxx` tag with its own original_tag has no other side by original tag, so it counts only if it is one of a listed pair.
- Empty `t*` slots in `#sandbox` lines often print the logging country (the host on a pulse, SPR on a Spanish line), because the array slot is empty. Trust `cw=`, not `t*` tags.
- Compile after tagging `.include` files (`compile-after-hsl` rule), including `events/` and `common/decisions/` overlays.
- The cooldown is global (`sandbox_civil_war_cooldown`), rolled by `sandbox_civil_war_roll_cooldown()` at session start and again inside `update_sandbox_civil_war_count()` whenever the count drops to 0 (also when the last counted war becomes protracted), and decremented monthly by `sandbox_civil_war_cooldown_tick()` in the host country.
- The delay helper is `$sandbox_delay_mission_if_capped(_mission_)`: it adds 8 days to an **active** mission's timeout and logs `cw_defer`. The loop lives in `sandbox_delay_capped_cw_missions()` in core, which holds only vanilla ids; `sandbox_delay_capped_cw_missions_mod()` in each mod's per-mod catalog appends the ids that are not portable (vanilla adds `POL_sanation_left_irritation` / `POL_sanation_right_irritation`; the Rt56 catalog has its own tail without them, since Rt56 commented those decisions out). `on_weekly` calls the pair once per country, so every country's own active missions get the extension.
- The weekly retry helpers `sandbox_retry_ita_civil_war_fuse()`, `sandbox_retry_eth_civil_war_fuse()`, `sandbox_retry_sov_civil_war_fuse()`, `sandbox_retry_gre_civil_war_fuse()`, `sandbox_retry_per_civil_war_fuse()` and `sandbox_retry_est_civil_war_fuse()` fire the fuse **from `on_weekly`, in every country's scope**, each guarded by `original_tag(...)` and `not has_civil_war()`. They are the deferred-ignition path for a `on_activate`/`on_daily` fuse that a Pattern C skip would otherwise eat. A helper logs `cw_event` only when its event does not log itself: the ITA, ETH, SOV and PER events carry the line in their own `immediate`, so it appears once whichever path fires them; the GRE and EST events do not, and their helpers log it. The Soviet helper is AI-only and tells two fuses apart by the completed focus. With an ignition focus completed it never defers; it is the backstop for the event the focus queues, and both check `SOV_soviet_civil_war`, so the war starts once. With only `SOV_civil_war_triggered_flag` set, the war came from the daily roll. The roll sets that flag before it fires, and the flag stops both the next roll and the ignition focuses, so a discarded war would be lost; the helper logs `cw_defer NSB_soviet_civil_war_common.003` while blocked and fires `.003` again once the slot is free. `sandbox_log_waiting_cw_fuses()` is the read-only companion that logs `cw_defer` for the Pattern A fuse that cannot log itself (`on_daily_AST`). The Rt56-only `sfl.1` has its own, `sandbox_log_waiting_jap_sfl_fuse()` in this mod's scenarios catalog, called from `sandbox_arc_on_weekly()`.
- Backing liveness is `sandbox_in_civil_war()` on the ledger's kin side, not the backer's government. A `cw_back_kin[]` entry whose side still fights is kept even after the backer's government changed; only the `on_government_change` strict pass removes it.

## How to read `game.log`

First line is the version. In vanilla it is `#sandbox Mode Overhaul v0.7.0`; this fork prints its own banner, `#sandbox Mode Overhaul for The Road to 56 v0.7.0` (both match their `descriptor.mod`), so a grep written for the vanilla string misses the fork. Next is `sandbox_start historical=0` or `historical=1`.

| Token                         | When                                                                                                                                     | What to read                                                                                                                                                                                                                                                                                                                                                       |
|-------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `cw_pulse`                    | weekly, host                                                                                                                             | Census. Use `cw=` and `cap=`. The `N->N` arrow is the post-rebuild snapshot, not a weekly delta. Ignore `t*` for identity.                                                                                                                                                                                                                                         |
| `cw_count`                    | counter actually changed                                                                                                                 | Same fields; the arrow *is* the delta. A drop with no `cw_end` before it follows a `cw_protracted`. `1->1` is a war turning protracted as another is first counted.                                                                                                                                                                                                |
| `cw_protracted`               | recount, once per war                                                                                                                    | A counted war reached 12 months in the slot and stopped counting (ADR-0016). The war runs on; the `cw_count` line that follows shows the drop, and `cool=` the roll if the count reached 0.                                                                                                                                                                        |
| `cw_declare`                  | civil-war `on_declare_war`                                                                                                               | A civil war started. Arrow should be `N->N+1` (one war is 1, not one per side); Spain takes no slot, so its lines read `N->N`. `ai=0` if **either** ROOT or FROM is human (ROOT is often a Dxx rebel). `other=` is the other side - use that, not Dxx, to name the war. The war against the USA writes it from `.21`, not from `on_declare_war`, with `other=USA`. |
| `cw_loser`                    | `on_civil_war_end_before_annexation`                                                                                                     | The winner writes it while the loser still exists; `other=` is the loser. The count has not moved yet. Not written for the war against the USA.                                                                                                                                                                                                                    |
| `cw_end`                      | `on_civil_war_end`                                                                                                                       | A civil war ended. A counted war frees the slot the same day, and then a waiting fuse may fire that day or within a week; Spain's keeps the count. The war against the USA writes it from the recount that removes the mark, on the side that is left, `other=` the other one. After a rebel victory `other=` can name the winner; `cw_loser` has the loser.       |
| `cw_ignition` / `cw_root`     | focus `completion_reward`                                                                                                                | `ai=0` is the player. Neither root nor ignition is capped; a focus ignition is exempt.                                                                                                                                                                                                                                                                             |
| `cw_defer`                    | Pattern C skip this week                                                                                                                 | Tag + fuse id (mission id, `BBA_italy_civil_war.1`, `on_daily_AST`, `sfl.1`). Proves the AI is waiting, not that vanilla has not rolled yet. `mtg_usa_civil_war_fascists.20` while the cap holds the uprising.                                                                                                                                                     |
| `cw_event`                    | fuse actually fired                                                                                                                      | `spain.1` / `spain.10`, `election.11.b` / `12.b`, ITA retry. `ai=` is THIS (the country running the event), not a rebel. `mtg_usa_civil_war_fascists.20` when the uprising proceeds.                                                                                                                                                                               |
| `cw_drop`                     | Deferred fuse dropped: AFG retry (cap cleared, BoP state gone: fascism, war or civil war), or AFG / AUS range ended while still deferred | Fuse id (`AFG_total_government_influence` or `austria.104`). No event follows: the deferred war is dropped.                                                                                                                                                                                                                                                        |
| `cw_support`                  | weekly sweep, or `Back Kin Side`                                                                                                         | A major backs a civil-war kin side (feature: civil-war backing). `kin=` / `rival=` name the two sides, `rival=0` if none fights the kin side; `ai=0` for a human's `Back Kin Side`. Emitted once per (backer, war).                                                                                                                                                |
| `cw_withdraw`                 | `on_government_change`, or `Withdraw Backing`                                                                                            | A backer drops a kin side: on a government change it no longer matches (issue 04), or because the player took `Withdraw Backing` (issue 06). `kin=` names the dropped side; `ai=0` for a human.                                                                                                                                                                    |
| `statecraft_back_kin`         | `Back Kin Side`                                                                                                                          | Human major enrolled in a civil war: `cost=25`, `other=` is the kin side. Paired with the `cw_support` line the same click writes.                                                                                                                                                                                                                                 |
| `statecraft_withdraw_backing` | `Withdraw Backing`                                                                                                                       | Human major ended a backing: `cost=0`. Paired with `cw_withdraw`.                                                                                                                                                                                                                                                                                                  |

**Fail the cap** if an event/mission ignition other than Spain's starts while `cap=1` or `cool>0`, or if `cw=` rises without a focus ignition behind it. `cool=` is months left in the cooldown (0 = inactive). A player (`ai=0`) is unrestricted.

**Name an ungated fuse:** an AI `cw_declare` that raises the count with no `cw_ignition`, `cw_event`, or `cw_defer` for that original_tag in the days before it. v0.1.1 playtest extras (AST, GRE, MEX, LIT, PER, POL, ITA) must now show `cw_defer` or `cw_event` first. A new extra without those tokens is a hole (NSB events, `bftb_greece.105` from `.100`, `bftb_greece.218`).

**Silent by design:** Pattern A (`+trigger`), Pattern B skip (`ai_chance` 0) and Pattern D (`ai_will_do` 0) do not log the *deferral*: while the cap is full the event / option / decision is discarded, so no `cw_*` line is emitted. A Pattern A overlay may still log `cw_event` when the event fires once the cap frees (e.g. Ethiopia). Prove them by the fail rule above, not by a defer line. (Pattern C logs `cw_defer`; a dropped AFG BoP or AUS heimwehr deferral logs `cw_drop`.)

Historical: after `sandbox_start historical=1` the rest of the log must not contain `cw_`. Overlay files still exist; their gates require sandbox mode, so they are no-ops.

## The fuse guard in this fork

`.scratch/scripts/check_cw_fuses.py` is shared from core and is byte-identical in both mods. Its baseline is **per mod** and is no longer synced: core does not carry `check_cw_fuses_baseline`, and each mod's baseline is built from its own merged roots. The script takes one or more roots in override order (`check_cw_fuses.py <root> [<root> ...] [--update]`; a later root wins at the same relative path). With a single root it behaves as before.

This fork's baseline is built from the merged tree, vanilla first, then the Rt56 workshop, then the fork: `python -I .scratch/scripts/check_cw_fuses.py "<Hearts of Iron IV>" "<workshop 820260968>" "<this mod>"`. The baseline holds every `start_civil_war` and `add_civil_war_target` the merged tree carries outside `common/national_focus` (241 sites at the last rebuild), so vanilla fuses, Rt56 fuses and the fork's own fuses are all recorded. Run the same command without `--update` to check; it fails on a fuse that is not in the baseline. Add `--update` with the same three roots only after the new fuse is gated or routed into the fuse lists above. `_sandbox` keeps its single vanilla-root baseline (141 sites) and its own run.

What the guard counts as a site:

- `start_civil_war` and `add_civil_war_target`, matched as substrings, so a call to a wrapper effect (`SOV_start_civil_war = yes`) is a site too. `add_civil_war_target` counts because a war declared on a released tag becomes a civil war without any `start_civil_war` (the MPL collapse above). A block whose own name holds the token (`SOV_start_civil_war = {`) is a definition: it names the sites in its body and is not one.
- The scanned dirs include `common/bop`. Until the last rebuild the list named `common/balance_of_power`, which does not exist, so no BoP fuse was ever scanned. A BoP site is named after its range (or side) id, not the BoP id, so a new fuse in another range of the same BoP cannot hide behind an old site.
- Lines inside an `effect_tooltip` / `custom_effect_tooltip` block are display-only and skipped. The rebuild dropped the tooltip-only sites this way (the ENG imperialist-coup decisions, `EST_stomp_the_vaps`, `germany.60` / `.63` / `.64`, `AFG_march_on_tehran` and others); their real fuses stay in the baseline.

The `add_civil_war_target` sites found at that rebuild, and their state:

- `lar_spain.2` / `.7` / `.8` / `.9` / `.10` and `05_lar_on_actions` `on_capitulation`: the Spanish Civil War, exempt (ADR-0012).
- `MPL_trigger_collapse_ISR` / `MPL_trigger_collapse_PAL`: gated at `mandate_palestine.510` (Pattern C, above).
- `ROM_setup_civil_war`: reached only from the tagged focus ignition `ROM_the_peoples_revolution` of the vanilla TTBE tree, which the fork loads (`common/national_focus/romania_ttbe.txt`). The focus carries `$ai_civil_war_ignition_modifier()`, as in `_sandbox`.
- `SOV_start_civil_war`: not new, the old guard misnamed it `SOV_set_up_civil_war_army_fractions`; its callers were already in the baseline.
- `EGY_calculate_sudanese_separatism`: run by the re-arming `EGY_sudanese_agitation` mission timeout (EGY vs SUD); the mission is in the Pattern C delay tail.
- `egypt.39`: option `egypt.39.c` is the war; Pattern B with a created `ai_chance` (above).
- `GER_civil_war_declare_wars`: run by both options of `r56.ger.25`, which only the focus `GER_political_turmoil` queues; the focus is tagged as an ignition.
- `venezuela.33`: queued only by the focus `VEN_rebellion`, which is tagged as an ignition.

Do not run a plain `sync_core.py` in this fork; use `--check` only. The fork's baseline is not core's, and it must not be replaced by an older copy.

## Acceptance checklist

Log-first. Observer sandbox unless the item says human or aiview. Tick only when the grep holds (compound items split so a partial pass is visible).

- [x] First `#sandbox` line is the current version; next is `sandbox_start historical=0`.
- [ ] Spain 1936 on its vanilla schedule, whatever `cw=` and `cool=` say: `cw_event spain.1` / `spain.10` / `lar_spain.2`. Its war takes no slot (ADR-0015): no `cw_count` line follows, and any `cw_declare` for a later side has the same number on both sides of the arrow.
- [ ] No `cw_defer spain`, `cw_defer SPA_military_plot_nationalists` or `cw_defer SPR_military_plot_republicans` anywhere. With only the Spanish war running, `cw_pulse` shows `cw=0 cap=0`.
- [ ] Session pinned to arc 18: `cw_event new_ger.1` while `cap=1` or `cool=` is above 0, then a `cw_count` arrow of +1. With another war running, `cw` above `cap` is expected (ADR-0014).
- [ ] SOV ignition focus while capped: `cw_event` for its war within a week and no `cw_defer NSB_*` after the focus. Daily roll while capped: weekly `cw_defer NSB_soviet_civil_war_common.003`, then the war's `cw_event` once the slot is free.
- [ ] USA fascist branch while capped: `cw_event mtg_usa_civil_war_democrats.20` 180 or 280 days after `.2`.
- [ ] Human SPR: `cw_event spain.1` (or `lar_spain.2`) with `ai=0`; any `cw_declare` has `ai=0` and an unchanged count.
- [ ] While the Spanish war runs, one event/mission war may start beside it: `cw_event`, or `cw_defer` and later `cw_declare`, with the arrow `0->1`; a focus ignition (`cw_ignition`) may overlap it.
- [ ] The Spanish war ends: `cw_end` with an unchanged count, and `cool=` does not rise.
- [ ] The other war ends while Spain fights on: `cw_end` with `1->0`, then `cool=` shows the rolled months (the roll can be 0).
- [ ] Majors still back the Spanish sides: `cw_support` for the Spanish war, even at `cw=0`.
- [ ] A counted war that runs 12 months: `cw_protracted` for its tag about 12 months after its `cw_count` rise, then `cw_count` with `1->0` and `cool=` showing the rolled months, while the war goes on (no `cw_end`).
- [ ] After that, once `cool=0`, a waiting event/mission fuse may fire beside the protracted war: no more `cw_defer` for it, then its `cw_event` or `cw_declare` with `0->1`.
- [ ] `cw_protracted` appears once per war, never for Spain, and a later civil war of the same tag counts again from its own start.
- [ ] The uprising against the USA from an event route while the cap holds: `cw_defer mtg_usa_civil_war_fascists.20` weekly, no CSA state and no war; once free, `cw_event`, then `cw_declare` with `0->1` and `other=USA` on the CSA line.
- [ ] The same war from a focus: `cw_ignition` on the focus and no `cw_defer`, even with the slot held.
- [ ] While it runs: one `cw_count` rise (not 2), each matching major writes one `cw_support` with `rival=` the other side, `kin=USA` for a major that matches both, and event ignitions log `cw_defer`.
- [ ] It ends: `cw_end` within a week, the count falls, `cool=` shows the roll, and a later USA-CSA war writes no `cw_` line.
- [ ] Arc 12: `sc_derail aggressor_civil_war` after 18 months of it, not 12.
- [ ] No AI event/mission `cw_declare` that raises the count while `cap=1` or `cool>0`, except a spy coup. v0.1.1 hit 8 via event/mission after `cap=1`; that must not recur through 1938.
- [ ] Capped ITA BoP: `cw_defer BBA_italy_civil_war.1` weekly while the range is active; after `cw_end`, `cw_event BBA_italy_civil_war.1` (same week or next).
- [ ] Capped AFG BoP, then AFG turns fascist (or enters a war) before the cap clears: `cw_defer AFG_total_government_influence` weekly, then `cw_drop AFG_total_government_influence` once the cap clears, and no `cw_event` for it.
- [ ] Capped MPL collapse: `cw_defer mandate_palestine.510` when `.510` fires and weekly while blocked; once the cap clears, `cw_event mandate_palestine.510`, then a `cw_count` arrow of +2 (PAL and ISR).
- [ ] Capped AFG or AUS range that ends before the cap clears (the power balance leaves its range while the flag is set): `cw_defer` weekly while capped, then `cw_drop AFG_total_government_influence` (or `cw_drop austria.104`) at the range end, and no `cw_event` for that fuse.
- [x] Capped Cedillo / peasants / veterans with the mission already ticking: `cw_defer MEX_mission_cedillos_rebellion` (or `POL_peasants_strike` / `AST_veterans_revolt` / `on_daily_AST`); after `cw_end`, the timeout may fire within a week (no more defer, then `cw_declare`). `POL_peasants_strike` is gated in its own decision file (`common/decisions/POL.include` puts `sandbox_civil_war_ai_allowed()` on the decision's `activation`), not through the weekly mission-delay loop.
- [ ] `cw_root USA_america_first` may appear while `cap=1`. A focus ignition (`cw_ignition USA_ally_with_the_silver_shirts` / `USA_union_representation_act`) is exempt, so it may appear at `cap=1`; only event/mission ignitions must wait.
- [ ] Human USA ignition or human Mexico Cedillo timeout at `cap=1`: `cw_ignition` / `cw_declare` with `ai=0`; no `cw_defer` from that player tag.
- [ ] Historical: `sandbox_start historical=1`, then no `cw_` lines. Vanilla Spain 1936 still happens in-game.
- [ ] aiview (in-game, not the log) on an ignition focus: sandbox 40 x 0.25 = 10, times party/Tyranny, at any cap (a focus ignition is not capped).
- [ ] A war whose sides share one government group (POL vs D08, TUR vs D09): each matching major writes one `cw_support`, `kin=` the original tag and `rival=` the other side.
- [ ] Spain: a major matching the Republic and rebel sides writes one `cw_support`, `kin=SPR`, with `rival=` a side that fights SPR.
- [ ] A major that matches only two or more rebel sides of a war writes no `cw_support` for it; a war with one matching side is backed, rebel or government.
- [ ] No `cw_support` line names the backer's own tag in `rival=`; an unresolved rival reads `rival=0`.
- [ ] `Back Kin Side` lists at most one side per war, the one the AI would back, and none for a war the human already backs.
- [ ] Human `Civil-war backing`: as a human major while an AI civil war runs, `Back Kin Side` lists the kin side and nothing else; clicking it writes `statecraft_back_kin cost=25 other=<kin>` plus `cw_support ... ai=0`, and the next monthly tick sends `infantry_equipment` from the player's stockpile.
- [ ] `Withdraw Backing` writes `statecraft_withdraw_backing` plus `cw_withdraw kin=<side> ai=0`, the two opinion modifiers are gone and no equipment moves the following month.
- [ ] Ending that civil war, or a `Back Kin Side` pick whose government group then changes under the player, drops the ledger entry with `cw_withdraw` and stops the grant without a click - and auto-enrols nothing for the human.
- [ ] An AI backer below 20% stability changes government: `cw_withdraw ... ai=1` for each side it no longer matches, and no `cw_support`.
- [ ] A backing ends (war over, government change, `Withdraw Backing`) while the kin side exists: its military access to the backer is gone unless it had it before, and in `aiview` the lend-lease and volunteer strategies toward it are back to their earlier value.
- [ ] An AI backer that lost major status or has its own civil war: within a week of the backed war ending, both opinion modifiers toward its sides are gone.
- [ ] A human major with no backing shows `Withdraw Backing` nowhere (`sandbox_cw_human_backer` is false on an empty ledger), and an AI major never writes `statecraft_back_kin`.

## Out of scope for this iteration

- Rewriting Spain, Cedillo, or any `start_civil_war` payload (states, ideology, OOBs).
- Player decisions "start / join a civil war" besides applying the same AI gate as other decisions.
- Spy coup operations (`00_operations.txt`). They can still start an AI civil war past the cap. This is deliberate: the coup is the spy system's outcome, not a scripted civil-war fuse, and a spy-coup `cw_declare` is an allowed exception to the acceptance rule.
- (Stability-crisis missions moved in scope: the v0.2 playtest showed they cluster - see Coverage.)
- News events / notifications about the cap.
- A game rule for the cap. Hard-code 1; promote to a rule only if testers want it tighter.

## Second iteration (not blocking)

- **Human `Civil-war backing` via Statecraft** (ADR-0010) is shipped, see "Human backing" above: `Back Kin Side` / `Withdraw Backing` in `sandbox_statecraft`, sharing the AI enrolment helper, the monthly grant and the weekly prune while auto-enrolment stays AI-only.
- If the 1936 cluster is still too hot because many AIs *finish* the branch the week Spain starts: lower root 0.25, or delay ignition with `days = 30` only when the cap is reached (hidden event) - that second option is a content change, not a weight change, and needs a separate pass.
- Reserving a slot for Spain: closed by ADR-0012 and ADR-0015 (Spain is exempt from the cap and takes no slot).
- Count "player's civil war" toward the cap or not (currently it does, which is what we want; a Spanish war is the exception, whoever plays it, ADR-0015).
- `stability.3` is now gated (see Coverage); revisit if the mission delay proves too weak.
