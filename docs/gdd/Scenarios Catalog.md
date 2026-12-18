# Scenarios Catalog

Generated from `docs/scenarios/*.toml` by `core/tools/build_scenario_catalog.py` -
do not edit by hand. The arc schema lives in `docs/gdd/Scenarios.md`.

## Reading a diagram

- `([id])` rounded - a branch entry / path root.
- `[[id]]` double-bordered - a key focus the director boosts and logs.
- `[id]` plain - an intermediate prerequisite, boosted as part of the path closure.
- `A --> B` - B requires A.
- `A x--x B` - mutually exclusive: taking one hides the other.

## United States

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| - | USA | Fascist america scenario | CAN, MEX |  | `ally_with_the_silver_shirts`, `recruit_the_free_corps`, `work_with_the_bund`, `voter_registration_act`, `national_prosperity_program`, `privatize_the_TVA`, `de_regulate_the_banking_sector`, `national_employment_strategy`, `honor_the_confederacy` | draft |
| 12 | USA | Communist america scenario | ENG, FRA | JAP, GER | `continue_the_new_deal`, `wpa`, `agricultural_adjustment_act`, `suspend_the_presecution`, `reach_out_to_the_ware_group`, `end_monarchism`, `shatter_the_empires` | ready |

### Arc -: Fascist america scenario

The non-historical arc: a fascist America turns on the hemisphere. The name is
fiction - the vanilla mechanics deliver a non-aligned "American Junta" (the
civil-war regime), so the join filter reads non-aligned, not fascism. The arc
holds its clock until that regime change, then releases claims and incidents at
the crises rung and ultimatums plus join offers at peak.

**Telemetry labels**: `sc_goal`: ; `sc_justify`: .

```mermaid
flowchart TD
    subgraph arc0
        USA_adjusted_compensation_act["USA_adjusted_compensation_act"]
        USA_ally_with_the_silver_shirts[["USA_ally_with_the_silver_shirts"]]
        USA_america_first["USA_america_first"]
        USA_de_regulate_the_banking_sector[["USA_de_regulate_the_banking_sector"]]
        USA_empower_the_huac["USA_empower_the_huac"]
        USA_extend_the_chinese_exclusion_acts["USA_extend_the_chinese_exclusion_acts"]
        USA_honor_the_confederacy[["USA_honor_the_confederacy"]]
        USA_invite_foreign_support["USA_invite_foreign_support"]
        USA_labour_management_relations_act["USA_labour_management_relations_act"]
        USA_national_employment_strategy[["USA_national_employment_strategy"]]
        USA_national_prosperity_program[["USA_national_prosperity_program"]]
        USA_privatize_the_TVA[["USA_privatize_the_TVA"]]
        USA_recruit_the_free_corps[["USA_recruit_the_free_corps"]]
        USA_reestablish_the_gold_standard(["USA_reestablish_the_gold_standard"])
        USA_send_lindbergh_to_germany["USA_send_lindbergh_to_germany"]
        USA_voter_registration_act[["USA_voter_registration_act"]]
        USA_work_with_the_bund[["USA_work_with_the_bund"]]
        USA_adjusted_compensation_act --> USA_labour_management_relations_act
        USA_ally_with_the_silver_shirts --> USA_invite_foreign_support
        USA_ally_with_the_silver_shirts --> USA_national_prosperity_program
        USA_america_first --> USA_ally_with_the_silver_shirts
        USA_america_first --> USA_extend_the_chinese_exclusion_acts
        USA_de_regulate_the_banking_sector --> USA_national_employment_strategy
        USA_empower_the_huac --> USA_voter_registration_act
        USA_extend_the_chinese_exclusion_acts --> USA_empower_the_huac
        USA_invite_foreign_support --> USA_send_lindbergh_to_germany
        USA_labour_management_relations_act --> USA_empower_the_huac
        USA_national_employment_strategy --> USA_honor_the_confederacy
        USA_national_prosperity_program --> USA_de_regulate_the_banking_sector
        USA_national_prosperity_program --> USA_privatize_the_TVA
        USA_privatize_the_TVA --> USA_national_employment_strategy
        USA_reestablish_the_gold_standard --> USA_adjusted_compensation_act
        USA_reestablish_the_gold_standard --> USA_america_first
        USA_send_lindbergh_to_germany --> USA_recruit_the_free_corps
        USA_send_lindbergh_to_germany --> USA_work_with_the_bund
        USA_work_with_the_bund --> USA_honor_the_confederacy
    end
```

### Arc 12: Communist america scenario

The anti-imperial arc: America continues the New Deal, courts the Ware
group while communist support builds past the threshold the later
focuses demand, ends monarchism abroad and shatters the empires. The
variant roll picks the Atlantic pair (ENG, FRA) or the Pacific pair
(JAP, GER); the ladder releases claims and incidents at the crises rung
and ultimatums plus join offers at peak. No hold gate: the trunk runs
under a democratic government and the gate focuses ask for communist
support, not a communist government.

**Telemetry labels**: `sc_goal`: eng_on_usa, fra_on_usa, ger_on_usa, jap_on_usa, usa_on_eng, usa_on_fra, usa_on_ger, usa_on_jap; `sc_justify`: usa_on_eng, usa_on_fra, usa_on_ger, usa_on_jap.

```mermaid
flowchart TD
    subgraph arc12
        USA_agricultural_adjustment_act[["USA_agricultural_adjustment_act"]]
        USA_continue_the_new_deal(["USA_continue_the_new_deal"])
        USA_end_monarchism[["USA_end_monarchism"]]
        USA_reach_out_to_the_ware_group[["USA_reach_out_to_the_ware_group"]]
        USA_shatter_the_empires[["USA_shatter_the_empires"]]
        USA_suspend_the_presecution[["USA_suspend_the_presecution"]]
        USA_wpa[["USA_wpa"]]
        USA_agricultural_adjustment_act --> USA_reach_out_to_the_ware_group
        USA_continue_the_new_deal --> USA_suspend_the_presecution
        USA_continue_the_new_deal --> USA_wpa
        USA_end_monarchism --> USA_shatter_the_empires
        USA_reach_out_to_the_ware_group --> USA_end_monarchism
        USA_suspend_the_presecution --> USA_reach_out_to_the_ware_group
        USA_wpa --> USA_agricultural_adjustment_act
    end
```

## Germany

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 1 | GER | Nazi germany scenario | CZE, POL | FRA, ENG | `remilitarize_the_rhineland`, `anschluss`, `demand_sudetenland`, `danzig_or_war`, `around_maginot`, `war_with_france` | ready |
| 18 | GER | Last conspiracy scenario | SOV | ITA, USA | `die_letzte_verschwoerung`, `found_the_german_interim_government`, `found_the_new_german_state`, `vanquish_the_eastern_threat`, `die_letzte_verschwoerung`, `found_the_german_interim_government`, `found_the_new_german_state`, `clear_the_facist_lair`, `blitzkrieg_across_the_pacific` | ready |

### Arc 1: Nazi germany scenario

The historical arc: Germany remilitarizes, absorbs Austria, pressures
Czechoslovakia and Poland through ultimatums, then turns on France. The
variant roll picks the eastern pair (CZE, POL) or the western pair
(FRA, ENG); the ladder releases claims and incidents at the crises rung
and ultimatums plus join offers at peak.

**Telemetry labels**: `sc_goal`: cze_on_ger, eng_on_ger, fra_on_ger, ger_on_cze, ger_on_eng, ger_on_fra, ger_on_pol, pol_on_ger; `sc_justify`: ger_on_cze, ger_on_eng, ger_on_fra, ger_on_pol.

```mermaid
flowchart TD
    subgraph arc1
        GER_anschluss[["GER_anschluss"]]
        GER_around_maginot[["GER_around_maginot"]]
        GER_danzig_or_war[["GER_danzig_or_war"]]
        GER_demand_sudetenland[["GER_demand_sudetenland"]]
        GER_fate_of_czechoslovakia["GER_fate_of_czechoslovakia"]
        GER_first_vienna_award["GER_first_vienna_award"]
        GER_operation_weserubung["GER_operation_weserubung"]
        GER_reassert_eastern_claims["GER_reassert_eastern_claims"]
        GER_remilitarize_the_rhineland(["GER_remilitarize_the_rhineland"])
        GER_reorganize_the_wehrmacht["GER_reorganize_the_wehrmacht"]
        GER_war_with_france[["GER_war_with_france"]]
        GER_anschluss --> GER_demand_sudetenland
        GER_anschluss --> GER_reassert_eastern_claims
        GER_around_maginot --> GER_war_with_france
        GER_danzig_or_war --> GER_around_maginot
        GER_danzig_or_war --> GER_operation_weserubung
        GER_demand_sudetenland --> GER_first_vienna_award
        GER_first_vienna_award --> GER_fate_of_czechoslovakia
        GER_operation_weserubung --> GER_war_with_france
        GER_reassert_eastern_claims --> GER_danzig_or_war
        GER_remilitarize_the_rhineland --> GER_reorganize_the_wehrmacht
        GER_reorganize_the_wehrmacht --> GER_anschluss
    end
```

### Arc 18: Last conspiracy scenario

The conspiracy arc: Germany's conspirators end the old regime from
within, found an interim government and a new German state, then turn
outward - east against Moscow in variant A, or south and across the
Pacific against Rome and Washington in variant B. The arc holds its
clock until the regime change lands and tolerates a longer civil war
than the standard cap while the conspiracy fights through. The ladder
releases claims and incidents at the crises rung and ultimatums plus
join offers at peak.

**Telemetry labels**: `sc_goal`: ger_on_ita, ger_on_sov, ger_on_usa, ita_on_ger, sov_on_ger, usa_on_ger; `sc_justify`: ger_on_ita, ger_on_sov, ger_on_usa.

```mermaid
flowchart TD
    subgraph arc18
        GER_a_human_face_for_europe["GER_a_human_face_for_europe"]
        GER_a_new_reich["GER_a_new_reich"]
        GER_ally_chiang_kai_shek["GER_ally_chiang_kai_shek"]
        GER_anti_comintern_pact(["GER_anti_comintern_pact"])
        GER_asia_department["GER_asia_department"]
        GER_befriend_china["GER_befriend_china"]
        GER_befriend_japan["GER_befriend_japan"]
        GER_blitzkrieg_across_the_pacific[["GER_blitzkrieg_across_the_pacific"]]
        GER_build_a_pakt_around_berlin["GER_build_a_pakt_around_berlin"]
        GER_clear_the_facist_lair[["GER_clear_the_facist_lair"]]
        GER_die_letzte_verschwoerung(["GER_die_letzte_verschwoerung"])
        GER_found_the_german_interim_government[["GER_found_the_german_interim_government"]]
        GER_found_the_new_german_state[["GER_found_the_new_german_state"]]
        GER_heed_von_neuraths_concerns(["GER_heed_von_neuraths_concerns"])
        GER_japanese_naval_cooperation["GER_japanese_naval_cooperation"]
        GER_kill_hitler(["GER_kill_hitler"])
        GER_move_to_restore_brest_litovsk["GER_move_to_restore_brest_litovsk"]
        GER_negotiate_old_colonies_in_the_east["GER_negotiate_old_colonies_in_the_east"]
        GER_rally_the_monarchists["GER_rally_the_monarchists"]
        GER_reaffirm_territorial_claims["GER_reaffirm_territorial_claims"]
        GER_reapproach_the_west["GER_reapproach_the_west"]
        GER_rekindle_the_franco_german_rivalry["GER_rekindle_the_franco_german_rivalry"]
        GER_restore_the_central_powers["GER_restore_the_central_powers"]
        GER_restore_the_empire["GER_restore_the_empire"]
        GER_return_of_conservative_exiles["GER_return_of_conservative_exiles"]
        GER_sentinels_of_the_pacific["GER_sentinels_of_the_pacific"]
        GER_solve_the_danzig_issue["GER_solve_the_danzig_issue"]
        GER_south_east_asian_natural_wealth["GER_south_east_asian_natural_wealth"]
        GER_step_back_into_the_international_community["GER_step_back_into_the_international_community"]
        GER_support_freikorps["GER_support_freikorps"]
        GER_vanquish_the_eastern_threat[["GER_vanquish_the_eastern_threat"]]
        GER_a_human_face_for_europe --> GER_vanquish_the_eastern_threat
        GER_a_new_reich --> GER_restore_the_empire
        GER_ally_chiang_kai_shek --> GER_south_east_asian_natural_wealth
        GER_anti_comintern_pact --> GER_befriend_japan
        GER_asia_department --> GER_befriend_china
        GER_asia_department --> GER_befriend_japan
        GER_befriend_china --> GER_ally_chiang_kai_shek
        GER_befriend_japan --> GER_japanese_naval_cooperation
        GER_befriend_japan --> GER_negotiate_old_colonies_in_the_east
        GER_build_a_pakt_around_berlin --> GER_a_human_face_for_europe
        GER_die_letzte_verschwoerung --> GER_found_the_german_interim_government
        GER_die_letzte_verschwoerung --> GER_found_the_new_german_state
        GER_die_letzte_verschwoerung --> GER_step_back_into_the_international_community
        GER_heed_von_neuraths_concerns --> GER_step_back_into_the_international_community
        GER_japanese_naval_cooperation --> GER_sentinels_of_the_pacific
        GER_kill_hitler --> GER_rally_the_monarchists
        GER_move_to_restore_brest_litovsk --> GER_vanquish_the_eastern_threat
        GER_negotiate_old_colonies_in_the_east --> GER_sentinels_of_the_pacific
        GER_negotiate_old_colonies_in_the_east --> GER_south_east_asian_natural_wealth
        GER_rally_the_monarchists --> GER_return_of_conservative_exiles
        GER_rally_the_monarchists --> GER_support_freikorps
        GER_reaffirm_territorial_claims --> GER_rekindle_the_franco_german_rivalry
        GER_reaffirm_territorial_claims --> GER_solve_the_danzig_issue
        GER_reapproach_the_west --> GER_clear_the_facist_lair
        GER_rekindle_the_franco_german_rivalry --> GER_clear_the_facist_lair
        GER_restore_the_central_powers --> GER_asia_department
        GER_restore_the_empire --> GER_restore_the_central_powers
        GER_return_of_conservative_exiles --> GER_a_new_reich
        GER_sentinels_of_the_pacific --> GER_blitzkrieg_across_the_pacific
        GER_solve_the_danzig_issue --> GER_move_to_restore_brest_litovsk
        GER_south_east_asian_natural_wealth --> GER_blitzkrieg_across_the_pacific
        GER_step_back_into_the_international_community --> GER_build_a_pakt_around_berlin
        GER_step_back_into_the_international_community --> GER_reaffirm_territorial_claims
        GER_step_back_into_the_international_community --> GER_reapproach_the_west
        GER_support_freikorps --> GER_a_new_reich
        GER_a_human_face_for_europe x--x GER_move_to_restore_brest_litovsk
        GER_befriend_china x--x GER_befriend_japan
        GER_found_the_german_interim_government x--x GER_found_the_new_german_state
        GER_reapproach_the_west x--x GER_rekindle_the_franco_german_rivalry
    end
```

