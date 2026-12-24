# A civil war the live arc requires ignores the AI civil-war cap

Status: accepted, amended by ADR-0016

## Context

Some arcs cannot advance without a civil war in their aggressor: the regime
change happens inside that war, and the next focuses need a flag or a ruling
ideology that only the war sets. If the war is an event/mission ignition, the
civil-war cap and the cooldown hold it back, and the arc blocks itself.

Arc 18 (`last_conspiracy`, GER) showed it. Both focuses that follow
`GER_die_letzte_verschwoerung` need the flag that `new_ger.1` sets, and
`new_ger.1` is the Valkyrie war. Three decisions queue it, and the ignition
overlay gave all three zero AI weight, then discarded the event as well. In the
Rt56 session of 2026-12-18 Germany completed the focus on 1936-03-11; the
cooldown ran until the Spanish Civil War took the slot in July 1936, the slot
was never free again, and the arc derailed with `no_regime_change` on
1938-07-01.

An audit of every arc spec in both mods found one more arc that can meet a
capped fuse: arc 19 (`romanov_russia`, SOV). Its focus route is a focus
ignition (ADR-0006). The same war can also come from the daily paranoia roll in
`on_daily_SOV`, which Rt56 opens to the AI and which locks the focus route.

## Decision

A civil war that the live arc cannot advance without ignores the cap and the
cooldown.

- The exemption is per arc and per civil war, not per country. Each required
  war has its own trigger in
  `common/scripted_triggers/99_sandbox_scenario_triggers.hsl`, and only the
  fuses of that war read it:
  - `sandbox_arc_requires_valkyrie_war()` (arc 18): the three Valkyrie
    decisions and `new_ger.1`.
  - `sandbox_arc_requires_soviet_war()` (arc 19):
    `NSB_Soviet_fascist_civil_war.001` and the Soviet weekly retry.
- It holds only while that arc is live and THIS is the driving aggressor
  (`is_live_scenario_driving_aggressor()`). The wider
  `is_live_scenario_aggressor()` also matches declared targets.
- The war still counts in `sandbox_civil_war_count`: it occupies the slot, and
  the cooldown follows its end, as for a focus ignition.
- Arc numbers differ between the mods, so the number stays in the per-mod file.
  Core calls the trigger by name, and each mod defines it.

## Considered Options

- **Exempt the aggressor country while its arc is live (rejected).** Germany
  has many other event/mission fuses. Lifting the cap for all of them brings
  back the pile-up the cap exists to prevent.
- **Exempt `new_ger.1` always (rejected).** Outside the arc the Valkyrie war is
  an ordinary decision ignition, and nothing depends on its date.
- **Reserve the slot for the arc (rejected).** With a cap of 1, no other AI
  event/mission war could start until the arc reached its own.

## Consequences

- `cw_count` can rise above `cap` right after `cw_event new_ger.1` or
  `cw_event NSB_Soviet_fascist_civil_war.001`. That is expected while the arc is
  live, as it is for a focus ignition. Spain takes no slot (ADR-0015).
- A new arc whose regime change runs through a capped fuse needs its own
  trigger and a read of it at each fuse. Renumbering an arc means changing the
  number in the trigger.
