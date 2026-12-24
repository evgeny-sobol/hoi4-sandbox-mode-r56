# Target default Rt56 focus trees and gate Latin American targets on ToA

Status: accepted

## Context

Expanding `_sandbox-r56` to match `_sandbox`'s expanded scenario pool (see
`_sandbox` ADR-0014: DLC-gated arcs, multi-arc aggressors with uniform arc
rolls, and optional `gate.civil_war_max_months`) runs into two Road to 56
constraints:

1. Rt56 exposes 23 `<TAG>_focus_tree_selection` game rules that swap between
   `STANDARD_TREE` and `R56_TREE`. Under default Rt56 rules, `GER`, `CHI`,
   `POL`, `ROM`, and `FRA` use Rt56-native or reworked trees whose focus IDs
   differ from vanilla (for example, `GER_die_letzte_verschwoerung` instead of
   `GER_oppose_hitler_ww`, and `KMT_*` instead of `CHI_*_sea`), while `HUN`
   loads `wuw_hungarian_focus` when Gotterdammerung is active.
2. In Rt56 without *Trial of Allegiance*, `USA` places blanket guarantees on
   every Latin American country, making any arc that targets Latin American
   states (`COL`, `BRA`, `POR` vs `BRA`) collapse to `deterred` under Force
   Assessment. With *Trial of Allegiance*, those guarantees are replaced by
   `USA_monroe_doctrine_enforcer` and the `south_american_events.50` event.

## Decision

1. **Follow `_sandbox` ADR-0014 for pool mechanics**: Use `has_dlc` in
   `eligible`, keep a single uniform pool across majors and regional powers,
   and use optional `gate.civil_war_max_months` for scripted civil-war arcs.
2. **Target default Rt56 tree selections**: Author every `_sandbox-r56` arc
   against the focus tree Rt56 loads by default (no manual game-rule flips
   required). Use `GER_die_letzte_verschwoerung` for Germany's second arc,
   `KMT_*` for Nationalist China, `wuw_HUN_*` for Hungary, and remapped Rt56
   IDs for `POL`, `ROM`, and `FRA`.
3. **Add four Rt56-exclusive regional arcs**: Alongside the 12 parity arcs,
   add `COL` (Gran Colombia), `SAU` (Arabian Expansion), `YUG` (Greater
   Yugoslavia), and `POR` (1821 Brazil Revenge).
4. **Gate Latin American target arcs on `Trial of Allegiance`**: Require
   `has_dlc = ["Trial of Allegiance"]` on `COL`, `BRA`, and `POR` (whose
   target is `BRA`), even when the aggressor's own Rt56 focus tree is
   DLC-free.

## Considered Options

- **Require players to switch Rt56 game rules to `STANDARD_TREE` (rejected).**
  Would reuse vanilla IDs for `GER` and `CHI`, but breaks out-of-the-box
  Rt56 play and throws away Rt56's signature trees.
- **Allow `COL` and `POR` without ToA (rejected).**
  Without ToA, US blanket guarantees make Latin American targets unwinnable
  under Force Assessment, causing guaranteed `deterred` derails.

## Consequences

- `_sandbox-r56` gains 16 new arcs (12 parity + 4 Rt56 exclusives), split
  into Wave 1 (8 clean arcs) and Wave 2 (8 civil-war/deep arcs).
- Compiled `.include` splices in `_sandbox-r56` must always compile against
  Rt56 workshop files (`r56-overlay.md`), never copied raw from `_sandbox`.