## Italy

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 2 | ITA | Fascist italy scenario | ENG, FRA | YUG, SWI | `ethiopian_war_logistics_bba`, `italian_highways_bba`, `culto_del_duce`, `strengthen_the_regime`, `subdue_the_sentinels`, `ethiopian_war_logistics_bba`, `italian_highways_bba`, `culto_del_duce`, `strengthen_the_regime`, `all_roads_lead_to_rome` | ready |

### Arc 2: Fascist italy scenario

The historical arc: Italy consolidates at home and in Ethiopia, then presses
its rivals around the Mediterranean. The variant roll picks the western pair
(ENG, FRA) or the Adriatic-Alpine pair (YUG, SWI); the ladder releases claims
and incidents at the crises rung and ultimatums plus join offers at peak.

**Telemetry labels**: `sc_goal`: eng_on_ita, fra_on_ita, ita_on_eng, ita_on_fra, ita_on_swi, ita_on_yug, swi_on_ita, yug_on_ita; `sc_justify`: ita_on_eng, ita_on_fra, ita_on_swi, ita_on_yug.

```mermaid
flowchart TD
    subgraph arc2
        ITA_agents_of_the_church["ITA_agents_of_the_church"]
        ITA_all_roads_lead_to_rome[["ITA_all_roads_lead_to_rome"]]
        ITA_bend_the_bars["ITA_bend_the_bars"]
        ITA_blackshirt_loyalty["ITA_blackshirt_loyalty"]
        ITA_christian_democracy["ITA_christian_democracy"]
        ITA_consolidate_power["ITA_consolidate_power"]
        ITA_conspiracies_in_the_shadows["ITA_conspiracies_in_the_shadows"]
        ITA_cooperate_with_moderates["ITA_cooperate_with_moderates"]
        ITA_crush_opposition["ITA_crush_opposition"]
        ITA_culto_del_duce[["ITA_culto_del_duce"]]
        ITA_democratic_king["ITA_democratic_king"]
        ITA_depose_mussolini(["ITA_depose_mussolini"])
        ITA_dino_grandi_focus["ITA_dino_grandi_focus"]
        ITA_disband_the_blackshirts["ITA_disband_the_blackshirts"]
        ITA_divino_duce["ITA_divino_duce"]
        ITA_ethiopian_war_logistics_bba(["ITA_ethiopian_war_logistics_bba"])
        ITA_expand_intelligence_services["ITA_expand_intelligence_services"]
        ITA_expand_the_royal_guard["ITA_expand_the_royal_guard"]
        ITA_gloria_al_regno_d_italia["ITA_gloria_al_regno_d_italia"]
        ITA_italian_highways_bba(["ITA_italian_highways_bba"])
        ITA_italo_balbo_focus["ITA_italo_balbo_focus"]
        ITA_la_battaglia_del_grano["ITA_la_battaglia_del_grano"]
        ITA_la_battaglia_per_la_terra["ITA_la_battaglia_per_la_terra"]
        ITA_la_battaglia_per_le_nascite["ITA_la_battaglia_per_le_nascite"]
        ITA_mare_nostrum_bba["ITA_mare_nostrum_bba"]
        ITA_monarchia_d_italia["ITA_monarchia_d_italia"]
        ITA_power_to_the_king["ITA_power_to_the_king"]
        ITA_purge_the_party["ITA_purge_the_party"]
        ITA_revoke_the_acerbo_law["ITA_revoke_the_acerbo_law"]
        ITA_seek_papal_support["ITA_seek_papal_support"]
        ITA_servizio_informazione_militare["ITA_servizio_informazione_militare"]
        ITA_setting_course["ITA_setting_course"]
        ITA_solid_progress(["ITA_solid_progress"])
        ITA_stop_the_squandering["ITA_stop_the_squandering"]
        ITA_strengthen_the_papacy["ITA_strengthen_the_papacy"]
        ITA_strengthen_the_regime[["ITA_strengthen_the_regime"]]
        ITA_struggle_in_ethiopia(["ITA_struggle_in_ethiopia"])
        ITA_subdue_the_sentinels[["ITA_subdue_the_sentinels"]]
        ITA_the_abyssinian_fiasco(["ITA_the_abyssinian_fiasco"])
        ITA_the_fate_of_mussolini["ITA_the_fate_of_mussolini"]
        ITA_the_italian_legions["ITA_the_italian_legions"]
        ITA_towards_a_greater_italy["ITA_towards_a_greater_italy"]
        ITA_triumph_in_africa_bba["ITA_triumph_in_africa_bba"]
        ITA_undermine_the_duce["ITA_undermine_the_duce"]
        ITA_utilize_the_blackshirts["ITA_utilize_the_blackshirts"]
        ITA_agents_of_the_church --> ITA_strengthen_the_papacy
        ITA_bend_the_bars --> ITA_subdue_the_sentinels
        ITA_blackshirt_loyalty --> ITA_mare_nostrum_bba
        ITA_blackshirt_loyalty --> ITA_towards_a_greater_italy
        ITA_christian_democracy --> ITA_cooperate_with_moderates
        ITA_christian_democracy --> ITA_expand_intelligence_services
        ITA_consolidate_power --> ITA_purge_the_party
        ITA_cooperate_with_moderates --> ITA_crush_opposition
        ITA_crush_opposition --> ITA_setting_course
        ITA_culto_del_duce --> ITA_la_battaglia_del_grano
        ITA_culto_del_duce --> ITA_la_battaglia_per_la_terra
        ITA_democratic_king --> ITA_cooperate_with_moderates
        ITA_democratic_king --> ITA_expand_intelligence_services
        ITA_democratic_king --> ITA_gloria_al_regno_d_italia
        ITA_depose_mussolini --> ITA_dino_grandi_focus
        ITA_depose_mussolini --> ITA_italo_balbo_focus
        ITA_depose_mussolini --> ITA_monarchia_d_italia
        ITA_dino_grandi_focus --> ITA_consolidate_power
        ITA_dino_grandi_focus --> ITA_stop_the_squandering
        ITA_disband_the_blackshirts --> ITA_expand_the_royal_guard
        ITA_divino_duce --> ITA_blackshirt_loyalty
        ITA_expand_intelligence_services --> ITA_crush_opposition
        ITA_expand_the_royal_guard --> ITA_gloria_al_regno_d_italia
        ITA_gloria_al_regno_d_italia --> ITA_setting_course
        ITA_italo_balbo_focus --> ITA_consolidate_power
        ITA_italo_balbo_focus --> ITA_stop_the_squandering
        ITA_la_battaglia_del_grano --> ITA_la_battaglia_per_le_nascite
        ITA_la_battaglia_per_la_terra --> ITA_la_battaglia_per_le_nascite
        ITA_la_battaglia_per_le_nascite --> ITA_strengthen_the_regime
        ITA_mare_nostrum_bba --> ITA_the_italian_legions
        ITA_monarchia_d_italia --> ITA_power_to_the_king
        ITA_monarchia_d_italia --> ITA_revoke_the_acerbo_law
        ITA_power_to_the_king --> ITA_disband_the_blackshirts
        ITA_power_to_the_king --> ITA_seek_papal_support
        ITA_power_to_the_king --> ITA_utilize_the_blackshirts
        ITA_purge_the_party --> ITA_the_fate_of_mussolini
        ITA_revoke_the_acerbo_law --> ITA_christian_democracy
        ITA_revoke_the_acerbo_law --> ITA_democratic_king
        ITA_revoke_the_acerbo_law --> ITA_disband_the_blackshirts
        ITA_seek_papal_support --> ITA_agents_of_the_church
        ITA_servizio_informazione_militare --> ITA_triumph_in_africa_bba
        ITA_setting_course --> ITA_mare_nostrum_bba
        ITA_setting_course --> ITA_towards_a_greater_italy
        ITA_solid_progress --> ITA_servizio_informazione_militare
        ITA_stop_the_squandering --> ITA_purge_the_party
        ITA_strengthen_the_papacy --> ITA_setting_course
        ITA_strengthen_the_regime --> ITA_mare_nostrum_bba
        ITA_strengthen_the_regime --> ITA_towards_a_greater_italy
        ITA_struggle_in_ethiopia --> ITA_servizio_informazione_militare
        ITA_struggle_in_ethiopia --> ITA_undermine_the_duce
        ITA_the_abyssinian_fiasco --> ITA_servizio_informazione_militare
        ITA_the_fate_of_mussolini --> ITA_divino_duce
        ITA_the_italian_legions --> ITA_all_roads_lead_to_rome
        ITA_towards_a_greater_italy --> ITA_bend_the_bars
        ITA_triumph_in_africa_bba --> ITA_culto_del_duce
        ITA_undermine_the_duce --> ITA_conspiracies_in_the_shadows
        ITA_utilize_the_blackshirts --> ITA_expand_the_royal_guard
        ITA_christian_democracy x--x ITA_democratic_king
        ITA_dino_grandi_focus x--x ITA_italo_balbo_focus
        ITA_dino_grandi_focus x--x ITA_monarchia_d_italia
        ITA_disband_the_blackshirts x--x ITA_utilize_the_blackshirts
        ITA_italo_balbo_focus x--x ITA_monarchia_d_italia
        ITA_la_battaglia_del_grano x--x ITA_la_battaglia_per_la_terra
        ITA_mare_nostrum_bba x--x ITA_towards_a_greater_italy
        ITA_power_to_the_king x--x ITA_revoke_the_acerbo_law
        ITA_solid_progress x--x ITA_struggle_in_ethiopia
        ITA_solid_progress x--x ITA_the_abyssinian_fiasco
        ITA_struggle_in_ethiopia x--x ITA_the_abyssinian_fiasco
    end
```

## Japan

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 3 | JAP | Militarist japan scenario | CHI, AST | SOV, MON | `reinforce_the_beijing_garrison`, `new_order_in_east_asia`, `sea_greater_east_asian_co_properity_sphere`, `nanshin_ron`, `ensure_temporary_peace_with_china`, `formalize_japan_china_manchukuo_alliance`, `sea_greater_east_asian_co_properity_sphere`, `hokushin_ron` | ready |

### Arc 3: Militarist japan scenario

The historical arc: Japan tightens its hold on Manchuria and northern China,
then turns on its rivals across the continent and the Pacific. The variant roll
picks the southward pair (CHI, AST) or the strike-north pair (SOV, MON); the
ladder releases claims and incidents at the crises rung and ultimatums plus
join offers at peak.

**Telemetry labels**: `sc_goal`: ast_on_jap, chi_on_jap, jap_on_ast, jap_on_chi, jap_on_mon, jap_on_sov, mon_on_jap, sov_on_jap; `sc_justify`: jap_on_ast, jap_on_chi, jap_on_mon, jap_on_sov.

```mermaid
flowchart TD
    subgraph arc3
        JAP_enact_religious_organizations_law["JAP_enact_religious_organizations_law"]
        JAP_ensure_temporary_peace_with_china[["JAP_ensure_temporary_peace_with_china"]]
        JAP_formalize_japan_china_manchukuo_alliance[["JAP_formalize_japan_china_manchukuo_alliance"]]
        JAP_hokushin_ron[["JAP_hokushin_ron"]]
        JAP_imperial_rule_assistance_association["JAP_imperial_rule_assistance_association"]
        JAP_issue_the_ten_commandments_for_marriage["JAP_issue_the_ten_commandments_for_marriage"]
        JAP_konoes_first_cabinet["JAP_konoes_first_cabinet"]
        JAP_nanshin_ron[["JAP_nanshin_ron"]]
        JAP_new_order_in_east_asia[["JAP_new_order_in_east_asia"]]
        JAP_new_order_movement["JAP_new_order_movement"]
        JAP_promulgate_the_military_ministers_system["JAP_promulgate_the_military_ministers_system"]
        JAP_reinforce_the_beijing_garrison[["JAP_reinforce_the_beijing_garrison"]]
        JAP_reiterate_the_three_principles_of_hirota["JAP_reiterate_the_three_principles_of_hirota"]
        JAP_reprimand_hamada_kunimatsu["JAP_reprimand_hamada_kunimatsu"]
        JAP_revere_the_emperor_destroy_the_traitors(["JAP_revere_the_emperor_destroy_the_traitors"])
        JAP_revisit_the_thirteen_demands["JAP_revisit_the_thirteen_demands"]
        JAP_sea_greater_east_asian_co_properity_sphere[["JAP_sea_greater_east_asian_co_properity_sphere"]]
        JAP_sea_national_spiritual_mobliization_movement["JAP_sea_national_spiritual_mobliization_movement"]
        JAP_sea_purge_the_kodoha_faction(["JAP_sea_purge_the_kodoha_faction"])
        JAP_sea_state_general_mobilization_law["JAP_sea_state_general_mobilization_law"]
        JAP_support_the_kodoha_faction(["JAP_support_the_kodoha_faction"])
        JAP_the_harakiri_debate["JAP_the_harakiri_debate"]
        JAP_enact_religious_organizations_law --> JAP_new_order_movement
        JAP_hokushin_ron --> JAP_ensure_temporary_peace_with_china
        JAP_imperial_rule_assistance_association --> JAP_sea_greater_east_asian_co_properity_sphere
        JAP_issue_the_ten_commandments_for_marriage --> JAP_enact_religious_organizations_law
        JAP_konoes_first_cabinet --> JAP_new_order_in_east_asia
        JAP_konoes_first_cabinet --> JAP_sea_national_spiritual_mobliization_movement
        JAP_new_order_movement --> JAP_imperial_rule_assistance_association
        JAP_promulgate_the_military_ministers_system --> JAP_reprimand_hamada_kunimatsu
        JAP_promulgate_the_military_ministers_system --> JAP_the_harakiri_debate
        JAP_reiterate_the_three_principles_of_hirota --> JAP_formalize_japan_china_manchukuo_alliance
        JAP_reiterate_the_three_principles_of_hirota --> JAP_sea_national_spiritual_mobliization_movement
        JAP_reprimand_hamada_kunimatsu --> JAP_reiterate_the_three_principles_of_hirota
        JAP_revere_the_emperor_destroy_the_traitors --> JAP_hokushin_ron
        JAP_revere_the_emperor_destroy_the_traitors --> JAP_nanshin_ron
        JAP_revere_the_emperor_destroy_the_traitors --> JAP_revisit_the_thirteen_demands
        JAP_revisit_the_thirteen_demands --> JAP_reinforce_the_beijing_garrison
        JAP_sea_national_spiritual_mobliization_movement --> JAP_issue_the_ten_commandments_for_marriage
        JAP_sea_national_spiritual_mobliization_movement --> JAP_sea_state_general_mobilization_law
        JAP_sea_purge_the_kodoha_faction --> JAP_hokushin_ron
        JAP_sea_purge_the_kodoha_faction --> JAP_nanshin_ron
        JAP_sea_purge_the_kodoha_faction --> JAP_promulgate_the_military_ministers_system
        JAP_sea_purge_the_kodoha_faction --> JAP_revisit_the_thirteen_demands
        JAP_sea_state_general_mobilization_law --> JAP_enact_religious_organizations_law
        JAP_support_the_kodoha_faction --> JAP_hokushin_ron
        JAP_the_harakiri_debate --> JAP_konoes_first_cabinet
        JAP_reprimand_hamada_kunimatsu x--x JAP_the_harakiri_debate
        JAP_revere_the_emperor_destroy_the_traitors x--x JAP_sea_purge_the_kodoha_faction
        JAP_sea_purge_the_kodoha_faction x--x JAP_support_the_kodoha_faction
    end
```

## Soviet Union

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 4 | SOV | Soviet west scenario | EST, LAT, LIT | POL, ROM | `Mass_Immunizations`, `restoration_and_development`, `the_bloc_of_rights_and_trotskyites`, `the_comintern`, `baltic_security`, `claims_in_baltic`, `secure_leningrad`, `control_scandinavia`, `Mass_Immunizations`, `restoration_and_development`, `the_bloc_of_rights_and_trotskyites`, `the_comintern`, `baltic_security`, `respect_baltic_self_determination`, `claims_on_poland`, `demand_eastern_poland` | ready |
| 19 | SOV | Romanov russia scenario | CAN, USA | MAN, JAP | `beaten_but_not_defeated`, `unification_of_the_exiles`, `the_true_tsars`, `embrace_the_black_hundreds`, `reconvene_the_zemsky_sobor`, `romanov_reconstruction`, `restore_the_old_eastern_empire`, `beaten_but_not_defeated`, `unification_of_the_exiles`, `the_true_tsars`, `embrace_the_black_hundreds`, `reconvene_the_zemsky_sobor`, `romanov_reconstruction`, `an_empire_in_the_pacific` | ready |

### Arc 4: Soviet west scenario

The historical arc: the Soviet Union consolidates its western approaches,
pressing the Baltic states first then Poland and Romania. The variant roll
picks the Baltic trio (EST, LAT, LIT) or the western pair (POL, ROM); the
ladder releases claims and incidents at the crises rung and ultimatums plus
join offers at peak.

**Telemetry labels**: `sc_goal`: est_on_sov, lat_on_sov, lit_on_sov, pol_on_sov, rom_on_sov, sov_on_est, sov_on_lat, sov_on_lit, sov_on_pol, sov_on_rom; `sc_justify`: sov_on_est, sov_on_lat, sov_on_lit, sov_on_pol, sov_on_rom.

```mermaid
flowchart TD
    subgraph arc4
        SOV_Mass_Immunizations[["SOV_Mass_Immunizations"]]
        SOV_baltic_security[["SOV_baltic_security"]]
        SOV_claims_in_baltic[["SOV_claims_in_baltic"]]
        SOV_claims_on_poland[["SOV_claims_on_poland"]]
        SOV_control_scandinavia[["SOV_control_scandinavia"]]
        SOV_demand_eastern_poland[["SOV_demand_eastern_poland"]]
        SOV_finish_the_five_year_plan["SOV_finish_the_five_year_plan"]
        SOV_heavy_industry(["SOV_heavy_industry"])
        SOV_industrial_modernization["SOV_industrial_modernization"]
        SOV_infrastructure_effort_nsb(["SOV_infrastructure_effort_nsb"])
        SOV_optimize_production_lines["SOV_optimize_production_lines"]
        SOV_reorganize_the_pc_of_heavy_industry["SOV_reorganize_the_pc_of_heavy_industry"]
        SOV_respect_baltic_self_determination[["SOV_respect_baltic_self_determination"]]
        SOV_restoration_and_development[["SOV_restoration_and_development"]]
        SOV_secure_leningrad[["SOV_secure_leningrad"]]
        SOV_shift_to_armaments_production["SOV_shift_to_armaments_production"]
        SOV_the_anti_soviet_trotskyist_center["SOV_the_anti_soviet_trotskyist_center"]
        SOV_the_bloc_of_rights_and_trotskyites[["SOV_the_bloc_of_rights_and_trotskyites"]]
        SOV_the_centre["SOV_the_centre"]
        SOV_the_comintern[["SOV_the_comintern"]]
        SOV_the_military_conspiracy["SOV_the_military_conspiracy"]
        SOV_the_path_of_marxism_leninism(["SOV_the_path_of_marxism_leninism"])
        SOV_the_stalin_constitution["SOV_the_stalin_constitution"]
        SOV_the_workers_dictatorship["SOV_the_workers_dictatorship"]
        SOV_the_zinovyevite_terrorist_center["SOV_the_zinovyevite_terrorist_center"]
        SOV_third_five_year_plan["SOV_third_five_year_plan"]
        SOV_baltic_security --> SOV_claims_in_baltic
        SOV_baltic_security --> SOV_respect_baltic_self_determination
        SOV_claims_in_baltic --> SOV_claims_on_poland
        SOV_claims_in_baltic --> SOV_secure_leningrad
        SOV_claims_on_poland --> SOV_demand_eastern_poland
        SOV_finish_the_five_year_plan --> SOV_third_five_year_plan
        SOV_heavy_industry --> SOV_Mass_Immunizations
        SOV_heavy_industry --> SOV_finish_the_five_year_plan
        SOV_industrial_modernization --> SOV_restoration_and_development
        SOV_infrastructure_effort_nsb --> SOV_finish_the_five_year_plan
        SOV_optimize_production_lines --> SOV_restoration_and_development
        SOV_reorganize_the_pc_of_heavy_industry --> SOV_industrial_modernization
        SOV_respect_baltic_self_determination --> SOV_claims_on_poland
        SOV_respect_baltic_self_determination --> SOV_secure_leningrad
        SOV_secure_leningrad --> SOV_control_scandinavia
        SOV_shift_to_armaments_production --> SOV_optimize_production_lines
        SOV_the_anti_soviet_trotskyist_center --> SOV_the_workers_dictatorship
        SOV_the_centre --> SOV_the_stalin_constitution
        SOV_the_comintern --> SOV_baltic_security
        SOV_the_military_conspiracy --> SOV_the_bloc_of_rights_and_trotskyites
        SOV_the_path_of_marxism_leninism --> SOV_the_centre
        SOV_the_path_of_marxism_leninism --> SOV_the_comintern
        SOV_the_stalin_constitution --> SOV_the_zinovyevite_terrorist_center
        SOV_the_workers_dictatorship --> SOV_the_military_conspiracy
        SOV_the_zinovyevite_terrorist_center --> SOV_the_anti_soviet_trotskyist_center
        SOV_third_five_year_plan --> SOV_reorganize_the_pc_of_heavy_industry
        SOV_third_five_year_plan --> SOV_shift_to_armaments_production
        SOV_claims_in_baltic x--x SOV_respect_baltic_self_determination
        SOV_reorganize_the_pc_of_heavy_industry x--x SOV_shift_to_armaments_production
    end
```

### Arc 19: Romanov russia scenario

The restoration arc: beaten but not defeated, the exiles unify around
the true Tsars, the black hundreds are embraced, the zemsky sobor is
reconvened and the Romanov reconstruction begins - through a civil war
for the crown that this arc tolerates longer than the standard cap.
The variant roll picks the old eastern empire overseas (CAN, USA) or
the Pacific empire (MAN, JAP); the ladder releases claims and incidents
at the crises rung and ultimatums plus join offers at peak.

**Telemetry labels**: `sc_goal`: can_on_sov, jap_on_sov, man_on_sov, sov_on_can, sov_on_jap, sov_on_man, sov_on_usa, usa_on_sov; `sc_justify`: sov_on_can, sov_on_jap, sov_on_man, sov_on_usa.

```mermaid
flowchart TD
    subgraph arc19
        SOV_an_empire_in_the_pacific[["SOV_an_empire_in_the_pacific"]]
        SOV_article_124["SOV_article_124"]
        SOV_beaten_but_not_defeated(["SOV_beaten_but_not_defeated"])
        SOV_consolidate_power["SOV_consolidate_power"]
        SOV_eastern_expansion["SOV_eastern_expansion"]
        SOV_embrace_the_black_hundreds[["SOV_embrace_the_black_hundreds"]]
        SOV_fascist_youth_union["SOV_fascist_youth_union"]
        SOV_intervention_in_the_americas["SOV_intervention_in_the_americas"]
        SOV_memories_of_1905["SOV_memories_of_1905"]
        SOV_muster_the_old_guard["SOV_muster_the_old_guard"]
        SOV_national_unification["SOV_national_unification"]
        SOV_organize_wreckers["SOV_organize_wreckers"]
        SOV_pacify_the_rim["SOV_pacify_the_rim"]
        SOV_rebuild_the_far_eastern_fleet["SOV_rebuild_the_far_eastern_fleet"]
        SOV_reconvene_the_zemsky_sobor[["SOV_reconvene_the_zemsky_sobor"]]
        SOV_reformalize_the_role_of_the_patriarchate["SOV_reformalize_the_role_of_the_patriarchate"]
        SOV_reopen_novodevichi["SOV_reopen_novodevichi"]
        SOV_restore_the_old_eastern_empire[["SOV_restore_the_old_eastern_empire"]]
        SOV_romanov_reconstruction[["SOV_romanov_reconstruction"]]
        SOV_south_manchuria_railway["SOV_south_manchuria_railway"]
        SOV_the_declaration["SOV_the_declaration"]
        SOV_the_eyes_fear["SOV_the_eyes_fear"]
        SOV_the_hands_do["SOV_the_hands_do"]
        SOV_the_lonely_island["SOV_the_lonely_island"]
        SOV_the_synod["SOV_the_synod"]
        SOV_the_true_tsars[["SOV_the_true_tsars"]]
        SOV_tolkachi["SOV_tolkachi"]
        SOV_unification_of_the_exiles[["SOV_unification_of_the_exiles"]]
        SOV_womens_fascist_movement["SOV_womens_fascist_movement"]
        SOV_article_124 --> SOV_reopen_novodevichi
        SOV_beaten_but_not_defeated --> SOV_article_124
        SOV_beaten_but_not_defeated --> SOV_unification_of_the_exiles
        SOV_consolidate_power --> SOV_reconvene_the_zemsky_sobor
        SOV_eastern_expansion --> SOV_intervention_in_the_americas
        SOV_embrace_the_black_hundreds --> SOV_fascist_youth_union
        SOV_embrace_the_black_hundreds --> SOV_muster_the_old_guard
        SOV_fascist_youth_union --> SOV_organize_wreckers
        SOV_fascist_youth_union --> SOV_south_manchuria_railway
        SOV_fascist_youth_union --> SOV_tolkachi
        SOV_intervention_in_the_americas --> SOV_restore_the_old_eastern_empire
        SOV_memories_of_1905 --> SOV_the_lonely_island
        SOV_muster_the_old_guard --> SOV_organize_wreckers
        SOV_muster_the_old_guard --> SOV_south_manchuria_railway
        SOV_muster_the_old_guard --> SOV_tolkachi
        SOV_national_unification --> SOV_embrace_the_black_hundreds
        SOV_organize_wreckers --> SOV_the_eyes_fear
        SOV_pacify_the_rim --> SOV_eastern_expansion
        SOV_pacify_the_rim --> SOV_rebuild_the_far_eastern_fleet
        SOV_rebuild_the_far_eastern_fleet --> SOV_memories_of_1905
        SOV_reconvene_the_zemsky_sobor --> SOV_romanov_reconstruction
        SOV_reformalize_the_role_of_the_patriarchate --> SOV_reconvene_the_zemsky_sobor
        SOV_reopen_novodevichi --> SOV_the_synod
        SOV_romanov_reconstruction --> SOV_pacify_the_rim
        SOV_south_manchuria_railway --> SOV_the_eyes_fear
        SOV_the_declaration --> SOV_reformalize_the_role_of_the_patriarchate
        SOV_the_eyes_fear --> SOV_the_hands_do
        SOV_the_hands_do --> SOV_consolidate_power
        SOV_the_lonely_island --> SOV_an_empire_in_the_pacific
        SOV_the_synod --> SOV_the_declaration
        SOV_the_true_tsars --> SOV_embrace_the_black_hundreds
        SOV_tolkachi --> SOV_the_eyes_fear
        SOV_unification_of_the_exiles --> SOV_national_unification
        SOV_unification_of_the_exiles --> SOV_the_true_tsars
        SOV_unification_of_the_exiles --> SOV_womens_fascist_movement
        SOV_womens_fascist_movement --> SOV_embrace_the_black_hundreds
    end
```

## France

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 5 | FRA | Napoleonic france scenario | BEL, HOL, LUX |  | `the_new_continental_system`, `army_reform` | ready |
| 20 | FRA | Communist france scenario | ENG, GER | SPR, ITA | `radicalize_front`, `work_with_the_cgt`, `ideological_indoctrination`, `commune_proclamation`, `collectivisation`, `humanite_unie`, `strike_empire`, `fascist_threat`, `radicalize_front`, `work_with_the_cgt`, `ideological_indoctrination`, `commune_proclamation`, `collectivisation`, `humanite_unie`, `help_the_spanish_republicans`, `fascist_threat` | ready |

### Arc 5: Napoleonic france scenario

The non-historical arc: France leaves the Third Republic behind, restores an
empire, and presses its natural borders into the Low Countries. A single target
set (BEL, HOL, LUX) means no variant roll; the ladder releases claims and
incidents at the crises rung and ultimatums plus join offers at peak. Join
offers are filtered to states on France's continent that share its government.

**Telemetry labels**: `sc_goal`: bel_on_fra, fra_on_bel, fra_on_hol, fra_on_lux, hol_on_fra, lux_on_fra; `sc_justify`: fra_on_bel, fra_on_hol, fra_on_lux.

```mermaid
flowchart TD
    subgraph arc5
        FRA_action_francaise(["FRA_action_francaise"])
        FRA_army_reform[["FRA_army_reform"]]
        FRA_artillery_focus["FRA_artillery_focus"]
        FRA_brumaire_movement["FRA_brumaire_movement"]
        FRA_de_gaulle_strategy(["FRA_de_gaulle_strategy"])
        FRA_fortification_focus["FRA_fortification_focus"]
        FRA_giraud_plan(["FRA_giraud_plan"])
        FRA_infantry_tanks["FRA_infantry_tanks"]
        FRA_motorized_focus["FRA_motorized_focus"]
        FRA_papal_rehabilitation["FRA_papal_rehabilitation"]
        FRA_repeal_the_law_of_exile["FRA_repeal_the_law_of_exile"]
        FRA_the_mas38["FRA_the_mas38"]
        FRA_the_new_continental_system[["FRA_the_new_continental_system"]]
        FRA_action_francaise --> FRA_papal_rehabilitation
        FRA_action_francaise --> FRA_repeal_the_law_of_exile
        FRA_artillery_focus --> FRA_army_reform
        FRA_brumaire_movement --> FRA_the_new_continental_system
        FRA_de_gaulle_strategy --> FRA_motorized_focus
        FRA_fortification_focus --> FRA_artillery_focus
        FRA_fortification_focus --> FRA_infantry_tanks
        FRA_fortification_focus --> FRA_the_mas38
        FRA_giraud_plan --> FRA_fortification_focus
        FRA_infantry_tanks --> FRA_army_reform
        FRA_motorized_focus --> FRA_artillery_focus
        FRA_motorized_focus --> FRA_infantry_tanks
        FRA_motorized_focus --> FRA_the_mas38
        FRA_papal_rehabilitation --> FRA_brumaire_movement
        FRA_repeal_the_law_of_exile --> FRA_brumaire_movement
        FRA_the_mas38 --> FRA_army_reform
        FRA_de_gaulle_strategy x--x FRA_giraud_plan
    end
```

### Arc 20: Communist france scenario

The revolution arc: France radicalizes the Front, works with the CGT,
indoctrinates, proclaims the Commune and collectivises under the new
government, then carries the revolution abroad - north and east
against London and Berlin in variant A, south against Madrid and Rome
in variant B. The arc holds its clock until the regime change lands
and tolerates a longer civil war than the standard cap while the
revolution is fought for. The ladder releases claims and incidents at
the crises rung and ultimatums plus join offers at peak.

**Telemetry labels**: `sc_goal`: eng_on_fra, fra_on_eng, fra_on_ger, fra_on_ita, fra_on_spr, ger_on_fra, ita_on_fra, spr_on_fra; `sc_justify`: fra_on_eng, fra_on_ger, fra_on_ita, fra_on_spr.

```mermaid
flowchart TD
    subgraph arc20
        FRA_collectivisation[["FRA_collectivisation"]]
        FRA_commune_proclamation[["FRA_commune_proclamation"]]
        FRA_fascist_threat[["FRA_fascist_threat"]]
        FRA_help_the_spanish_republicans[["FRA_help_the_spanish_republicans"]]
        FRA_humanite_unie[["FRA_humanite_unie"]]
        FRA_ideological_indoctrination[["FRA_ideological_indoctrination"]]
        FRA_radicalize_front(["FRA_radicalize_front"])
        FRA_strike_empire[["FRA_strike_empire"]]
        FRA_syndicalist_revolution["FRA_syndicalist_revolution"]
        FRA_work_with_the_cgt[["FRA_work_with_the_cgt"]]
        FRA_collectivisation --> FRA_humanite_unie
        FRA_commune_proclamation --> FRA_collectivisation
        FRA_humanite_unie --> FRA_fascist_threat
        FRA_humanite_unie --> FRA_help_the_spanish_republicans
        FRA_humanite_unie --> FRA_strike_empire
        FRA_ideological_indoctrination --> FRA_commune_proclamation
        FRA_ideological_indoctrination --> FRA_syndicalist_revolution
        FRA_radicalize_front --> FRA_work_with_the_cgt
        FRA_syndicalist_revolution --> FRA_collectivisation
        FRA_work_with_the_cgt --> FRA_ideological_indoctrination
        FRA_work_with_the_cgt --> FRA_syndicalist_revolution
    end
```

## United Kingdom

| # | Aggressor | Arc | Variant a | Variant b | Variant c | Variant d | Key focuses | Status |
|---|---|---|---|---|---|---|---|---|
| 6 | ENG | Monarchical great britain scenario | ITA, IRE | JAP, IRE | SOV, IRE | USA, IRE | `consolidate_the_british_isles`, `take_out_the_regia_marina`, `consolidate_the_british_isles`, `bring_the_dominions_back_into_the_fold`, `consolidate_the_british_isles`, `pre_empt_the_ideological_threat`, `consolidate_the_british_isles`, `unite_the_anglosphere` | ready |
| 21 | ENG | Communist britain scenario | GER | USA |  |  | `a_change_in_course`, `concessions_to_the_trade_unions`, `the_fate_of_the_royal_family`, `eliminate_the_upper_class`, `for_the_good_of_the_revolution`, `follow_moscow`, `liberate_the_home_of_marx`, `a_change_in_course`, `concessions_to_the_trade_unions`, `the_fate_of_the_royal_family`, `eliminate_the_upper_class`, `for_the_good_of_the_revolution`, `follow_moscow`, `crush_the_dream` | ready |

### Arc 6: Monarchical great britain scenario

The non-historical arc: Britain turns to the Crown, consolidates the Isles,
then presses its chosen rival among the great powers. The variant roll picks
the rival pair - Italy, Japan, the Soviets or the United States - always beside
Ireland; the ladder releases claims and incidents at the crises rung and
ultimatums plus join offers at peak.

**Telemetry labels**: `sc_goal`: eng_on_ire, eng_on_ita, eng_on_jap, eng_on_sov, eng_on_usa, ire_on_eng, ita_on_eng, jap_on_eng, sov_on_eng, usa_on_eng; `sc_justify`: eng_on_ire, eng_on_ita, eng_on_jap, eng_on_sov, eng_on_usa.

```mermaid
flowchart TD
    subgraph arc6
        ENG_a_change_in_course(["ENG_a_change_in_course"])
        ENG_alliance_with_germany["ENG_alliance_with_germany"]
        ENG_appeal_to_imperial_loyalists["ENG_appeal_to_imperial_loyalists"]
        ENG_bring_the_dominions_back_into_the_fold[["ENG_bring_the_dominions_back_into_the_fold"]]
        ENG_ceylon_forward_operating_base["ENG_ceylon_forward_operating_base"]
        ENG_consolidate_the_british_isles[["ENG_consolidate_the_british_isles"]]
        ENG_god_save_the_king["ENG_god_save_the_king"]
        ENG_isolate_the_mediterranean_threat["ENG_isolate_the_mediterranean_threat"]
        ENG_noninterference_treaty_with_germany["ENG_noninterference_treaty_with_germany"]
        ENG_organize_the_blackshirts["ENG_organize_the_blackshirts"]
        ENG_pre_empt_the_ideological_threat[["ENG_pre_empt_the_ideological_threat"]]
        ENG_reassess_continental_commitments["ENG_reassess_continental_commitments"]
        ENG_reclaim_the_jewel_in_the_crown["ENG_reclaim_the_jewel_in_the_crown"]
        ENG_take_out_the_regia_marina[["ENG_take_out_the_regia_marina"]]
        ENG_the_kings_party["ENG_the_kings_party"]
        ENG_unite_the_anglosphere[["ENG_unite_the_anglosphere"]]
        ENG_a_change_in_course --> ENG_organize_the_blackshirts
        ENG_a_change_in_course --> ENG_the_kings_party
        ENG_alliance_with_germany --> ENG_take_out_the_regia_marina
        ENG_appeal_to_imperial_loyalists --> ENG_bring_the_dominions_back_into_the_fold
        ENG_bring_the_dominions_back_into_the_fold --> ENG_unite_the_anglosphere
        ENG_ceylon_forward_operating_base --> ENG_reclaim_the_jewel_in_the_crown
        ENG_consolidate_the_british_isles --> ENG_unite_the_anglosphere
        ENG_god_save_the_king --> ENG_appeal_to_imperial_loyalists
        ENG_god_save_the_king --> ENG_ceylon_forward_operating_base
        ENG_god_save_the_king --> ENG_consolidate_the_british_isles
        ENG_isolate_the_mediterranean_threat --> ENG_alliance_with_germany
        ENG_isolate_the_mediterranean_threat --> ENG_noninterference_treaty_with_germany
        ENG_noninterference_treaty_with_germany --> ENG_pre_empt_the_ideological_threat
        ENG_noninterference_treaty_with_germany --> ENG_take_out_the_regia_marina
        ENG_organize_the_blackshirts --> ENG_god_save_the_king
        ENG_reassess_continental_commitments --> ENG_isolate_the_mediterranean_threat
        ENG_reclaim_the_jewel_in_the_crown --> ENG_pre_empt_the_ideological_threat
        ENG_reclaim_the_jewel_in_the_crown --> ENG_unite_the_anglosphere
        ENG_the_kings_party --> ENG_god_save_the_king
        ENG_the_kings_party --> ENG_reassess_continental_commitments
        ENG_alliance_with_germany x--x ENG_noninterference_treaty_with_germany
        ENG_organize_the_blackshirts x--x ENG_the_kings_party
    end
```

### Arc 21: Communist britain scenario

The revolution arc: Britain takes a change in course, concedes to the
trade unions, settles accounts with the royal family and the upper
class, follows Moscow and emerges under a communist government - then
carries the revolution to Germany in variant A or across the Atlantic
to the United States in variant B. The ladder releases claims and
incidents at the crises rung and ultimatums plus join offers at peak.
The arc holds its clock until the regime change lands.

**Telemetry labels**: `sc_goal`: eng_on_ger, eng_on_usa, ger_on_eng, usa_on_eng; `sc_justify`: eng_on_ger, eng_on_usa.

```mermaid
flowchart TD
    subgraph arc21
        ENG_a_change_in_course(["ENG_a_change_in_course"])
        ENG_bermuda_invasion_launch_point["ENG_bermuda_invasion_launch_point"]
        ENG_concessions_to_the_trade_unions[["ENG_concessions_to_the_trade_unions"]]
        ENG_crush_the_dream[["ENG_crush_the_dream"]]
        ENG_eliminate_the_upper_class[["ENG_eliminate_the_upper_class"]]
        ENG_emphasize_centralism["ENG_emphasize_centralism"]
        ENG_enforce_decolonization["ENG_enforce_decolonization"]
        ENG_follow_moscow[["ENG_follow_moscow"]]
        ENG_for_the_good_of_the_revolution[["ENG_for_the_good_of_the_revolution"]]
        ENG_liberate_the_home_of_marx[["ENG_liberate_the_home_of_marx"]]
        ENG_politicize_the_ministries["ENG_politicize_the_ministries"]
        ENG_preparing_the_second_front["ENG_preparing_the_second_front"]
        ENG_reach_out_across_the_channel["ENG_reach_out_across_the_channel"]
        ENG_revolution_and_devolution["ENG_revolution_and_devolution"]
        ENG_tackle_capitalism["ENG_tackle_capitalism"]
        ENG_tackle_fascism["ENG_tackle_fascism"]
        ENG_the_fate_of_the_royal_family[["ENG_the_fate_of_the_royal_family"]]
        ENG_the_one_true_revolution["ENG_the_one_true_revolution"]
        ENG_a_change_in_course --> ENG_concessions_to_the_trade_unions
        ENG_bermuda_invasion_launch_point --> ENG_crush_the_dream
        ENG_concessions_to_the_trade_unions --> ENG_follow_moscow
        ENG_eliminate_the_upper_class --> ENG_for_the_good_of_the_revolution
        ENG_emphasize_centralism --> ENG_enforce_decolonization
        ENG_emphasize_centralism --> ENG_reach_out_across_the_channel
        ENG_enforce_decolonization --> ENG_the_one_true_revolution
        ENG_follow_moscow --> ENG_eliminate_the_upper_class
        ENG_follow_moscow --> ENG_the_fate_of_the_royal_family
        ENG_for_the_good_of_the_revolution --> ENG_politicize_the_ministries
        ENG_for_the_good_of_the_revolution --> ENG_tackle_capitalism
        ENG_for_the_good_of_the_revolution --> ENG_tackle_fascism
        ENG_politicize_the_ministries --> ENG_emphasize_centralism
        ENG_politicize_the_ministries --> ENG_revolution_and_devolution
        ENG_preparing_the_second_front --> ENG_liberate_the_home_of_marx
        ENG_reach_out_across_the_channel --> ENG_the_one_true_revolution
        ENG_revolution_and_devolution --> ENG_enforce_decolonization
        ENG_revolution_and_devolution --> ENG_reach_out_across_the_channel
        ENG_tackle_capitalism --> ENG_bermuda_invasion_launch_point
        ENG_tackle_capitalism --> ENG_preparing_the_second_front
        ENG_tackle_fascism --> ENG_preparing_the_second_front
        ENG_the_fate_of_the_royal_family --> ENG_for_the_good_of_the_revolution
        ENG_the_one_true_revolution --> ENG_liberate_the_home_of_marx
        ENG_emphasize_centralism x--x ENG_revolution_and_devolution
        ENG_enforce_decolonization x--x ENG_reach_out_across_the_channel
    end
```

## Poland

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 8 | POL | Sanation revanchism scenario | LIT | LIT, LAT, EST | `complete_april_constitution`, `polish_militarism`, `consolidate_sanation_government`, `the_sanation_right`, `second_man_of_the_state`, `ozon`, `align_with_the_west`, `lithuanian_annexation`, `complete_april_constitution`, `polish_militarism`, `consolidate_sanation_government`, `the_sanation_right`, `second_man_of_the_state`, `ozon`, `Polish_Revanchism`, `Third_Europe`, `lithuanian_annexation`, `baltic_ultimatums` | ready |

### Arc 8: Sanation revanchism scenario

The Sanation arc: Poland completes the April constitution, consolidates the
Sanation government around the colonels, and turns outward. The variant roll
picks Lithuania alone or the Baltic trio (LIT, LAT, EST); the ladder releases
claims and incidents at the crises rung and ultimatums plus join offers at
peak. Rt56 keeps the capital-R POL_Polish_Revanchism id on the Baltic path.

**Telemetry labels**: `sc_goal`: est_on_pol, lat_on_pol, lit_on_pol, pol_on_est, pol_on_lat, pol_on_lit; `sc_justify`: pol_on_est, pol_on_lat, pol_on_lit.

```mermaid
flowchart TD
    subgraph arc8
        POL_Consolidate_The_Nationalist_Wing["POL_Consolidate_The_Nationalist_Wing"]
        POL_Mend_Ties_With_Czechoslovakia["POL_Mend_Ties_With_Czechoslovakia"]
        POL_Nationalist_Rhetoric(["POL_Nationalist_Rhetoric"])
        POL_Polish_Czechoslovakian_Alliance["POL_Polish_Czechoslovakian_Alliance"]
        POL_Polish_Revanchism[["POL_Polish_Revanchism"]]
        POL_The_Endecja_Movement["POL_The_Endecja_Movement"]
        POL_The_National_Radical_Camp["POL_The_National_Radical_Camp"]
        POL_Third_Europe[["POL_Third_Europe"]]
        POL_align_with_the_west[["POL_align_with_the_west"]]
        POL_baltic_ultimatums[["POL_baltic_ultimatums"]]
        POL_common_organization_of_society(["POL_common_organization_of_society"])
        POL_complete_april_constitution(["POL_complete_april_constitution"])
        POL_consolidate_sanation_government[["POL_consolidate_sanation_government"]]
        POL_lithuanian_annexation[["POL_lithuanian_annexation"]]
        POL_ozon[["POL_ozon"]]
        POL_polish_militarism[["POL_polish_militarism"]]
        POL_second_man_of_the_state[["POL_second_man_of_the_state"]]
        POL_the_castle["POL_the_castle"]
        POL_the_sanation_left["POL_the_sanation_left"]
        POL_the_sanation_right[["POL_the_sanation_right"]]
        POL_Consolidate_The_Nationalist_Wing --> POL_Polish_Revanchism
        POL_Mend_Ties_With_Czechoslovakia --> POL_Polish_Czechoslovakian_Alliance
        POL_Nationalist_Rhetoric --> POL_The_Endecja_Movement
        POL_Nationalist_Rhetoric --> POL_The_National_Radical_Camp
        POL_Polish_Czechoslovakian_Alliance --> POL_Third_Europe
        POL_Polish_Revanchism --> POL_Third_Europe
        POL_The_Endecja_Movement --> POL_Consolidate_The_Nationalist_Wing
        POL_The_Endecja_Movement --> POL_Mend_Ties_With_Czechoslovakia
        POL_The_National_Radical_Camp --> POL_Mend_Ties_With_Czechoslovakia
        POL_Third_Europe --> POL_baltic_ultimatums
        POL_Third_Europe --> POL_lithuanian_annexation
        POL_align_with_the_west --> POL_lithuanian_annexation
        POL_complete_april_constitution --> POL_polish_militarism
        POL_consolidate_sanation_government --> POL_Consolidate_The_Nationalist_Wing
        POL_consolidate_sanation_government --> POL_the_castle
        POL_consolidate_sanation_government --> POL_the_sanation_left
        POL_consolidate_sanation_government --> POL_the_sanation_right
        POL_lithuanian_annexation --> POL_baltic_ultimatums
        POL_ozon --> POL_Third_Europe
        POL_ozon --> POL_align_with_the_west
        POL_polish_militarism --> POL_consolidate_sanation_government
        POL_second_man_of_the_state --> POL_ozon
        POL_the_sanation_right --> POL_second_man_of_the_state
        POL_The_Endecja_Movement x--x POL_The_National_Radical_Camp
        POL_Third_Europe x--x POL_align_with_the_west
    end
```

## Romania

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 9 | ROM | Balkan dominance scenario | BUL | BUL, HUN | `a_flawed_democracy`, `tatarescus_regime`, `the_general_election_r56`, `dissolve_the_parliament`, `enforce_royal_dictatorship`, `preservation_of_greater_romania`, `strengthen_the_balkan_pact`, `preempt_the_bulgarian_threat`, `a_flawed_democracy`, `tatarescus_regime`, `the_general_election_r56`, `dissolve_the_parliament`, `enforce_royal_dictatorship`, `preservation_of_greater_romania`, `strengthen_the_balkan_pact`, `formalize_the_balkan_entente`, `deal_with_the_hungarians` | ready |

### Arc 9: Balkan dominance scenario

The Balkan arc: Romania works through the flawed democracy to the royal
dictatorship, secures the greater Romania settlement and the Balkan pact,
then moves on Bulgaria first. The variant roll then turns west: variant A
ends with preempting the Bulgarian threat alone, variant B formalizes the
Balkan Entente and deals with the Hungarians. The deep Rt56 tree stretches
the ladder: claims and incidents at the crises rung (month 20) and
ultimatums plus join offers at peak (month 40).

**Telemetry labels**: `sc_goal`: bul_on_rom, hun_on_rom, rom_on_bul, rom_on_hun; `sc_justify`: rom_on_bul, rom_on_hun.

```mermaid
flowchart TD
    subgraph arc9
        ROM_a_flawed_democracy(["ROM_a_flawed_democracy"])
        ROM_anti_communist_measures["ROM_anti_communist_measures"]
        ROM_clamp_down_on_extremism["ROM_clamp_down_on_extremism"]
        ROM_constitutional_reform_r56["ROM_constitutional_reform_r56"]
        ROM_deal_with_the_hungarians[["ROM_deal_with_the_hungarians"]]
        ROM_dissolve_the_parliament[["ROM_dissolve_the_parliament"]]
        ROM_enforce_royal_dictatorship[["ROM_enforce_royal_dictatorship"]]
        ROM_formalize_the_balkan_entente[["ROM_formalize_the_balkan_entente"]]
        ROM_preempt_the_bulgarian_threat[["ROM_preempt_the_bulgarian_threat"]]
        ROM_preservation_of_greater_romania[["ROM_preservation_of_greater_romania"]]
        ROM_public_department_buildings["ROM_public_department_buildings"]
        ROM_r56_german_romanian_trade_agreement["ROM_r56_german_romanian_trade_agreement"]
        ROM_restrict_freedom_of_press["ROM_restrict_freedom_of_press"]
        ROM_strengthen_the_balkan_pact[["ROM_strengthen_the_balkan_pact"]]
        ROM_strengthen_the_sentinels_r56["ROM_strengthen_the_sentinels_r56"]
        ROM_subvert_fascism_in_romania["ROM_subvert_fascism_in_romania"]
        ROM_tatarescus_regime[["ROM_tatarescus_regime"]]
        ROM_the_general_election_r56[["ROM_the_general_election_r56"]]
        ROM_the_german_four_year_plan["ROM_the_german_four_year_plan"]
        ROM_the_royal_guard["ROM_the_royal_guard"]
        ROM_a_flawed_democracy --> ROM_tatarescus_regime
        ROM_anti_communist_measures --> ROM_strengthen_the_sentinels_r56
        ROM_clamp_down_on_extremism --> ROM_the_general_election_r56
        ROM_constitutional_reform_r56 --> ROM_r56_german_romanian_trade_agreement
        ROM_dissolve_the_parliament --> ROM_enforce_royal_dictatorship
        ROM_enforce_royal_dictatorship --> ROM_constitutional_reform_r56
        ROM_enforce_royal_dictatorship --> ROM_preservation_of_greater_romania
        ROM_formalize_the_balkan_entente --> ROM_deal_with_the_hungarians
        ROM_preempt_the_bulgarian_threat --> ROM_formalize_the_balkan_entente
        ROM_preservation_of_greater_romania --> ROM_r56_german_romanian_trade_agreement
        ROM_public_department_buildings --> ROM_clamp_down_on_extremism
        ROM_public_department_buildings --> ROM_restrict_freedom_of_press
        ROM_r56_german_romanian_trade_agreement --> ROM_the_german_four_year_plan
        ROM_restrict_freedom_of_press --> ROM_the_general_election_r56
        ROM_strengthen_the_balkan_pact --> ROM_preempt_the_bulgarian_threat
        ROM_strengthen_the_sentinels_r56 --> ROM_strengthen_the_balkan_pact
        ROM_subvert_fascism_in_romania --> ROM_the_royal_guard
        ROM_tatarescus_regime --> ROM_public_department_buildings
        ROM_the_general_election_r56 --> ROM_dissolve_the_parliament
        ROM_the_german_four_year_plan --> ROM_anti_communist_measures
        ROM_the_german_four_year_plan --> ROM_subvert_fascism_in_romania
        ROM_the_royal_guard --> ROM_strengthen_the_balkan_pact
    end
```

## Hungary

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 10 | HUN | Habsburg restoration scenario | AUS | AUS, CZE | `wuw_HUN_subvert_gombos_troops`, `wuw_HUN_crack_down_on_radicals`, `wuw_HUN_reach_out_to_candidates`, `wuw_HUN_reinstate_the_pragmatic_sanction`, `wuw_HUN_invite_otto_to_the_throne`, `wuw_HUN_the_lands_of_the_crown_of_saint_stephen`, `wuw_HUN_demand_austrian_restoration`, `wuw_HUN_subvert_gombos_troops`, `wuw_HUN_crack_down_on_radicals`, `wuw_HUN_reach_out_to_candidates`, `wuw_HUN_reinstate_the_pragmatic_sanction`, `wuw_HUN_invite_otto_to_the_throne`, `wuw_HUN_the_lands_of_the_crown_of_saint_stephen`, `wuw_HUN_demand_austrian_restoration`, `wuw_HUN_protect_czechoslovakia` | ready |

### Arc 10: Habsburg restoration scenario

The restoration arc: Hungary ends the regency, subverts the Gombos
troops and cracks down on the radicals, reinstates the pragmatic sanction and
invites Otto to the throne, then demands the Austrian restoration.
Variant A ends with Austria alone; variant B also protects
Czechoslovakia. The ladder releases claims and incidents at the crises
rung and ultimatums plus join offers at peak.

**Telemetry labels**: `sc_goal`: aus_on_hun, cze_on_hun, hun_on_aus, hun_on_cze; `sc_justify`: hun_on_aus, hun_on_cze.

```mermaid
flowchart TD
    subgraph arc10
        wuw_HUN_crack_down_on_radicals[["wuw_HUN_crack_down_on_radicals"]]
        wuw_HUN_demand_austrian_restoration[["wuw_HUN_demand_austrian_restoration"]]
        wuw_HUN_end_the_regency(["wuw_HUN_end_the_regency"])
        wuw_HUN_invite_otto_to_the_throne[["wuw_HUN_invite_otto_to_the_throne"]]
        wuw_HUN_protect_czechoslovakia[["wuw_HUN_protect_czechoslovakia"]]
        wuw_HUN_reach_out_to_candidates[["wuw_HUN_reach_out_to_candidates"]]
        wuw_HUN_reinstate_the_pragmatic_sanction[["wuw_HUN_reinstate_the_pragmatic_sanction"]]
        wuw_HUN_subvert_gombos_troops[["wuw_HUN_subvert_gombos_troops"]]
        wuw_HUN_the_lands_of_the_crown_of_saint_stephen[["wuw_HUN_the_lands_of_the_crown_of_saint_stephen"]]
        wuw_HUN_crack_down_on_radicals --> wuw_HUN_reach_out_to_candidates
        wuw_HUN_demand_austrian_restoration --> wuw_HUN_protect_czechoslovakia
        wuw_HUN_end_the_regency --> wuw_HUN_crack_down_on_radicals
        wuw_HUN_end_the_regency --> wuw_HUN_subvert_gombos_troops
        wuw_HUN_invite_otto_to_the_throne --> wuw_HUN_the_lands_of_the_crown_of_saint_stephen
        wuw_HUN_reach_out_to_candidates --> wuw_HUN_reinstate_the_pragmatic_sanction
        wuw_HUN_reinstate_the_pragmatic_sanction --> wuw_HUN_invite_otto_to_the_throne
        wuw_HUN_subvert_gombos_troops --> wuw_HUN_reach_out_to_candidates
        wuw_HUN_the_lands_of_the_crown_of_saint_stephen --> wuw_HUN_demand_austrian_restoration
    end
```

## Persia

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 11 | PER | Pahlavi imperium scenario | AFG | AFG, IRQ | `the_pahlavi_imperium`, `legacy_of_greatness`, `assessing_the_opposition`, `imperial_expansionism`, `tehran_moscow_pact`, `demand_afghan_territory`, `war_plan_darius`, `usurp_afghanistan`, `the_pahlavi_imperium`, `legacy_of_greatness`, `assessing_the_opposition`, `imperial_expansionism`, `tehran_moscow_pact`, `demand_afghan_territory`, `demand_iraqi_territory`, `war_plan_cambyses`, `path_through_iraq` | ready |

### Arc 11: Pahlavi imperium scenario

The imperial arc: Persia takes the Pahlavi imperium road, assesses the
opposition, and turns expansionist with a pact signed in Tehran. The
variant roll picks Afghanistan alone or Afghanistan with Iraq; the
ladder releases claims and incidents at the crises rung and ultimatums
plus join offers at peak.

**Telemetry labels**: `sc_goal`: afg_on_per, irq_on_per, per_on_afg, per_on_irq; `sc_justify`: per_on_afg, per_on_irq.

```mermaid
flowchart TD
    subgraph arc11
        PER_assessing_the_opposition[["PER_assessing_the_opposition"]]
        PER_demand_afghan_territory[["PER_demand_afghan_territory"]]
        PER_demand_iraqi_territory[["PER_demand_iraqi_territory"]]
        PER_imperial_expansionism[["PER_imperial_expansionism"]]
        PER_legacy_of_greatness[["PER_legacy_of_greatness"]]
        PER_path_through_iraq[["PER_path_through_iraq"]]
        PER_tehran_moscow_pact[["PER_tehran_moscow_pact"]]
        PER_the_pahlavi_imperium(["PER_the_pahlavi_imperium"])
        PER_usurp_afghanistan[["PER_usurp_afghanistan"]]
        PER_war_plan_cambyses[["PER_war_plan_cambyses"]]
        PER_war_plan_darius[["PER_war_plan_darius"]]
        PER_assessing_the_opposition --> PER_imperial_expansionism
        PER_demand_afghan_territory --> PER_war_plan_cambyses
        PER_demand_afghan_territory --> PER_war_plan_darius
        PER_demand_iraqi_territory --> PER_war_plan_cambyses
        PER_demand_iraqi_territory --> PER_war_plan_darius
        PER_imperial_expansionism --> PER_tehran_moscow_pact
        PER_legacy_of_greatness --> PER_assessing_the_opposition
        PER_tehran_moscow_pact --> PER_demand_afghan_territory
        PER_tehran_moscow_pact --> PER_demand_iraqi_territory
        PER_the_pahlavi_imperium --> PER_legacy_of_greatness
        PER_war_plan_cambyses --> PER_path_through_iraq
        PER_war_plan_darius --> PER_usurp_afghanistan
    end
```

## China_nationalist

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 13 | CHI | Kmt china scenario | PRC, XIC | MAN, PRC | `KMT_nationalism`, `KMT_the_true_enemy`, `KMT_disband_the_bandit_suppression_headquarters`, `KMT_march_into_the_communist_basin`, `KMT_nationalism`, `KMT_the_true_enemy`, `KMT_military_planning_corps`, `KMT_retake_manchuria`, `KMT_prepare_for_the_civil_war`, `KMT_end_the_red_menace_once_and_for_all` | ready |

### Arc 13: Kmt china scenario

The unification arc: Nationalist China names the true enemy at home,
then turns on the communists in the basin with the Xi'an clique beside
them in variant A, or plans the northern campaign, prepares for the
civil war and ends the red menace in variant B, Manchuria first. The
ladder releases claims and incidents at the crises rung and ultimatums
plus join offers at peak.

**Telemetry labels**: `sc_goal`: chi_on_man, chi_on_prc, chi_on_xic, man_on_chi, prc_on_chi, xic_on_chi; `sc_justify`: chi_on_man, chi_on_prc, chi_on_xic.

```mermaid
flowchart TD
    subgraph arc13
        KMT_collaborate_with_collaborators["KMT_collaborate_with_collaborators"]
        KMT_disband_the_bandit_suppression_headquarters[["KMT_disband_the_bandit_suppression_headquarters"]]
        KMT_end_the_red_menace_once_and_for_all[["KMT_end_the_red_menace_once_and_for_all"]]
        KMT_harsh_takeover_foc["KMT_harsh_takeover_foc"]
        KMT_march_into_the_communist_basin[["KMT_march_into_the_communist_basin"]]
        KMT_military_planning_corps[["KMT_military_planning_corps"]]
        KMT_nationalism(["KMT_nationalism"])
        KMT_prepare_for_the_civil_war[["KMT_prepare_for_the_civil_war"]]
        KMT_prepare_national_liberation["KMT_prepare_national_liberation"]
        KMT_retake_manchuria[["KMT_retake_manchuria"]]
        KMT_the_true_enemy[["KMT_the_true_enemy"]]
        KMT_collaborate_with_collaborators --> KMT_prepare_for_the_civil_war
        KMT_disband_the_bandit_suppression_headquarters --> KMT_march_into_the_communist_basin
        KMT_harsh_takeover_foc --> KMT_prepare_for_the_civil_war
        KMT_military_planning_corps --> KMT_retake_manchuria
        KMT_nationalism --> KMT_the_true_enemy
        KMT_prepare_for_the_civil_war --> KMT_end_the_red_menace_once_and_for_all
        KMT_prepare_national_liberation --> KMT_retake_manchuria
        KMT_retake_manchuria --> KMT_collaborate_with_collaborators
        KMT_retake_manchuria --> KMT_harsh_takeover_foc
        KMT_the_true_enemy --> KMT_disband_the_bandit_suppression_headquarters
        KMT_the_true_enemy --> KMT_military_planning_corps
        KMT_the_true_enemy --> KMT_prepare_national_liberation
        KMT_collaborate_with_collaborators x--x KMT_harsh_takeover_foc
    end
```

## Colombia

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 14 | COL | Gran colombia scenario | PAN, ECU | VEN, PRU | `political_effort`, `collectivist_ethos`, `nationalism_focus`, `gran_colombia`, `political_effort`, `collectivist_ethos`, `nationalism_focus`, `gran_colombia`, `hermano_bolivariano`, `war_with_andeans` | ready |

### Arc 14: Gran colombia scenario

The union arc: Colombia makes the political effort, takes the
collectivist ethos and the nationalism focus, and restores Gran
Colombia. The variant roll picks the isthmus-and-Andes pair (PAN, ECU)
or the plains-and-south pair (VEN, PRU) behind the Bolivarian brother
focus; the ladder releases claims and incidents at the crises rung and
ultimatums plus join offers at peak.

**Telemetry labels**: `sc_goal`: col_on_ecu, col_on_pan, col_on_pru, col_on_ven, ecu_on_col, pan_on_col, pru_on_col, ven_on_col; `sc_justify`: col_on_ecu, col_on_pan, col_on_pru, col_on_ven.

```mermaid
flowchart TD
    subgraph arc14
        COL_collectivist_ethos[["COL_collectivist_ethos"]]
        COL_gran_colombia[["COL_gran_colombia"]]
        COL_hermano_bolivariano[["COL_hermano_bolivariano"]]
        COL_nationalism_focus[["COL_nationalism_focus"]]
        COL_political_effort(["COL_political_effort"])
        COL_war_with_andeans[["COL_war_with_andeans"]]
        COL_collectivist_ethos --> COL_nationalism_focus
        COL_gran_colombia --> COL_hermano_bolivariano
        COL_hermano_bolivariano --> COL_war_with_andeans
        COL_nationalism_focus --> COL_gran_colombia
        COL_political_effort --> COL_collectivist_ethos
    end
```

## Yugoslavia

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 15 | YUG | Greater yugoslavia scenario | BUL | BUL, ALB | `western_focus`, `evolution`, `end_the_regency`, `irredentism_towards_italy`, `claim_bulgaria`, `western_focus`, `evolution`, `end_the_regency`, `irredentism_towards_italy`, `claim_bulgaria`, `subjugate_albania` | ready |

### Arc 15: Greater yugoslavia scenario

The gathering arc: Yugoslavia takes the western road, evolves through
the attractions of the allied and Axis capitals, ends the regency on
its September 1938 gate and turns irredentist toward Italy, then claims
Bulgaria. Variant B adds the subjugation of Albania behind it. The
long ladder accounts for the regency date gate: claims and incidents at
the crises rung and ultimatums plus join offers at peak.

**Telemetry labels**: `sc_goal`: alb_on_yug, bul_on_yug, yug_on_alb, yug_on_bul; `sc_justify`: yug_on_alb, yug_on_bul.

```mermaid
flowchart TD
    subgraph arc15
        YUG_attack_italy["YUG_attack_italy"]
        YUG_attract_allied_capital["YUG_attract_allied_capital"]
        YUG_attract_axis_capital["YUG_attract_axis_capital"]
        YUG_ban_slovene_nationalist_parties["YUG_ban_slovene_nationalist_parties"]
        YUG_claim_bulgaria[["YUG_claim_bulgaria"]]
        YUG_concessions_for_macedonians["YUG_concessions_for_macedonians"]
        YUG_crush_the_ustasa["YUG_crush_the_ustasa"]
        YUG_devolved_croatia(["YUG_devolved_croatia"])
        YUG_dissolve_serbia(["YUG_dissolve_serbia"])
        YUG_divide_bosnia["YUG_divide_bosnia"]
        YUG_end_the_regency[["YUG_end_the_regency"]]
        YUG_establish_the_banovina_of_croatia["YUG_establish_the_banovina_of_croatia"]
        YUG_evolution[["YUG_evolution"]]
        YUG_fate_of_banat["YUG_fate_of_banat"]
        YUG_friendship_treaty_with_italy["YUG_friendship_treaty_with_italy"]
        YUG_irredentism_towards_italy[["YUG_irredentism_towards_italy"]]
        YUG_reinforce_old_alliances["YUG_reinforce_old_alliances"]
        YUG_safeguard_bosnia["YUG_safeguard_bosnia"]
        YUG_slovenia_for_support["YUG_slovenia_for_support"]
        YUG_subjugate_albania[["YUG_subjugate_albania"]]
        YUG_surrender_macedonia["YUG_surrender_macedonia"]
        YUG_united_autonomous_croatia(["YUG_united_autonomous_croatia"])
        YUG_western_focus(["YUG_western_focus"])
        YUG_attack_italy --> YUG_claim_bulgaria
        YUG_attack_italy --> YUG_subjugate_albania
        YUG_attract_axis_capital --> YUG_evolution
        YUG_ban_slovene_nationalist_parties --> YUG_concessions_for_macedonians
        YUG_ban_slovene_nationalist_parties --> YUG_surrender_macedonia
        YUG_concessions_for_macedonians --> YUG_end_the_regency
        YUG_crush_the_ustasa --> YUG_ban_slovene_nationalist_parties
        YUG_crush_the_ustasa --> YUG_slovenia_for_support
        YUG_devolved_croatia --> YUG_divide_bosnia
        YUG_devolved_croatia --> YUG_safeguard_bosnia
        YUG_dissolve_serbia --> YUG_fate_of_banat
        YUG_divide_bosnia --> YUG_fate_of_banat
        YUG_end_the_regency --> YUG_irredentism_towards_italy
        YUG_establish_the_banovina_of_croatia --> YUG_ban_slovene_nationalist_parties
        YUG_establish_the_banovina_of_croatia --> YUG_slovenia_for_support
        YUG_evolution --> YUG_crush_the_ustasa
        YUG_evolution --> YUG_establish_the_banovina_of_croatia
        YUG_fate_of_banat --> YUG_end_the_regency
        YUG_friendship_treaty_with_italy --> YUG_attract_allied_capital
        YUG_friendship_treaty_with_italy --> YUG_attract_axis_capital
        YUG_irredentism_towards_italy --> YUG_attack_italy
        YUG_reinforce_old_alliances --> YUG_attract_allied_capital
        YUG_reinforce_old_alliances --> YUG_attract_axis_capital
        YUG_safeguard_bosnia --> YUG_fate_of_banat
        YUG_slovenia_for_support --> YUG_concessions_for_macedonians
        YUG_slovenia_for_support --> YUG_surrender_macedonia
        YUG_surrender_macedonia --> YUG_end_the_regency
        YUG_united_autonomous_croatia --> YUG_divide_bosnia
        YUG_united_autonomous_croatia --> YUG_safeguard_bosnia
        YUG_western_focus --> YUG_friendship_treaty_with_italy
        YUG_western_focus --> YUG_reinforce_old_alliances
        YUG_ban_slovene_nationalist_parties x--x YUG_slovenia_for_support
        YUG_concessions_for_macedonians x--x YUG_surrender_macedonia
        YUG_crush_the_ustasa x--x YUG_establish_the_banovina_of_croatia
        YUG_devolved_croatia x--x YUG_united_autonomous_croatia
        YUG_divide_bosnia x--x YUG_safeguard_bosnia
        YUG_friendship_treaty_with_italy x--x YUG_reinforce_old_alliances
    end
```

## Turkey

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 16 | TUR | Ottoman restoration scenario | GRE, IRQ | GRE, YUG | `pivot_to_the_past`, `restore_the_divan`, `return_of_the_sultan`, `purge_the_kemalists`, `reclaiming_our_lost_empire`, `reaffirm_balkan_hegemony`, `reclaim_macedonia`, `secure_the_iraqi_oil`, `pivot_to_the_past`, `restore_the_divan`, `return_of_the_sultan`, `purge_the_kemalists`, `reclaiming_our_lost_empire`, `reaffirm_balkan_hegemony`, `reclaim_macedonia`, `restore_suleinmans_heritage` | ready |

### Arc 16: Ottoman restoration scenario

The restoration arc: Turkey pivots to the past, restores the divan and
returns the sultan, whose restored government carries the imperial
claims that follow - reclaiming our lost empire, reaffirming Balkan
hegemony and reclaiming Macedonia. Variant A then secures the Iraqi
oil; variant B restores Suleiman's heritage after Macedonia (the Rt56
substitute for the vanilla Austro-Hungarian claim focus, absent here).
The variant roll picks the southern pair (GRE, IRQ) or the Balkan pair
(GRE, YUG); the ladder releases claims and incidents at the crises rung
and ultimatums plus join offers at peak.

**Telemetry labels**: `sc_goal`: gre_on_tur, irq_on_tur, tur_on_gre, tur_on_irq, tur_on_yug, yug_on_tur; `sc_justify`: tur_on_gre, tur_on_irq, tur_on_yug.

```mermaid
flowchart TD
    subgraph arc16
        TUR_aligning_bulgaria["TUR_aligning_bulgaria"]
        TUR_approve_the_funkplan["TUR_approve_the_funkplan"]
        TUR_assess_our_future["TUR_assess_our_future"]
        TUR_continue_the_policy_of_etatism["TUR_continue_the_policy_of_etatism"]
        TUR_fully_integrate_the_is_bank["TUR_fully_integrate_the_is_bank"]
        TUR_holding_our_first_multi_party_election["TUR_holding_our_first_multi_party_election"]
        TUR_invite_german_officers_to_izmir["TUR_invite_german_officers_to_izmir"]
        TUR_join_the_axis["TUR_join_the_axis"]
        TUR_lift_the_ban_on_other_political_parties["TUR_lift_the_ban_on_other_political_parties"]
        TUR_one_party_many_faces(["TUR_one_party_many_faces"])
        TUR_peace_in_the_world["TUR_peace_in_the_world"]
        TUR_pivot_to_the_past[["TUR_pivot_to_the_past"]]
        TUR_privatize_the_anadolu_agency["TUR_privatize_the_anadolu_agency"]
        TUR_purge_the_kemalists[["TUR_purge_the_kemalists"]]
        TUR_reaffirm_balkan_hegemony[["TUR_reaffirm_balkan_hegemony"]]
        TUR_reclaim_macedonia[["TUR_reclaim_macedonia"]]
        TUR_reclaiming_our_lost_empire[["TUR_reclaiming_our_lost_empire"]]
        TUR_reconfigure_our_foreign_policy["TUR_reconfigure_our_foreign_policy"]
        TUR_restore_suleinmans_heritage[["TUR_restore_suleinmans_heritage"]]
        TUR_restore_the_divan[["TUR_restore_the_divan"]]
        TUR_return_of_the_sultan[["TUR_return_of_the_sultan"]]
        TUR_secure_the_iraqi_oil[["TUR_secure_the_iraqi_oil"]]
        TUR_solidify_the_seventh_inonu_government(["TUR_solidify_the_seventh_inonu_government"])
        TUR_the_clodius_agreement["TUR_the_clodius_agreement"]
        TUR_the_german_turkish_friendship_treaty["TUR_the_german_turkish_friendship_treaty"]
        TUR_the_montreux_convention["TUR_the_montreux_convention"]
        TUR_the_tuz_golu_training_facility["TUR_the_tuz_golu_training_facility"]
        TUR_traditionalize_the_ataturk_legacy["TUR_traditionalize_the_ataturk_legacy"]
        TUR_aligning_bulgaria --> TUR_restore_suleinmans_heritage
        TUR_approve_the_funkplan --> TUR_join_the_axis
        TUR_assess_our_future --> TUR_peace_in_the_world
        TUR_continue_the_policy_of_etatism --> TUR_the_montreux_convention
        TUR_fully_integrate_the_is_bank --> TUR_privatize_the_anadolu_agency
        TUR_fully_integrate_the_is_bank --> TUR_the_montreux_convention
        TUR_holding_our_first_multi_party_election --> TUR_traditionalize_the_ataturk_legacy
        TUR_invite_german_officers_to_izmir --> TUR_join_the_axis
        TUR_join_the_axis --> TUR_the_tuz_golu_training_facility
        TUR_lift_the_ban_on_other_political_parties --> TUR_holding_our_first_multi_party_election
        TUR_one_party_many_faces --> TUR_continue_the_policy_of_etatism
        TUR_one_party_many_faces --> TUR_fully_integrate_the_is_bank
        TUR_peace_in_the_world --> TUR_reconfigure_our_foreign_policy
        TUR_pivot_to_the_past --> TUR_restore_the_divan
        TUR_privatize_the_anadolu_agency --> TUR_lift_the_ban_on_other_political_parties
        TUR_reaffirm_balkan_hegemony --> TUR_aligning_bulgaria
        TUR_reaffirm_balkan_hegemony --> TUR_reclaim_macedonia
        TUR_reclaim_macedonia --> TUR_restore_suleinmans_heritage
        TUR_reclaiming_our_lost_empire --> TUR_reaffirm_balkan_hegemony
        TUR_reconfigure_our_foreign_policy --> TUR_the_german_turkish_friendship_treaty
        TUR_restore_the_divan --> TUR_reclaiming_our_lost_empire
        TUR_restore_the_divan --> TUR_return_of_the_sultan
        TUR_return_of_the_sultan --> TUR_purge_the_kemalists
        TUR_solidify_the_seventh_inonu_government --> TUR_continue_the_policy_of_etatism
        TUR_the_clodius_agreement --> TUR_approve_the_funkplan
        TUR_the_german_turkish_friendship_treaty --> TUR_invite_german_officers_to_izmir
        TUR_the_german_turkish_friendship_treaty --> TUR_the_clodius_agreement
        TUR_the_montreux_convention --> TUR_assess_our_future
        TUR_the_tuz_golu_training_facility --> TUR_secure_the_iraqi_oil
        TUR_traditionalize_the_ataturk_legacy --> TUR_pivot_to_the_past
        TUR_continue_the_policy_of_etatism x--x TUR_fully_integrate_the_is_bank
    end
```

## Brazil

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 17 | BRA | Estado novo scenario | BOL, URG | BOL, CHL | `tribunal_de_seguranca_nacional`, `ensure_continued_military_support`, `estado_novo`, `the_polaca`, `domination_of_the_americas`, `attack_bolivia`, `tribunal_de_seguranca_nacional`, `ensure_continued_military_support`, `estado_novo`, `the_polaca`, `domination_of_the_americas`, `attack_bolivia`, `attack_chile` | ready |

### Arc 17: Estado novo scenario

The Estado Novo arc: Brazil builds the national security tribunal,
keeps the military's support and proclaims the new state under Vargas,
whose restored government then carries the domination of the Americas
southward. The variant roll picks the River Plate pair (BOL, URG) or
the Pacific pair (BOL, CHL); the ladder releases claims and incidents
at the crises rung and ultimatums plus join offers at peak. The arc
holds its clock until the regime change lands: Brazil starts
democratic, and the domination focuses ask for the new government.

**Telemetry labels**: `sc_goal`: bol_on_bra, bra_on_bol, bra_on_chl, bra_on_urg, chl_on_bra, urg_on_bra; `sc_justify`: bra_on_bol, bra_on_chl, bra_on_urg.

```mermaid
flowchart TD
    subgraph arc17
        BRA_anaue(["BRA_anaue"])
        BRA_attack_bolivia[["BRA_attack_bolivia"]]
        BRA_attack_chile[["BRA_attack_chile"]]
        BRA_ban_political_parties["BRA_ban_political_parties"]
        BRA_brazil_integral["BRA_brazil_integral"]
        BRA_cohen_plan["BRA_cohen_plan"]
        BRA_constitutional_monarchy["BRA_constitutional_monarchy"]
        BRA_decree_no_37["BRA_decree_no_37"]
        BRA_demand_portugese_submission["BRA_demand_portugese_submission"]
        BRA_demand_portugese_territory["BRA_demand_portugese_territory"]
        BRA_departamento_feminino["BRA_departamento_feminino"]
        BRA_domination_of_the_americas[["BRA_domination_of_the_americas"]]
        BRA_empire_of_brazil["BRA_empire_of_brazil"]
        BRA_ensure_continued_military_support[["BRA_ensure_continued_military_support"]]
        BRA_establish_psad["BRA_establish_psad"]
        BRA_estado_novo[["BRA_estado_novo"]]
        BRA_ethical_internationalism["BRA_ethical_internationalism"]
        BRA_federal_employment_plan["BRA_federal_employment_plan"]
        BRA_guyana_crisis["BRA_guyana_crisis"]
        BRA_in_vargas_we_trust["BRA_in_vargas_we_trust"]
        BRA_integrity_of_the_fatherland["BRA_integrity_of_the_fatherland"]
        BRA_paraguay_intervention["BRA_paraguay_intervention"]
        BRA_petropolis_line["BRA_petropolis_line"]
        BRA_reclaim_territory_in_south_america["BRA_reclaim_territory_in_south_america"]
        BRA_reject_cosmopolitanism["BRA_reject_cosmopolitanism"]
        BRA_restoration_of_honor["BRA_restoration_of_honor"]
        BRA_restore_the_coffee_barons["BRA_restore_the_coffee_barons"]
        BRA_reward_army_loyalty["BRA_reward_army_loyalty"]
        BRA_romanticize_the_old_empire(["BRA_romanticize_the_old_empire"])
        BRA_secure_our_borders["BRA_secure_our_borders"]
        BRA_the_polaca[["BRA_the_polaca"]]
        BRA_tribunal_de_seguranca_nacional(["BRA_tribunal_de_seguranca_nacional"])
        BRA_undermine_democracy["BRA_undermine_democracy"]
        BRA_use_the_national_security_law["BRA_use_the_national_security_law"]
        BRA_vassouras_line["BRA_vassouras_line"]
        BRA_work_with_the_integralists["BRA_work_with_the_integralists"]
        BRA_anaue --> BRA_departamento_feminino
        BRA_anaue --> BRA_reject_cosmopolitanism
        BRA_attack_bolivia --> BRA_attack_chile
        BRA_ban_political_parties --> BRA_decree_no_37
        BRA_ban_political_parties --> BRA_federal_employment_plan
        BRA_brazil_integral --> BRA_ethical_internationalism
        BRA_cohen_plan --> BRA_estado_novo
        BRA_constitutional_monarchy --> BRA_undermine_democracy
        BRA_decree_no_37 --> BRA_reward_army_loyalty
        BRA_demand_portugese_submission --> BRA_restoration_of_honor
        BRA_demand_portugese_territory --> BRA_restoration_of_honor
        BRA_departamento_feminino --> BRA_in_vargas_we_trust
        BRA_departamento_feminino --> BRA_integrity_of_the_fatherland
        BRA_domination_of_the_americas --> BRA_guyana_crisis
        BRA_empire_of_brazil --> BRA_demand_portugese_submission
        BRA_empire_of_brazil --> BRA_demand_portugese_territory
        BRA_empire_of_brazil --> BRA_reclaim_territory_in_south_america
        BRA_ensure_continued_military_support --> BRA_cohen_plan
        BRA_ensure_continued_military_support --> BRA_estado_novo
        BRA_establish_psad --> BRA_decree_no_37
        BRA_establish_psad --> BRA_federal_employment_plan
        BRA_estado_novo --> BRA_the_polaca
        BRA_ethical_internationalism --> BRA_domination_of_the_americas
        BRA_federal_employment_plan --> BRA_reward_army_loyalty
        BRA_guyana_crisis --> BRA_attack_bolivia
        BRA_guyana_crisis --> BRA_paraguay_intervention
        BRA_in_vargas_we_trust --> BRA_brazil_integral
        BRA_integrity_of_the_fatherland --> BRA_brazil_integral
        BRA_paraguay_intervention --> BRA_attack_chile
        BRA_petropolis_line --> BRA_restore_the_coffee_barons
        BRA_reclaim_territory_in_south_america --> BRA_restoration_of_honor
        BRA_reject_cosmopolitanism --> BRA_in_vargas_we_trust
        BRA_reject_cosmopolitanism --> BRA_integrity_of_the_fatherland
        BRA_restoration_of_honor --> BRA_secure_our_borders
        BRA_restore_the_coffee_barons --> BRA_constitutional_monarchy
        BRA_reward_army_loyalty --> BRA_secure_our_borders
        BRA_romanticize_the_old_empire --> BRA_petropolis_line
        BRA_romanticize_the_old_empire --> BRA_vassouras_line
        BRA_secure_our_borders --> BRA_domination_of_the_americas
        BRA_the_polaca --> BRA_ban_political_parties
        BRA_the_polaca --> BRA_establish_psad
        BRA_tribunal_de_seguranca_nacional --> BRA_ensure_continued_military_support
        BRA_tribunal_de_seguranca_nacional --> BRA_work_with_the_integralists
        BRA_undermine_democracy --> BRA_use_the_national_security_law
        BRA_use_the_national_security_law --> BRA_empire_of_brazil
        BRA_vassouras_line --> BRA_restore_the_coffee_barons
        BRA_work_with_the_integralists --> BRA_cohen_plan
        BRA_demand_portugese_submission x--x BRA_demand_portugese_territory
        BRA_in_vargas_we_trust x--x BRA_integrity_of_the_fatherland
        BRA_petropolis_line x--x BRA_vassouras_line
    end
```

## Saudi_arabia

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 22 | SAU | Arabian expansion scenario | YEM, OMA | IRQ, PER | `the_unifier`, `diplomacy_in_the_sand`, `seek_german_arms`, `provide_shelter_for_fritz_gobba`, `move_toward_german_alignment`, `spread_islam_force`, `destabilize_the_east`, `war_with_yemen_and_oman`, `the_unifier`, `diplomacy_in_the_sand`, `seek_german_arms`, `provide_shelter_for_fritz_gobba`, `move_toward_german_alignment`, `spread_islam_force`, `destabilize_the_east`, `crush_the_golden_square`, `attack_iran` | ready |

### Arc 22: Arabian expansion scenario

The unification arc: Saudi Arabia unifies the tribes, does its
diplomacy in the sand, seeks German arms and shelters Fritz Grobba,
moves toward German alignment, spreads Islam by force and destabilizes
the east. The variant roll picks the southern pair (YEM, OMA) behind
the war for Yemen and Oman, or crushes the Golden Square and attacks
Iran in the north. The long ladder accounts for the late-summer 1937
gate on the trunk: claims and incidents at the crises rung and
ultimatums plus join offers at peak. The arc holds its clock until the
fascist government lands.

**Telemetry labels**: `sc_goal`: irq_on_sau, oma_on_sau, per_on_sau, sau_on_irq, sau_on_oma, sau_on_per, sau_on_yem, yem_on_sau; `sc_justify`: sau_on_irq, sau_on_oma, sau_on_per, sau_on_yem.

```mermaid
flowchart TD
    subgraph arc22
        SAU_2_Invite_the_Soviet_oil_barons["SAU_2_Invite_the_Soviet_oil_barons"]
        SAU_attack_iran[["SAU_attack_iran"]]
        SAU_concessions_to_standard_oil["SAU_concessions_to_standard_oil"]
        SAU_crush_the_golden_square(["SAU_crush_the_golden_square"])
        SAU_deal_with_bp["SAU_deal_with_bp"]
        SAU_destabilize_the_east[["SAU_destabilize_the_east"]]
        SAU_diplomacy_in_the_sand[["SAU_diplomacy_in_the_sand"]]
        SAU_enforce_the_zakat["SAU_enforce_the_zakat"]
        SAU_improve_our_infrastructure["SAU_improve_our_infrastructure"]
        SAU_increase_oil_exportations_to_the_allies(["SAU_increase_oil_exportations_to_the_allies"])
        SAU_influence_the_king["SAU_influence_the_king"]
        SAU_invite_brabag["SAU_invite_brabag"]
        SAU_invite_foreign_investors["SAU_invite_foreign_investors"]
        SAU_invite_western_advisors(["SAU_invite_western_advisors"])
        SAU_liberalize_the_market["SAU_liberalize_the_market"]
        SAU_move_toward_german_alignment[["SAU_move_toward_german_alignment"]]
        SAU_placate_the_tribes["SAU_placate_the_tribes"]
        SAU_political_correctness(["SAU_political_correctness"])
        SAU_provide_shelter_for_fritz_gobba[["SAU_provide_shelter_for_fritz_gobba"]]
        SAU_reform_the_tax_system(["SAU_reform_the_tax_system"])
        SAU_reject_the_riyadh_line["SAU_reject_the_riyadh_line"]
        SAU_seek_german_arms[["SAU_seek_german_arms"]]
        SAU_solve_the_jafurah_dispute["SAU_solve_the_jafurah_dispute"]
        SAU_spread_islam_force[["SAU_spread_islam_force"]]
        SAU_the_unifier(["SAU_the_unifier"])
        SAU_war_with_yemen_and_oman[["SAU_war_with_yemen_and_oman"]]
        SAU_2_Invite_the_Soviet_oil_barons --> SAU_placate_the_tribes
        SAU_concessions_to_standard_oil --> SAU_liberalize_the_market
        SAU_deal_with_bp --> SAU_improve_our_infrastructure
        SAU_deal_with_bp --> SAU_liberalize_the_market
        SAU_destabilize_the_east --> SAU_attack_iran
        SAU_destabilize_the_east --> SAU_war_with_yemen_and_oman
        SAU_diplomacy_in_the_sand --> SAU_seek_german_arms
        SAU_enforce_the_zakat --> SAU_influence_the_king
        SAU_invite_brabag --> SAU_invite_foreign_investors
        SAU_invite_brabag --> SAU_placate_the_tribes
        SAU_invite_foreign_investors --> SAU_seek_german_arms
        SAU_liberalize_the_market --> SAU_diplomacy_in_the_sand
        SAU_liberalize_the_market --> SAU_seek_german_arms
        SAU_move_toward_german_alignment --> SAU_spread_islam_force
        SAU_placate_the_tribes --> SAU_diplomacy_in_the_sand
        SAU_placate_the_tribes --> SAU_seek_german_arms
        SAU_political_correctness --> SAU_destabilize_the_east
        SAU_provide_shelter_for_fritz_gobba --> SAU_move_toward_german_alignment
        SAU_reform_the_tax_system --> SAU_influence_the_king
        SAU_reject_the_riyadh_line --> SAU_2_Invite_the_Soviet_oil_barons
        SAU_reject_the_riyadh_line --> SAU_concessions_to_standard_oil
        SAU_reject_the_riyadh_line --> SAU_invite_brabag
        SAU_seek_german_arms --> SAU_enforce_the_zakat
        SAU_seek_german_arms --> SAU_provide_shelter_for_fritz_gobba
        SAU_solve_the_jafurah_dispute --> SAU_concessions_to_standard_oil
        SAU_solve_the_jafurah_dispute --> SAU_deal_with_bp
        SAU_spread_islam_force --> SAU_destabilize_the_east
        SAU_the_unifier --> SAU_reject_the_riyadh_line
        SAU_the_unifier --> SAU_solve_the_jafurah_dispute
        SAU_2_Invite_the_Soviet_oil_barons x--x SAU_concessions_to_standard_oil
        SAU_2_Invite_the_Soviet_oil_barons x--x SAU_deal_with_bp
        SAU_2_Invite_the_Soviet_oil_barons x--x SAU_invite_brabag
        SAU_concessions_to_standard_oil x--x SAU_deal_with_bp
        SAU_concessions_to_standard_oil x--x SAU_invite_brabag
        SAU_deal_with_bp x--x SAU_invite_brabag
        SAU_reject_the_riyadh_line x--x SAU_solve_the_jafurah_dispute
    end
```

## R56_portugal

| # | Aggressor | Arc | Variant a | Key focuses | Status |
|---|---|---|---|---|---|
| 23 | POR | Brazil revenge scenario | BRA | `restore_valiance_to_the_nation`, `radicalize_salazars_allies`, `march_on_lisbon`, `restore_the_empire`, `strengthen_the_colonial_administration`, `avenge_our_overseas_losses`, `destabilize_brazil`, `avenge_the_1821_disaster` | ready |

### Arc 23: Brazil revenge scenario

The revenge arc: Portugal restores valiance to the nation, radicalizes
Salazar's allies, marches on Lisbon and restores the empire, then
strengthens the colonial administration, avenges its overseas losses,
destabilizes Brazil and avenges the 1821 disaster. A single target
(BRA) means no variant roll. The ladder releases claims and incidents
at the crises rung and the ultimatum plus join offers at peak. The arc
holds its clock until the fascist government lands.

**Telemetry labels**: `sc_goal`: bra_on_por, por_on_bra; `sc_justify`: por_on_bra.

```mermaid
flowchart TD
    subgraph arc23
        POR_avenge_our_overseas_losses[["POR_avenge_our_overseas_losses"]]
        POR_avenge_the_1821_disaster[["POR_avenge_the_1821_disaster"]]
        POR_continue_the_public_works_r56(["POR_continue_the_public_works_r56"])
        POR_destabilize_brazil[["POR_destabilize_brazil"]]
        POR_march_on_lisbon[["POR_march_on_lisbon"]]
        POR_radicalize_salazars_allies[["POR_radicalize_salazars_allies"]]
        POR_restore_the_empire[["POR_restore_the_empire"]]
        POR_restore_valiance_to_the_nation(["POR_restore_valiance_to_the_nation"])
        POR_strengthen_the_colonial_administration[["POR_strengthen_the_colonial_administration"]]
        POR_avenge_our_overseas_losses --> POR_destabilize_brazil
        POR_continue_the_public_works_r56 --> POR_strengthen_the_colonial_administration
        POR_destabilize_brazil --> POR_avenge_the_1821_disaster
        POR_march_on_lisbon --> POR_restore_the_empire
        POR_radicalize_salazars_allies --> POR_march_on_lisbon
        POR_restore_the_empire --> POR_avenge_our_overseas_losses
        POR_restore_valiance_to_the_nation --> POR_radicalize_salazars_allies
    end
```
