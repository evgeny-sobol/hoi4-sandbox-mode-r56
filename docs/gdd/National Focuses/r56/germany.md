# GER_develop_modern_maneuver_warfare

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n1{"GER_develop_modern_maneuver_warfare"}
        n2["GER_dive_bombers"]
    end
    subgraph tier_1["Tier 1"]
        n3["GER_adopt_new_panzer_doctrine"]
        n4["GER_enigma"]
        n5["GER_fortify_the_vaterland"]
        n6["GER_the_prussian_legacy"]
    end
    subgraph tier_2["Tier 2"]
        n7["GER_advanced_panzer_research"]
        n8["GER_all_terrain_military_motorcycle"]
        n9["GER_improve_motorized_troops"]
        n10["GER_instill_auftragstaktik"]
        n11["GER_lessons_of_the_great_war"]
        n12["GER_panzer_troops_school"]
        n13["GER_salvage_captured_equipment"]
    end
    subgraph tier_3["Tier 3"]
        n14["GER_artillery_bombardment"]
        n15["GER_combined_arms"]
        n16["GER_counter_anti_tank"]
        n17["GER_counter_deep_battle"]
        n18["GER_establish_the_afrikakorps"]
        n19["GER_establish_the_skijager"]
        n20["GER_expand_kummersdorfs_capacity"]
        n21{"GER_panzergrenadier"}
    end
    subgraph tier_4["Tier 4"]
        n22["GER_defend_the_vaterland"]
        n23["GER_improve_the_logistics_system"]
        n24["GER_kriegslokomotiven"]
        n25["GER_nationalize_ford_factories"]
        n26["GER_stormtroopers"]
    end
    subgraph tier_5["Tier 5"]
        n27["GER_desperate_measures"]
    end
    subgraph tier_6["Tier 6"]
        n28["GER_found_the_volkssturm"]
        n29["GER_greater_collaborator_conscription"]
    end
    subgraph tier_7["Tier 7"]
        n30["GER_front_line_cities"]
        n31["GER_uranverein"]
        n32["GER_werewolves"]
    end
    subgraph tier_8["Tier 8"]
        n33["GER_a_world_in_flames"]
    end
    n30 --> n33
    n1 --> n3
    n3 --> n7
    n6 --> n8
    n3 --> n8
    n11 --> n14
    n9 --> n14
    n7 --> n15
    n2 --> n15
    n13 --> n16
    n12 --> n16
    n8 --> n17
    n11 --> n17
    n21 --> n22
    n23 --> n27
    n22 --> n27
    n1 --> n4
    n10 --> n18
    n10 --> n19
    n7 --> n20
    n12 --> n20
    n1 --> n5
    n27 --> n28
    n29 --> n30
    n28 --> n30
    n27 --> n29
    n6 --> n9
    n21 --> n23
    n6 --> n10
    n3 --> n10
    n21 --> n24
    n6 --> n11
    n21 --> n25
    n3 --> n12
    n10 --> n21
    n6 --> n13
    n3 --> n13
    n14 --> n26
    n1 --> n6
    n29 --> n31
    n28 --> n32
    n3 x--x n6
    n22 x--x n23
```

# GER_die_letzte_verschwoerung

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n34["GER_a_new_monarch_for_a_new_age"]
        n35{"GER_die_letzte_verschwoerung"}
        n36{"GER_embrace_christian_humanism"}
        n37["GER_heed_von_neuraths_concerns"]
        n38["GER_oppose_hitler_ww"]
        n39["GER_pass_the_beck_constiution_copy"]
        n40["GER_remilitarize_the_rhineland"]
        n41["GER_shake_off_the_fascist_yoke_dummy"]
    end
    subgraph tier_1["Tier 1"]
        n42["GER_clamp_down_on_the_ruhr"]
        n43["GER_found_the_german_interim_government"]
        n44{"GER_found_the_new_german_state"}
        n45["GER_international_brigades"]
        n46["GER_rally_the_nation"]
        n47{"GER_step_back_into_the_international_community"}
    end
    subgraph tier_2["Tier 2"]
        n48["GER_GER_fate_of_nazism"]
        n49{"GER_a_greater_appeal_to_moscow"}
        n50["GER_a_martial_state"]
        n51["GER_an_outstreched_arm_towards_the_east"]
        n52{"GER_build_a_pakt_around_berlin"}
        n53["GER_heavy_handed_foreign_policy"]
        n54["GER_radicalize_german_workers"]
        n55{"GER_reaffirm_territorial_claims"}
        n56{"GER_reapproach_the_west"}
        n57["GER_rebuild_the_nation_ww"]
        n58["GER_shake_off_the_fascist_yoke"]
        n59{"GER_the_abwehrs_germany"}
        n60["GER_the_kaiser_rises"]
        n61["GER_wehrhafte_demokratie"]
    end
    subgraph tier_3["Tier 3"]
        n62["GER_a_europe_around_the_reich"]
        n63["GER_a_europe_of_the_fatherlands"]
        n64["GER_a_human_face_for_europe"]
        n65["GER_appeal_for_autonomy"]
        n66["GER_encircle_the_entente_powers"]
        n67["GER_end_the_austria_debate"]
        n68["GER_fight_the_apo"]
        n69["GER_liberation_for_the_sudetendeutsche"]
        n70["GER_loose_the_abwehr_on_the_opposition"]
        n71["GER_military_depoliticization"]
        n72["GER_move_towards_autocracy"]
        n73{"GER_move_towards_responsible_governance"}
        n74["GER_offer_goerdeler_reconciliation"]
        n75["GER_officialize_the_volksarmee"]
        n76["GER_political_commissars_focus"]
        n77{"GER_rekindle_the_franco_german_rivalry"}
        n78["GER_renegotiate_versailles_new"]
        n79["GER_restore_legality_to_germany"]
        n80["GER_revitalize_the_nation"]
        n81["GER_secure_control_over_the_brigades"]
        n82["GER_secure_western_science_funding"]
        n83{"GER_solve_the_danzig_issue"}
        n84["GER_strengthen_soviet_political_support"]
        n85["GER_the_old_man_still_has_it"]
        n86["GER_the_revolution_secured"]
    end
    subgraph tier_4["Tier 4"]
        n87["GER_a_dictated_parliament"]
        n88["GER_a_guided_kaiserreich"]
        n89["GER_align_the_balkans"]
        n90["GER_an_era_of_honor"]
        n91["GER_as_with_the_sa_so_with_the_antifa"]
        n92["GER_ban_internal_operations"]
        n93["GER_clear_the_facist_lair"]
        n94["GER_demokratieschutzgesetz"]
        n95["GER_embark_on_the_quest_to_absolutism"]
        n96["GER_end_the_german_brain_drain"]
        n97["GER_establish_the_european_coal_and_steel_community"]
        n98["GER_extol_prussian_virtue"]
        n99["GER_forge_an_alliance_with_the_church"]
        n100["GER_form_the_presidency"]
        n101["GER_germans_everywhere_united"]
        n102["GER_glorify_stalins_image"]
        n103["GER_increase_factional_defenses"]
        n104["GER_install_a_loyal_army_chief"]
        n105["GER_move_to_restore_brest_litovsk"]
        n106["GER_organize_workers_councils"]
        n107["GER_our_own_lennin"]
        n108["GER_politicize_the_abwehr"]
        n109["GER_reestablish_colonial_claims"]
        n110["GER_return_the_exiles"]
        n111["GER_the_berlin_trials"]
        n112["GER_the_canaris_wilhelm_pakt"]
        n113["GER_towards_a_european_research_sphere"]
    end
    subgraph tier_5["Tier 5"]
        n114{"GER_a_guiding_hand_in_politics"}
        n115["GER_an_iron_fist_on_the_state"]
        n116["GER_consolidate_the_new_system"]
        n117["GER_consolidate_the_party_leadership"]
        n118["GER_control_the_press"]
        n119["GER_declare_the_presidential_republic"]
        n120["GER_form_the_league_of_patriots"]
        n121{"GER_foster_a_progress_cult"}
        n122["GER_implement_state_religion"]
        n123["GER_nie_wieder_ist_jetzt"]
        n124["GER_pass_the_beck_constiution"]
        n125["GER_r56_pool_technical_know_how"]
        n126["GER_r56_shared_r_and_d_programs"]
        n127["GER_ready_the_army_for_the_external_threat"]
        n128{"GER_reconcile_the_crown_prince"}
        n129["GER_rely_on_divine_right"]
        n130{"GER_restore_discipline_in_the_military"}
        n131["GER_unite_the_working_class"]
        n132["GER_vanquish_the_eastern_threat"]
        n133["GER_whip_the_party_into_line"]
    end
    subgraph tier_6["Tier 6"]
        n134["GER_an_irresistable_moral_guide"]
        n135["GER_an_old_germany_for_a_new_age"]
        n136["GER_approach_the_anglosphere"]
        n137["GER_consolidate_the_kaiserreich"]
        n138["GER_deal_with_resistance_in_the_heer"]
        n139["GER_expand_liberalization_efforts"]
        n140["GER_hold_new_elections"]
        n141["GER_import_soviet_sciences"]
        n142["GER_integrate_the_dnvp"]
        n143["GER_integrate_the_monarchists"]
        n144["GER_integrate_the_zentrum"]
        n145["GER_military_led_state_building"]
        n146["GER_open_the_asia_department"]
        n147["GER_open_up_a_latin_connection"]
        n148["GER_r56_mannheim_project"]
        n149["GER_reach_out_to_old_allies"]
        n150["GER_remove_fatherlandless_fellows_from_power"]
        n151["GER_restore_the_fahneneid"]
        n152["GER_return_to_german_brilliance"]
        n153["GER_spread_ideals_of_soldierly_conscience"]
        n154["GER_thalmanns_cult_of_personality"]
        n155["GER_the_national_congress_of_councils"]
        n156["GER_towards_european_revolution"]
        n157["GER_work_with_the_aristocracy"]
    end
    subgraph tier_7["Tier 7"]
        n158["GER_alliance_with_the_united_evangelical_church"]
        n159["GER_bring_back_the_old_heirarchy"]
        n160["GER_build_a_cult_of_personality"]
        n161["GER_distance_from_past_mistakes"]
        n162{"GER_dnvp_in_coalition"}
        n163{"GER_dstp_in_coalition"}
        n164{"GER_dvu_in_coalition"}
        n165["GER_expand_the_reichsverweserschaft"]
        n166["GER_international_pro_european_propaganda"]
        n167["GER_kpd_in_coalition"]
        n168["GER_militarize_socity"]
        n169{"GER_nraf_in_coalition"}
        n170["GER_power_to_the_aristocracy"]
        n171["GER_prepare_the_new_era"]
        n172["GER_ready_the_political_sturcture"]
        n173["GER_secure_the_armys_support"]
        n174["GER_spd_in_coalition"]
        n175["GER_unite_the_bearocratic_colossus"]
        n176["GER_zentrum_in_coalition"]
    end
    subgraph tier_8["Tier 8"]
        n177["GER_a_germany_of_the_elites"]
        n178["GER_adenauers_chance"]
        n179["GER_all_under_the_grey_emminence"]
        n180{"GER_choose_an_heir_for_wels"}
        n181["GER_consolidate_elite_support"]
        n182{"GER_deal_with_inner_party_opposition"}
        n183{"GER_deal_with_the_officier_corps"}
        n184["GER_declare_the_ecr"]
        n185{"GER_embrace_secularism"}
        n186["GER_end_the_divide_between_state_and_church"]
        n187["GER_entrench_the_gilded_cage"]
        n188["GER_espouse_voelkish_nationalism"]
        n189["GER_fight_for_dvu_stability"]
        n190["GER_focus_on_political_education"]
        n191["GER_goerdelers_new_party"]
        n192{"GER_highten_nationalist_rethoric"}
        n193["GER_hugenburgs_legacy"]
        n194["GER_industrial_collectivization"]
        n195["GER_invest_in_the_naval_pet_project"]
        n196["GER_legacy_of_stresemann"]
        n197["GER_legalize_the_kjvd"]
        n198["GER_maintian_strict_anti_marxism"]
        n199["GER_offer_concessions_to_the_elites"]
        n200["GER_positive_christianty"]
        n201["GER_radicalize_the_army"]
        n202{"GER_radicalize_the_workers"}
        n203["GER_readdress_the_kaiserfrage"]
        n204["GER_reapproachment_with_moscow"]
        n205["GER_redistribute_wealth"]
        n206{"GER_revive_gestapo_remnants"}
        n207{"GER_revolution_in_german_culture"}
        n208["GER_the_compromise_for_national_order"]
        n209["GER_the_legacy_of_the_sozialistengesetze"]
        n210["GER_the_party_under_stegerwald"]
        n211{"GER_undermine_german_democracy"}
        n212["GER_undo_the_secularization_of_germany"]
        n213["GER_utilize_pro_democratic_propaganda"]
        n214["GER_utilize_the_zentrum_freeze"]
        n215["GER_wirths_new_zentrum"]
    end
    subgraph tier_9["Tier 9"]
        n216["GER_a_new_national_anthem"]
        n217["GER_achieve_national_renewal"]
        n218["GER_an_eye_towards_the_east"]
        n219["GER_apply_the_reichskonkordat_to_the_republic"]
        n220["GER_bring_about_the_second_revolution"]
        n221["GER_build_up_worker_and_peasant_councils"]
        n222["GER_cater_to_the_masses"]
        n223["GER_centralize_the_state"]
        n224["GER_collapse_our_institutions"]
        n225["GER_combat_the_reactionary"]
        n226["GER_coopt_the_sa"]
        n227["GER_deal_with_the_conciliators"]
        n228{"GER_end_the_party_rift"}
        n229["GER_expand_black_front_influence"]
        n230["GER_expand_the_kaisers_duties"]
        n231["GER_fight_trade_unions"]
        n232["GER_form_the_stasi_new"]
        n233["GER_foster_christian_democracy"]
        n234["GER_full_rehabilitation"]
        n235["GER_fully_rebuild_the_secret_police"]
        n236["GER_globalize_the_revolution"]
        n237["GER_guarantee_religious_freedom"]
        n238["GER_inspire_fear_of_the_liberals"]
        n239["GER_knock_stegerwald_down_a_peg"]
        n240["GER_land_reform"]
        n241["GER_learn_from_the_enabling_act"]
        n242["GER_legalize_the_remaining_communist_parties"]
        n243["GER_limited_reconciliation"]
        n244["GER_mandatory_membership"]
        n245["GER_manipulate_the_churches"]
        n246["GER_natural_leadership_for_the_best_men"]
        n247["GER_noble_advisors"]
        n248["GER_organize_german_labor"]
        n249["GER_peace_in_the_east"]
        n250["GER_politicize_the_trade_unions"]
        n251["GER_proper_agrarian_policy"]
        n252["GER_purge_the_military_of_reactionaries"]
        n253["GER_radicalize_german_nationalism"]
        n254["GER_radicalize_rearmament_efforts"]
        n255["GER_rebuild_the_prussian_bastion"]
        n256["GER_rebuild_the_shattered_zentrum"]
        n257["GER_rehabilitate_mueller"]
        n258["GER_restore_the_state_churches"]
        n259["GER_seize_direct_control"]
        n260["GER_sensible_fiscal_policy"]
        n261["GER_shackle_the_zentrum_faction"]
        n262["GER_strengthen_german_patriotism"]
        n263["GER_strengthen_the_responsible_elites"]
        n264["GER_strengthen_the_spd_beurocracy"]
        n265["GER_the_fight_against_german_antisemitism"]
        n266["GER_the_new_federalism"]
        n267{"GER_the_new_german_establishment"}
        n268["GER_the_socialist_traitor"]
        n269["GER_tighten_naval_intelligence"]
        n270["GER_towards_national_militarization"]
        n271["GER_towards_state_atheism"]
        n272["GER_uplift_the_antifa"]
        n273["GER_uplift_the_black_front"]
        n274["GER_uplift_the_sa"]
        n275["GER_weaken_the_presidents_power"]
        n276["GER_work_towards_fiscal_stability"]
        n277["GER_work_towards_national_demilitarization"]
    end
    subgraph tier_10["Tier 10"]
        n278["GER_a_coup_in_all_but_name"]
        n279["GER_a_new_age_of_peace"]
        n280["GER_a_powerful_state"]
        n281["GER_a_respectable_germany"]
        n282["GER_a_second_restoration"]
        n283["GER_a_time_for_protectionism"]
        n284["GER_abandon_the_post_alltogether"]
        n285["GER_alliance_with_the_junkers"]
        n286["GER_bring_about_a_new_social_order"]
        n287["GER_bring_back_einstein"]
        n288{"GER_build_a_mass_movement"}
        n289["GER_campaign_as_a_popular_front"]
        n290["GER_consolidate_socialist_reforms"]
        n291["GER_consultations_with_the_experts"]
        n292["GER_crush_bourgeoise_captialism"]
        n293["GER_divert_military_funding"]
        n294["GER_embrace_true_national_socialism"]
        n295["GER_end_conscription"]
        n296["GER_enforce_a_secularized_curriculum"]
        n297["GER_engrain_antiurbanism"]
        n298["GER_ensure_a_loyal_clergyship"]
        n299["GER_expand_recruitment"]
        n300["GER_federalism_a_hedge_against_radicalism"]
        n301["GER_fight_fascism_in_all_its_forms"]
        n302["GER_german_entry_into_the_comintern"]
        n303["GER_honor_the_legacy_of_marx"]
        n304["GER_improve_railway_economics"]
        n305["GER_increase_municipal_autonomy"]
        n306["GER_industrial_cooperation_2"]
        n307["GER_integrate_our_new_lands"]
        n308["GER_legacy_of_stinn"]
        n309["GER_legitimize_the_left"]
        n310["GER_limited_federalist_reforms"]
        n311["GER_national_economic_coordination"]
        n312["GER_peace_with_our_new_identity"]
        n313["GER_phase_out_the_standing_army"]
        n314["GER_reform_the_institutions"]
        n315["GER_revive_the_attitude_of_1914"]
        n316["GER_strike_the_baltic"]
        n317["GER_the_democratic_hegemon_of_germany"]
        n318["GER_the_fullness_of_german_conservatism"]
        n319["GER_the_national_salvation_law"]
        n320["GER_towards_a_party_state"]
        n321["GER_unite_the_party"]
        n322["GER_upkeep_german_order"]
        n323["GER_watch_the_churches"]
    end
    subgraph tier_11["Tier 11"]
        n324["GER_a_juggernaught_back_from_the_grave"]
        n325["GER_a_new_era_of_german_science"]
        n326["GER_a_patriotic_german_church"]
        n327["GER_a_true_volksgemeinschaft"]
        n328["GER_an_era_of_german_wealth"]
        n329["GER_ban_the_reactionaries"]
        n330["GER_build_germany_from_the_apartment_up"]
        n331["GER_claim_leadership_of_german_nationalism"]
        n332["GER_construct_the_karl_marx_cultural_instutute"]
        n333["GER_corporatism_with_catholic_characteristics"]
        n334["GER_demand_state_approval_for_clergy"]
        n335["GER_destroy_the_elites"]
        n336["GER_end_interanal_factionalism"]
        n337["GER_ensure_permanent_food_security"]
        n338["GER_expand_pro_state_propaganda"]
        n339["GER_form_the_sed"]
        n340["GER_foster_german_democracy"]
        n341["GER_fufill_the_legacy_of_rohm"]
        n342["GER_intertwine_the_state_and_the_church"]
        n343["GER_introduce_the_jugendweihe"]
        n344["GER_no_compromise_on_socialist_ideals"]
        n345["GER_prioritise_the_rheinland"]
        n346["GER_rehabilitate_the_red_tsar"]
        n347["GER_resource_trade_2"]
        n348["GER_restore_the_old_estates"]
        n349["GER_revolution_by_every_worker"]
        n350["GER_socialism_not_communism"]
        n351["GER_tech_sharing_2"]
        n352["GER_technocracy_with_strong_limits"]
        n353["GER_the_second_gleichschaltung"]
        n354["GER_the_spirit_of_blut_and_boden"]
        n355["GER_the_state_safe_from_within"]
        n356["GER_turn_the_opposition_into_regional_issues"]
        n357["GER_unite_against_fascism"]
        n358["GER_work_towards_a_demilitarized_europe"]
    end
    subgraph tier_12["Tier 12"]
        n359["GER_centralize_the_nation"]
        n360{"GER_declare_the_volksreich"}
        n361{"GER_end_political_parties"}
        n362["GER_ensure_the_gradual_withering_away_of_religion"]
        n363["GER_germany_glorious_as_it_once_was"]
        n364["GER_help_the_church_permeate_everyday_german_life"]
        n365["GER_the_end_of_class_warfare"]
        n366["GER_the_will_of_the_people_unopposed"]
        n367["GER_towards_mierendorffs_vision"]
        n368["GER_undermine_international_fascism"]
    end
    subgraph tier_13["Tier 13"]
        n369["GER_hail_the_new_fuhrer"]
        n370["GER_the_president_for_life"]
    end
    n46 --> n48
    n230 --> n278
    n73 --> n87
    n52 --> n62
    n52 --> n63
    n159 --> n177
    n42 --> n49
    n73 --> n88
    n87 --> n114
    n88 --> n114
    n52 --> n64
    n281 --> n324
    n231 --> n324
    n44 --> n50
    n225 --> n279
    n233 --> n279
    n287 --> n325
    n190 --> n216
    n298 --> n326
    n223 --> n280
    n254 --> n280
    n267 --> n281
    n230 --> n282
    n251 --> n283
    n290 --> n327
    n292 --> n327
    n275 --> n284
    n188 --> n217
    n201 --> n217
    n176 --> n178
    n164 --> n178
    n69 --> n89
    n67 --> n89
    n175 --> n179
    n134 --> n179
    n251 --> n285
    n135 --> n158
    n150 --> n158
    n311 --> n328
    n79 --> n90
    n192 --> n218
    n70 --> n115
    n108 --> n115
    n115 --> n134
    n130 --> n135
    n47 --> n51
    n49 --> n65
    n212 --> n219
    n109 --> n136
    n101 --> n136
    n103 --> n136
    n132 --> n136
    n75 --> n91
    n76 --> n91
    n71 --> n92
    n320 --> n329
    n250 --> n286
    n248 --> n286
    n182 --> n220
    n265 --> n287
    n157 --> n159
    n149 --> n160
    n151 --> n160
    n222 --> n288
    n47 --> n52
    n300 --> n330
    n305 --> n330
    n182 --> n221
    n242 --> n289
    n180 --> n222
    n338 --> n359
    n182 --> n223
    n174 --> n180
    n315 --> n331
    n312 --> n331
    n35 --> n42
    n77 --> n93
    n56 --> n93
    n202 --> n224
    n211 --> n224
    n215 --> n225
    n178 --> n225
    n163 --> n181
    n220 --> n290
    n114 --> n137
    n36 --> n137
    n106 --> n116
    n110 --> n117
    n111 --> n117
    n301 --> n332
    n303 --> n332
    n276 --> n291
    n95 --> n118
    n188 --> n226
    n286 --> n333
    n220 --> n292
    n169 --> n182
    n115 --> n138
    n207 --> n227
    n167 --> n183
    n169 --> n183
    n172 --> n184
    n166 --> n184
    n100 --> n119
    n104 --> n119
    n335 --> n360
    n353 --> n360
    n356 --> n360
    n323 --> n334
    n68 --> n94
    n319 --> n335
    n157 --> n161
    n277 --> n293
    n140 --> n162
    n39 --> n162
    n140 --> n163
    n140 --> n164
    n85 --> n95
    n174 --> n185
    n167 --> n185
    n221 --> n294
    n229 --> n294
    n52 --> n66
    n53 --> n66
    n277 --> n295
    n196 --> n336
    n308 --> n336
    n356 --> n361
    n335 --> n361
    n55 --> n67
    n158 --> n186
    n80 --> n96
    n189 --> n228
    n237 --> n296
    n271 --> n296
    n251 --> n297
    n257 --> n298
    n245 --> n298
    n307 --> n337
    n343 --> n362
    n334 --> n362
    n165 --> n187
    n168 --> n187
    n160 --> n188
    n78 --> n97
    n182 --> n229
    n36 --> n139
    n114 --> n139
    n318 --> n338
    n232 --> n299
    n203 --> n230
    n145 --> n165
    n85 --> n98
    n34 --> n98
    n266 --> n300
    n227 --> n301
    n164 --> n189
    n61 --> n68
    n181 --> n231
    n163 --> n190
    n72 --> n99
    n99 --> n120
    n108 --> n120
    n74 --> n100
    n320 --> n339
    n207 --> n232
    n91 --> n121
    n215 --> n233
    n178 --> n233
    n317 --> n340
    n35 --> n43
    n35 --> n44
    n290 --> n341
    n280 --> n341
    n292 --> n341
    n161 --> n234
    n177 --> n234
    n206 --> n235
    n249 --> n302
    n69 --> n101
    n83 --> n101
    n67 --> n101
    n297 --> n363
    n348 --> n363
    n354 --> n363
    n155 --> n236
    n184 --> n236
    n84 --> n102
    n162 --> n191
    n164 --> n191
    n185 --> n237
    n360 --> n369
    n47 --> n53
    n342 --> n364
    n162 --> n192
    n169 --> n192
    n164 --> n192
    n119 --> n140
    n43 --> n140
    n244 --> n303
    n227 --> n303
    n164 --> n193
    n162 --> n193
    n99 --> n122
    n121 --> n141
    n276 --> n304
    n62 --> n103
    n63 --> n103
    n266 --> n305
    n167 --> n194
    n249 --> n306
    n182 --> n238
    n74 --> n104
    n218 --> n307
    n120 --> n142
    n120 --> n143
    n122 --> n144
    n120 --> n144
    n35 --> n45
    n156 --> n166
    n286 --> n342
    n258 --> n342
    n296 --> n343
    n271 --> n343
    n119 --> n195
    n175 --> n195
    n214 --> n239
    n140 --> n167
    n41 --> n167
    n205 --> n240
    n202 --> n241
    n211 --> n241
    n267 --> n308
    n163 --> n196
    n167 --> n197
    n180 --> n242
    n242 --> n309
    n55 --> n69
    n221 --> n310
    n182 --> n243
    n59 --> n70
    n169 --> n198
    n197 --> n244
    n207 --> n244
    n200 --> n245
    n145 --> n168
    n137 --> n168
    n61 --> n71
    n114 --> n145
    n83 --> n105
    n59 --> n72
    n50 --> n73
    n260 --> n311
    n173 --> n246
    n201 --> n246
    n188 --> n246
    n177 --> n246
    n94 --> n123
    n92 --> n123
    n288 --> n344
    n177 --> n247
    n140 --> n169
    n161 --> n199
    n59 --> n74
    n58 --> n75
    n109 --> n146
    n101 --> n146
    n103 --> n146
    n132 --> n146
    n109 --> n147
    n101 --> n147
    n103 --> n147
    n132 --> n147
    n210 --> n248
    n86 --> n106
    n86 --> n107
    n90 --> n124
    n87 --> n124
    n88 --> n124
    n204 --> n249
    n262 --> n312
    n274 --> n313
    n272 --> n313
    n273 --> n313
    n58 --> n76
    n72 --> n108
    n210 --> n250
    n169 --> n200
    n162 --> n200
    n164 --> n200
    n137 --> n170
    n139 --> n171
    n135 --> n171
    n305 --> n345
    n193 --> n251
    n180 --> n252
    n125 --> n148
    n126 --> n148
    n96 --> n125
    n96 --> n126
    n192 --> n253
    n42 --> n54
    n182 --> n254
    n160 --> n201
    n173 --> n201
    n167 --> n202
    n38 --> n46
    n35 --> n46
    n128 --> n149
    n164 --> n203
    n162 --> n203
    n91 --> n127
    n156 --> n172
    n155 --> n172
    n47 --> n55
    n47 --> n56
    n167 --> n204
    n46 --> n57
    n213 --> n255
    n178 --> n256
    n95 --> n128
    n169 --> n205
    n174 --> n205
    n167 --> n205
    n77 --> n109
    n56 --> n109
    n264 --> n314
    n200 --> n257
    n314 --> n346
    n321 --> n346
    n55 --> n77
    n95 --> n129
    n129 --> n150
    n130 --> n150
    n56 --> n78
    n306 --> n347
    n98 --> n130
    n50 --> n79
    n129 --> n151
    n285 --> n348
    n212 --> n258
    n86 --> n110
    n121 --> n152
    n48 --> n80
    n57 --> n80
    n164 --> n206
    n169 --> n206
    n162 --> n206
    n252 --> n315
    n262 --> n315
    n313 --> n349
    n167 --> n207
    n54 --> n81
    n45 --> n81
    n157 --> n173
    n149 --> n173
    n56 --> n82
    n195 --> n259
    n191 --> n260
    n214 --> n261
    n42 --> n58
    n288 --> n350
    n55 --> n83
    n140 --> n174
    n36 --> n153
    n130 --> n153
    n37 --> n47
    n35 --> n47
    n180 --> n262
    n49 --> n84
    n178 --> n263
    n180 --> n264
    n218 --> n316
    n306 --> n351
    n291 --> n352
    n304 --> n352
    n133 --> n154
    n131 --> n154
    n44 --> n59
    n86 --> n111
    n72 --> n112
    n170 --> n208
    n168 --> n208
    n228 --> n317
    n333 --> n365
    n191 --> n265
    n228 --> n318
    n44 --> n60
    n169 --> n209
    n164 --> n209
    n162 --> n209
    n116 --> n155
    n117 --> n155
    n238 --> n319
    n178 --> n266
    n181 --> n267
    n60 --> n85
    n176 --> n210
    n164 --> n210
    n361 --> n370
    n58 --> n86
    n319 --> n353
    n215 --> n268
    n283 --> n354
    n299 --> n355
    n339 --> n366
    n329 --> n366
    n195 --> n269
    n63 --> n113
    n241 --> n320
    n224 --> n320
    n116 --> n156
    n117 --> n156
    n344 --> n367
    n358 --> n367
    n188 --> n270
    n201 --> n270
    n185 --> n271
    n319 --> n356
    n310 --> n356
    n167 --> n211
    n355 --> n368
    n162 --> n212
    n176 --> n212
    n164 --> n212
    n309 --> n357
    n289 --> n357
    n143 --> n175
    n144 --> n175
    n142 --> n175
    n264 --> n321
    n107 --> n131
    n263 --> n322
    n256 --> n322
    n183 --> n272
    n169 --> n273
    n183 --> n273
    n169 --> n274
    n183 --> n274
    n174 --> n213
    n163 --> n213
    n176 --> n213
    n164 --> n214
    n64 --> n132
    n105 --> n132
    n271 --> n323
    n235 --> n323
    n232 --> n323
    n213 --> n275
    n43 --> n61
    n107 --> n133
    n111 --> n133
    n176 --> n215
    n293 --> n358
    n295 --> n358
    n215 --> n276
    n180 --> n277
    n128 --> n157
    n140 --> n176
    n39 --> n176
    n87 x--x n88
    n62 x--x n63
    n64 x--x n105
    n50 x--x n59
    n65 x--x n84
    n224 x--x n241
    n137 x--x n145
    n35 x--x n40
    n139 x--x n153
    n189 x--x n214
    n232 x--x n235
    n43 x--x n44
    n191 x--x n193
    n237 x--x n271
    n369 x--x n370
    n141 x--x n152
    n308 x--x n196
    n243 x--x n253
    n72 x--x n74
    n344 x--x n350
    n252 x--x n277
    n149 x--x n157
    n56 x--x n77
    n109 x--x n78
    n317 x--x n318
    n272 x--x n273
    n272 x--x n274
    n273 x--x n274
```

# GER_expand_the_kaisers_duties_fake

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n114{"GER_a_guiding_hand_in_politics"}
        n371(("GER_expand_the_kaisers_duties_fake"))
        n165["GER_expand_the_reichsverweserschaft"]
        n145["GER_military_led_state_building"]
        n129["GER_rely_on_divine_right"]
        n85["GER_the_old_man_still_has_it"]
    end
    subgraph tier_1["Tier 1"]
        n372["GER_the_kaiser_rises_fake"]
    end
    subgraph tier_2["Tier 2"]
        n34{"GER_a_new_monarch_for_a_new_age"}
        n373["GER_cleanse_the_kaiser_wilhelm_institute"]
    end
    subgraph tier_3["Tier 3"]
        n374["GER_a_patriotic_monarchy"]
        n375["GER_bring_the_kaiserreich_back_to_the_forefront_of_development"]
        n98["GER_extol_prussian_virtue"]
        n376["GER_modernize_the_monarchy"]
        n377["GER_r56_glorious_mechanical_mechanations"]
    end
    subgraph tier_4["Tier 4"]
        n36{"GER_embrace_christian_humanism"}
        n130{"GER_restore_discipline_in_the_military"}
    end
    subgraph tier_5["Tier 5"]
        n135["GER_an_old_germany_for_a_new_age"]
        n137["GER_consolidate_the_kaiserreich"]
        n139["GER_expand_liberalization_efforts"]
        n150["GER_remove_fatherlandless_fellows_from_power"]
        n153["GER_spread_ideals_of_soldierly_conscience"]
    end
    subgraph tier_6["Tier 6"]
        n158["GER_alliance_with_the_united_evangelical_church"]
        n168["GER_militarize_socity"]
        n170["GER_power_to_the_aristocracy"]
        n171["GER_prepare_the_new_era"]
    end
    subgraph tier_7["Tier 7"]
        n186["GER_end_the_divide_between_state_and_church"]
        n187["GER_entrench_the_gilded_cage"]
        n208["GER_the_compromise_for_national_order"]
    end
    n372 --> n34
    n34 --> n374
    n135 --> n158
    n150 --> n158
    n130 --> n135
    n373 --> n375
    n372 --> n373
    n114 --> n137
    n36 --> n137
    n374 --> n36
    n376 --> n36
    n158 --> n186
    n165 --> n187
    n168 --> n187
    n36 --> n139
    n114 --> n139
    n85 --> n98
    n34 --> n98
    n145 --> n168
    n137 --> n168
    n34 --> n376
    n137 --> n170
    n139 --> n171
    n135 --> n171
    n373 --> n377
    n129 --> n150
    n130 --> n150
    n98 --> n130
    n36 --> n153
    n130 --> n153
    n170 --> n208
    n168 --> n208
    n371 --> n372
    n374 x--x n376
    n137 x--x n145
    n139 x--x n153
```

# GER_expanding_the_luftwaffe

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n7["GER_advanced_panzer_research"]
        n378["GER_construct_aircraft_carriers"]
        n379(("GER_expanding_the_luftwaffe"))
    end
    subgraph tier_1["Tier 1"]
        n380{"GER_aeronautical_research_institute"}
        n381["GER_fallschirmjager"]
        n382["GER_form_the_jagdwaffe"]
    end
    subgraph tier_2["Tier 2"]
        n383["GER_develop_the_knickebein"]
        n2["GER_dive_bombers"]
        n384["GER_experimental_rotorcrafts"]
        n385["GER_reorganize_the_luftwaffe"]
        n386["GER_tactical_bombers"]
        n387["GER_uralbomber_program"]
    end
    subgraph tier_3["Tier 3"]
        n15["GER_combined_arms"]
        n388["GER_defense_of_the_reich"]
        n389["GER_rocketry_innovations"]
        n390["GER_solve_the_logistical_bottlenecks"]
        n391["GER_torpedobomber"]
    end
    subgraph tier_4["Tier 4"]
        n392["GER_construct_the_kammhuber_line"]
        n393["GER_establish_carrier_groups"]
        n394["GER_establish_night_fighter_squadrons"]
        n395["GER_flak_towers"]
    end
    subgraph tier_5["Tier 5"]
        n396["GER_aerodynamic_research_institute"]
    end
    subgraph tier_6["Tier 6"]
        n397["GER_amerikabomber"]
    end
    n390 --> n396
    n392 --> n396
    n394 --> n396
    n395 --> n396
    n389 --> n396
    n379 --> n380
    n396 --> n397
    n7 --> n15
    n2 --> n15
    n388 --> n392
    n385 --> n388
    n383 --> n388
    n382 --> n383
    n380 --> n2
    n391 --> n393
    n378 --> n393
    n388 --> n394
    n382 --> n384
    n379 --> n381
    n388 --> n395
    n379 --> n382
    n382 --> n385
    n2 --> n389
    n386 --> n389
    n387 --> n389
    n385 --> n390
    n380 --> n386
    n383 --> n391
    n380 --> n387
    n2 x--x n386
    n2 x--x n387
    n386 x--x n387
```

# GER_kill_hitler

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n398{"GER_anti_comintern_pact"}
        n399{"GER_kill_hitler"}
        n40{"GER_remilitarize_the_rhineland"}
    end
    subgraph tier_1["Tier 1"]
        n400{"GER_political_turmoil"}
        n401["GER_rally_the_monarchists"]
    end
    subgraph tier_2["Tier 2"]
        n402["GER_contact_ludendorff"]
        n403{"GER_repeal_reichstag_fire_decree"}
        n404["GER_restore_weimar"]
        n405["GER_return_of_conservative_exiles"]
        n406["GER_support_freikorps"]
    end
    subgraph tier_3["Tier 3"]
        n407["GER_a_new_reich"]
        n408["GER_alliance_with_soviets"]
        n409["GER_establish_bundesrepublik"]
        n410["GER_world_revolution"]
    end
    subgraph tier_4["Tier 4"]
        n411["GER_collectivize_industry"]
        n412["GER_establish_bundeswehr"]
        n413["GER_post_fascism_recovery"]
        n414["GER_rehabilitate_military"]
        n415{"GER_restore_the_empire"}
    end
    subgraph tier_5["Tier 5"]
        n416{"GER_defense_and_deterence"}
        n417["GER_establish_NVA"]
        n418{"GER_establish_imperial_german_army"}
        n419["GER_european_claims"]
        n420{"GER_mon_allies_alliance"}
        n421["GER_recruit_grenztruppen"]
        n422{"GER_replace_reichsmark"}
        n423{"GER_restore_the_central_powers"}
        n424{"GER_support_landwehr"}
    end
    subgraph tier_6["Tier 6"]
        n425["GER_alliance_with_austria_hungary"]
        n426["GER_alliance_with_the_ottomans"]
        n427{"GER_anti_expansionism"}
        n428{"GER_asia_department"}
        n429["GER_asia_department_dummy"]
        n430["GER_demand_northern_schleswig_r56"]
        n431["GER_destabilize_france"]
        n432{"GER_expansionism_light"}
        n433["GER_focus_on_fascist_threat_r56"]
        n434["GER_interest_in_the_carribean"]
        n435["GER_mon_FRA_alliance"]
        n436["GER_poland_trade"]
        n437["GER_prepare_italian_coup_r56"]
        n438["GER_prioritize_civilian_industry"]
        n439["GER_prioritize_military_industry"]
        n440["GER_progress_cult"]
        n441["GER_soviet_invasion"]
        n442["GER_spread_the_revolution_r56"]
    end
    subgraph tier_7["Tier 7"]
        n443["GER_alliance_with_gustaf"]
        n444["GER_assassinate_mussolini_r56"]
        n445["GER_befriend_china"]
        n446["GER_befriend_japan"]
        n447{"GER_decrease_fascist_influence_r56"}
        n448["GER_galvanize_german_militarism"]
        n449["GER_gott_mit_uns"]
        n450{"GER_increase_influence_over_balkans_r56"}
        n451{"GER_increase_influence_over_eastern_europe_r56"}
        n452{"GER_join_allies"}
        n453{"GER_lead_communists"}
        n454{"GER_lead_democracies"}
        n455["GER_mon_anti_commie_france"]
        n456{"GER_pressure_austria_r56"}
        n457["GER_renegotiate_versailles"]
        n458["GER_restore_klein_venedig"]
        n459["GER_revive_brest_litovsk"]
        n460["GER_soviet_scientists"]
        n461["GER_sway_spain"]
    end
    subgraph tier_8["Tier 8"]
        n462["GER_ally_benelux"]
        n463["GER_ally_chiang_kai_shek"]
        n464{"GER_ally_eastern_europe"}
        n465{"GER_anti_colonialism"}
        n466["GER_claim_old_colonies_in_the_east"]
        n467["GER_colonies_for_support"]
        n468["GER_deal_with_the_devil_r56"]
        n469{"GER_dem_anschluss_prep"}
        n470["GER_help_SOV_revolutionaries_r56"]
        n471["GER_increase_influence_over_benelux_r56"]
        n472["GER_inter_communist_fighting"]
        n473["GER_japanese_naval_cooperation"]
        n474["GER_legacy_of_gluckliche_zwanziger_jahre"]
        n475["GER_negotiate_old_colonies_in_the_east"]
        n476["GER_re_establish_german_control_over_qingdao"]
        n477{"GER_request_danzig"}
        n478["GER_safeguard_neutrality"]
        n479["GER_western_science_funding"]
    end
    subgraph tier_9["Tier 9"]
        n480["GER_ally_czechoslovakia"]
        n481["GER_aus_ally"]
        n482["GER_counter_soviet_agression"]
        n483["GER_create_asian_reichskommissariat"]
        n484["GER_dem_anschluss"]
        n485["GER_dem_polish_corridor_deal"]
        n486["GER_dem_polish_corridor_trade"]
        n487["GER_end_british_imperial_hegemony_r56"]
        n488["GER_german_scientific_haven"]
        n489["GER_old_nemensis_r56"]
        n490["GER_sentinels_of_the_pacific"]
        n491["GER_south_east_asian_natural_wealth"]
        n492["GER_soviet_support"]
        n493["GER_the_source_of_fascism_r56"]
        n494["GER_western_communist"]
    end
    subgraph tier_10["Tier 10"]
        n495["GER_anti_bolshevist_bloc"]
        n496["GER_anti_soviet_friend_baltics"]
        n497{"GER_anti_soviet_friend_finland"}
        n498{"GER_anti_soviet_friend_poland"}
        n499["GER_blitzkrieg_across_the_pacific"]
        n500["GER_dem_italy_attack"]
        n501["GER_the_proud_eagle_and_the_resurgent_dragon"]
    end
    subgraph tier_11["Tier 11"]
        n502["GER_anti_soviet_war"]
        n503["GER_cooperate_with_nordics"]
        n504["GER_dem_anti_commie_bloc_hungary"]
        n505["GER_realise_belarusian_statehood"]
        n506["GER_realise_ukrainian_statehood"]
    end
    subgraph tier_12["Tier 12"]
        n507["GER_dem_italy_alliance"]
    end
    n406 --> n407
    n405 --> n407
    n423 --> n425
    n435 --> n443
    n425 --> n443
    n403 --> n408
    n423 --> n426
    n454 --> n462
    n445 --> n463
    n464 --> n480
    n454 --> n464
    n453 --> n464
    n482 --> n495
    n454 --> n495
    n454 --> n465
    n453 --> n465
    n422 --> n427
    n416 --> n427
    n482 --> n496
    n482 --> n497
    n482 --> n498
    n497 --> n502
    n498 --> n502
    n423 --> n428
    n423 --> n429
    n437 --> n444
    n469 --> n481
    n40 --> n445
    n428 --> n445
    n398 --> n446
    n428 --> n446
    n490 --> n499
    n491 --> n499
    n445 --> n466
    n408 --> n411
    n410 --> n411
    n452 --> n467
    n401 --> n402
    n478 --> n503
    n497 --> n503
    n464 --> n482
    n463 --> n483
    n475 --> n483
    n456 --> n468
    n447 --> n468
    n433 --> n447
    n412 --> n416
    n469 --> n484
    n454 --> n469
    n452 --> n469
    n495 --> n504
    n504 --> n507
    n481 --> n507
    n481 --> n500
    n484 --> n500
    n477 --> n485
    n477 --> n486
    n419 --> n430
    n420 --> n431
    n423 --> n431
    n471 --> n487
    n414 --> n417
    n404 --> n409
    n409 --> n412
    n415 --> n418
    n415 --> n419
    n422 --> n432
    n416 --> n432
    n417 --> n433
    n439 --> n448
    n474 --> n488
    n438 --> n449
    n454 --> n470
    n452 --> n470
    n442 --> n450
    n450 --> n471
    n451 --> n471
    n442 --> n451
    n453 --> n472
    n423 --> n434
    n446 --> n473
    n432 --> n452
    n442 --> n453
    n433 --> n453
    n427 --> n454
    n432 --> n454
    n457 --> n474
    n423 --> n435
    n415 --> n420
    n420 --> n455
    n431 --> n455
    n446 --> n475
    n471 --> n489
    n419 --> n436
    n399 --> n400
    n409 --> n413
    n423 --> n437
    n433 --> n456
    n418 --> n438
    n424 --> n438
    n418 --> n439
    n424 --> n439
    n421 --> n440
    n417 --> n440
    n411 --> n440
    n399 --> n401
    n445 --> n476
    n495 --> n505
    n495 --> n506
    n414 --> n421
    n410 --> n414
    n408 --> n414
    n432 --> n457
    n400 --> n403
    n413 --> n422
    n452 --> n477
    n454 --> n477
    n434 --> n458
    n415 --> n423
    n407 --> n415
    n400 --> n404
    n401 --> n405
    n436 --> n459
    n441 --> n459
    n427 --> n478
    n453 --> n478
    n473 --> n490
    n475 --> n490
    n463 --> n491
    n475 --> n491
    n419 --> n441
    n440 --> n460
    n465 --> n492
    n417 --> n442
    n401 --> n406
    n415 --> n424
    n435 --> n461
    n463 --> n501
    n483 --> n501
    n468 --> n493
    n462 --> n494
    n454 --> n479
    n452 --> n479
    n403 --> n410
    n408 x--x n410
    n462 x--x n465
    n427 x--x n432
    n502 x--x n470
    n481 x--x n484
    n445 x--x n446
    n482 x--x n492
    n468 x--x n471
    n485 x--x n486
    n431 x--x n435
    n452 x--x n454
    n452 x--x n457
    n399 x--x n40
    n454 x--x n457
    n420 x--x n423
    n400 x--x n401
    n438 x--x n439
    n403 x--x n404
```

# GER_oppose_hitler

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n508(("GER_oppose_hitler"))
        n40["GER_remilitarize_the_rhineland"]
    end
    subgraph tier_1["Tier 1"]
        n509{"GER_secure_the_new_state"}
    end
    subgraph tier_2["Tier 2"]
        n510["GER_reestablish_free_elections"]
        n511["GER_revive_the_kaiserreich"]
    end
    subgraph tier_3["Tier 3"]
        n512["GER_rebuild_the_nation"]
        n513{"GER_return_of_the_kaiser"}
        n514["GER_the_monarchy_compromise"]
    end
    subgraph tier_4["Tier 4"]
        n515["GER_a_new_and_better_germany"]
        n516{"GER_expatriate_the_communists"}
        n517["GER_fan_the_prussian_militarism"]
        n518{"GER_focus_on_the_true_enemy"}
        n519["GER_reverse_the_brain_drain"]
        n520["GER_see_to_the_eastern_front"]
        n521["GER_the_great_red_menace"]
    end
    subgraph tier_5["Tier 5"]
        n522["GER_accept_british_naval_dominance"]
        n523["GER_bulwark_against_bolshevism"]
        n524["GER_rebuild_the_high_seas_fleet"]
        n525["GER_safeguard_the_baltic"]
    end
    subgraph tier_6["Tier 6"]
        n526["GER_ally_the_shade"]
        n527["GER_central_european_alliance"]
        n528["GER_danzig_for_guarantees"]
        n529["GER_our_place_in_the_sun"]
        n530["GER_support_the_finns"]
    end
    subgraph tier_7["Tier 7"]
        n531["GER_anti_comintern_pact_unaligned"]
        n532["GER_carte_blanche_for_alsace_and_french_colonies"]
        n533["GER_danubian_membership"]
        n534["GER_low_countries_membership"]
        n535["GER_prepare_for_the_next_blockade"]
        n536["GER_pride_of_the_modern_germany"]
        n537["GER_scandinavian_membership"]
        n538["GER_shared_rd_programs"]
        n539["GER_the_central_powers"]
    end
    subgraph tier_8["Tier 8"]
        n540["GER_anti_soviet_pact_unaligned"]
        n541["GER_baltic_membership"]
        n542["GER_break_the_anglo_french_colonial_hegemony"]
        n543["GER_bypass_maginot_in_the_south"]
        n544["GER_danubian_expansion"]
        n545["GER_finnish_membership"]
        n546["GER_no_reds_in_western_europe"]
        n547["GER_polish_membership"]
        n548["GER_pool_technical_know_how"]
        n549["GER_prepare_italian_coup"]
        n550["GER_rekindle_imperial_sentiment"]
        n551["GER_the_mannheim_project"]
    end
    subgraph tier_9["Tier 9"]
        n552["GER_assassinate_mussolini"]
        n553["GER_no_balkan_communism"]
        n554["GER_schlieffen_once_more"]
        n555["GER_strike_at_the_source"]
        n556["GER_tackle_the_communist_threat"]
    end
    subgraph tier_10["Tier 10"]
        n557["GER_reinstate_imperial_possessions"]
        n558["GER_the_iberian_problem"]
    end
    n512 --> n515
    n516 --> n522
    n522 --> n526
    n530 --> n531
    n528 --> n531
    n531 --> n540
    n549 --> n552
    n537 --> n541
    n535 --> n542
    n517 --> n523
    n515 --> n523
    n532 --> n543
    n526 --> n532
    n521 --> n527
    n523 --> n527
    n533 --> n544
    n527 --> n533
    n520 --> n528
    n523 --> n528
    n513 --> n516
    n512 --> n517
    n537 --> n545
    n513 --> n518
    n527 --> n534
    n544 --> n553
    n534 --> n546
    n524 --> n529
    n537 --> n547
    n538 --> n548
    n529 --> n535
    n539 --> n549
    n529 --> n536
    n518 --> n524
    n511 --> n512
    n510 --> n512
    n509 --> n510
    n554 --> n557
    n543 --> n557
    n539 --> n550
    n511 --> n513
    n514 --> n519
    n509 --> n511
    n520 --> n525
    n527 --> n537
    n542 --> n554
    n508 --> n509
    n513 --> n520
    n519 --> n538
    n527 --> n538
    n541 --> n555
    n547 --> n555
    n545 --> n555
    n525 --> n530
    n540 --> n556
    n532 --> n556
    n529 --> n539
    n514 --> n521
    n556 --> n558
    n538 --> n551
    n537 --> n551
    n510 --> n514
    n522 x--x n524
    n516 x--x n518
    n508 x--x n40
    n510 x--x n511
```

# GER_oppose_hitler_ww

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n35["GER_die_letzte_verschwoerung"]
        n38(("GER_oppose_hitler_ww"))
        n40["GER_remilitarize_the_rhineland"]
    end
    subgraph tier_1["Tier 1"]
        n46["GER_rally_the_nation"]
        n559{"GER_tend_to_the_future_of_germany"}
    end
    subgraph tier_2["Tier 2"]
        n48["GER_GER_fate_of_nazism"]
        n560{"GER_monarchist_sentiment"}
        n57["GER_rebuild_the_nation_ww"]
        n561["GER_start_the_proletarian_revolution"]
    end
    subgraph tier_3["Tier 3"]
        n562["GER_formalize_the_intelligence_wing"]
        n563["GER_ressurect_the_red_front_fighters_league"]
        n80["GER_revitalize_the_nation"]
        n564{"GER_revive_the_kaiserreich_ww"}
        n565["GER_the_monarchy_compromise_ww"]
        n566{"GER_the_peoples_victory"}
        n567{"GER_weltpolitik"}
    end
    subgraph tier_4["Tier 4"]
        n568["GER_accept_british_naval_dominance_ww"]
        n569["GER_effective_operations"]
        n96["GER_end_the_german_brain_drain"]
        n570["GER_form_the_stasi"]
        n571["GER_legacy_of_the_spartacus_league"]
        n572["GER_military_dictatorship"]
        n573["GER_political_commissars"]
        n574["GER_proletarian_dictatorship"]
        n575["GER_re_establish_free_elections_ww"]
        n576{"GER_realpolitik"}
        n577["GER_reorganize_nationale_volksarmee"]
        n578["GER_return_of_the_kaiser_ww"]
        n579["GER_sign_the_second_treaty_of_berlin"]
        n580["GER_the_second_naval_race"]
    end
    subgraph tier_5["Tier 5"]
        n581["GER_assemble_red_orchestra"]
        n582["GER_assist_our_eastern_comrades"]
        n583{"GER_ban_political_uniforms"}
        n584["GER_carve_up_congo"]
        n585["GER_closer_sino_germanic_relations"]
        n586["GER_defense_treaty_with_the_soviet"]
        n587{"GER_demand_the_return_of_southern_jutland"}
        n588["GER_expatriate_the_communists_ww"]
        n589["GER_fan_prussian_militarism"]
        n590["GER_industrial_cooperation"]
        n591["GER_intervene_in_spain"]
        n592["GER_invite_scientists_back"]
        n593{"GER_mitteleuropa"}
        n594["GER_prepare_for_the_next_naval_blockade"]
        n125["GER_r56_pool_technical_know_how"]
        n126["GER_r56_shared_r_and_d_programs"]
        n595["GER_rapid_army_expansion"]
        n596["GER_re_ratify_the_locarno_treaty"]
        n597["GER_rebuild_the_high_seas_fleet_ww"]
        n598["GER_restore_the_brest_litovsk_borders"]
        n599["GER_reverse_the_brain_drain_ww"]
        n600{"GER_see_to_the_eastern_front_ww"}
        n601["GER_social_ownership"]
        n602["GER_state_controlled_economy"]
    end
    subgraph tier_6["Tier 6"]
        n603["GER_all_for_the_front"]
        n604{"GER_anglo_germanic_defense_pact"}
        n605{"GER_break_anglo_french_colonial_hegemony_ww"}
        n606{"GER_brothers_in_arms"}
        n607["GER_central_planning"]
        n608["GER_civil_liberties"]
        n609["GER_danzig_for_guarantees_ww"]
        n610["GER_embrace_democratic_institutions"]
        n611["GER_embrace_liberal_leanings"]
        n612["GER_franco_germanic_pact"]
        n613["GER_glorious_mechanical_machinations"]
        n614["GER_industrial_investments"]
        n615["GER_liberate_austria"]
        n616["GER_memel_ultimatum"]
        n617["GER_nationalize_industries"]
        n618["GER_offer_trade_proposal"]
        n619["GER_pool_technical_know_how_ww"]
        n620["GER_prussian_artillery"]
        n148["GER_r56_mannheim_project"]
        n621["GER_re_establish_the_landwehr"]
        n622["GER_re_form_the_freikorps"]
        n623{"GER_reject_the_locarno_treaty"}
        n624["GER_resource_trade"]
        n625["GER_restore_eastern_imperial_possessions"]
        n626["GER_safeguard_poland"]
        n627["GER_safeguard_the_baltic_ww"]
        n628["GER_send_military_aid"]
        n629["GER_shared_rd_programs_ww"]
        n630["GER_spheres_of_influence"]
        n631["GER_strive_for_conservative_values"]
        n632["GER_tech_sharing"]
        n633{"GER_the_austrian_question"}
        n634["GER_tributes_for_guarantees"]
    end
    subgraph tier_7["Tier 7"]
        n635["GER_align_czechoslovakia"]
        n636["GER_anglo_germanic_cooperation_program"]
        n637["GER_asian_allies"]
        n638["GER_backdoor_negotiations"]
        n639["GER_build_the_eastern_bulwark"]
        n640{"GER_carte_blanche_for_alsace_and_french_colonies_ww"}
        n641["GER_carve_up_czechoslovakia"]
        n642["GER_czechoslovakia"]
        n643["GER_demand_further_polish_concessions"]
        n644["GER_demand_lithuanian_integration"]
        n645["GER_expand_african_reach"]
        n646["GER_factories_for_resources"]
        n647["GER_form_agricultural_cooperatives"]
        n648["GER_glory_to_the_imperial_army"]
        n649["GER_labor_rights_and_union_stuff"]
        n650["GER_launch_sino_germanic_joint_research_program"]
        n651["GER_liberate_italy"]
        n652["GER_liberate_oppressed_people"]
        n653["GER_offer_military_production_support"]
        n654["GER_our_place_in_the_sun_ww"]
        n655{"GER_petition_for_the_return_of_old_colonies"}
        n656["GER_poland"]
        n657["GER_rekindle_imperial_sentiment_ww"]
        n658["GER_request_the_return_of_french_held_colonies"]
        n659["GER_request_the_return_of_qingdao"]
        n660["GER_schlieffen_once_more_ww"]
        n661["GER_send_volunteers"]
        n662["GER_spark_the_flame_of_revolution"]
        n663["GER_strengthen_the_welfare_state"]
        n664["GER_support_the_finns_ww"]
        n665["GER_the_german_stakhanovite_movement"]
        n666["GER_the_mannheim_project_ww"]
    end
    subgraph tier_8["Tier 8"]
        n667["GER_african_allies"]
        n668["GER_ally_white_russian_forces"]
        n669["GER_bypass_maginot_in_the_south_ww"]
        n670["GER_democratic_shield"]
        n671["GER_effectivize_the_volkswerke"]
        n672["GER_establish_a_customs_union"]
        n673["GER_establish_eastern_grand_duchies"]
        n674["GER_expand_pacific_holdings"]
        n675["GER_expand_social_welfare"]
        n676["GER_hold_joint_military_drills"]
        n677["GER_hungary"]
        n678["GER_mitteleuropa_cooperation_sphere"]
        n679["GER_protect_the_revolution"]
        n680["GER_realize_mittelafrika"]
        n681["GER_support_the_proletarian_uprising"]
        n682["GER_sway_the_balkans"]
        n683["GER_the_end_to_fascist_europe"]
        n684["GER_the_first_berlin_award"]
        n685{"GER_the_sino_germanic_pact"}
        n686["GER_unify_west_africa"]
    end
    subgraph tier_9["Tier 9"]
        n687["GER_divide_and_conquer"]
        n688["GER_establish_volkskommissariats"]
        n689["GER_establish_western_grand_duchies"]
        n690["GER_extend_mitteleuropas_bounderies"]
        n691["GER_incorporate_the_polish_rump_state"]
        n692["GER_integrated_economies"]
        n693["GER_puppet_finland"]
        n694["GER_reinstate_imperial_possessions_ww"]
        n695["GER_strengthen_the_proletarian_international"]
        n696["GER_subduing_the_baltic_states"]
        n697["GER_the_northern_shield"]
        n698["GER_the_proletarian_legion"]
        n699{"GER_the_second_berlin_award"}
        n700{"GER_trade_agreements"}
        n701["GER_womens_rights_and_equality"]
    end
    subgraph tier_10["Tier 10"]
        n702{"GER_align_italy"}
        n703{"GER_conquer_italy"}
        n704{"GER_european_confederation"}
        n705["GER_industrialize_volkskommissariats"]
        n706["GER_instill_german_discipline"]
        n707["GER_integrate_western_german_speakers"]
        n708{"GER_prepare_italian_coup_ww"}
        n709["GER_reach_out_to_scandinavia"]
        n710["GER_red_europe"]
        n711["GER_strike_eastward"]
    end
    subgraph tier_11["Tier 11"]
        n712["GER_assassinate_mussolini_ww"]
        n713["GER_bring_turkey_into_the_fold"]
        n714["GER_end_european_communism"]
        n715["GER_german_hegemony_in_the_middle_east"]
        n716["GER_integrate_subjects_economies"]
        n717["GER_proletarian_solidarity"]
        n718["GER_restore_the_holy_roman_empire"]
        n719["GER_root_out_imperialism"]
    end
    subgraph tier_12["Tier 12"]
        n720["GER_align_south_america"]
        n721["GER_hegemony_over_europe"]
        n722["GER_instigate_middle_eastern_revolutions"]
        n723["GER_integrate_volkskommissariats"]
    end
    subgraph tier_13["Tier 13"]
        n724["GER_strike_at_the_rising_sun"]
        n725["GER_wage_war_on_capitalism"]
    end
    n46 --> n48
    n567 --> n568
    n645 --> n667
    n633 --> n635
    n606 --> n635
    n700 --> n702
    n719 --> n720
    n594 --> n603
    n653 --> n668
    n652 --> n668
    n639 --> n668
    n604 --> n636
    n584 --> n604
    n605 --> n637
    n708 --> n712
    n570 --> n581
    n569 --> n581
    n571 --> n582
    n574 --> n582
    n623 --> n638
    n575 --> n583
    n597 --> n605
    n703 --> n713
    n704 --> n713
    n702 --> n713
    n708 --> n713
    n593 --> n606
    n627 --> n639
    n634 --> n639
    n609 --> n639
    n626 --> n639
    n623 --> n669
    n640 --> n669
    n604 --> n640
    n568 --> n584
    n633 --> n641
    n606 --> n641
    n602 --> n607
    n601 --> n608
    n568 --> n585
    n580 --> n585
    n699 --> n703
    n700 --> n703
    n630 --> n642
    n600 --> n609
    n579 --> n586
    n625 --> n643
    n616 --> n644
    n578 --> n587
    n572 --> n587
    n663 --> n670
    n685 --> n687
    n562 --> n569
    n647 --> n671
    n649 --> n671
    n601 --> n610
    n583 --> n611
    n711 --> n714
    n80 --> n96
    n635 --> n672
    n643 --> n673
    n644 --> n673
    n679 --> n688
    n638 --> n689
    n660 --> n689
    n669 --> n689
    n692 --> n704
    n605 --> n645
    n655 --> n674
    n647 --> n675
    n649 --> n675
    n578 --> n588
    n572 --> n588
    n672 --> n690
    n653 --> n690
    n652 --> n690
    n639 --> n690
    n632 --> n646
    n624 --> n646
    n578 --> n589
    n572 --> n589
    n617 --> n647
    n562 --> n570
    n561 --> n562
    n596 --> n612
    n703 --> n715
    n704 --> n715
    n702 --> n715
    n708 --> n715
    n592 --> n613
    n622 --> n648
    n621 --> n648
    n719 --> n721
    n653 --> n676
    n652 --> n676
    n639 --> n676
    n642 --> n677
    n656 --> n677
    n643 --> n691
    n673 --> n691
    n579 --> n590
    n585 --> n614
    n688 --> n705
    n719 --> n722
    n688 --> n706
    n705 --> n716
    n706 --> n716
    n716 --> n723
    n689 --> n707
    n694 --> n707
    n672 --> n692
    n678 --> n692
    n571 --> n591
    n574 --> n591
    n578 --> n592
    n617 --> n649
    n614 --> n650
    n566 --> n571
    n601 --> n615
    n602 --> n615
    n615 --> n651
    n627 --> n652
    n634 --> n652
    n609 --> n652
    n626 --> n652
    n598 --> n616
    n564 --> n572
    n576 --> n593
    n641 --> n678
    n635 --> n678
    n559 --> n560
    n601 --> n617
    n602 --> n617
    n627 --> n653
    n634 --> n653
    n609 --> n653
    n626 --> n653
    n596 --> n618
    n605 --> n654
    n604 --> n655
    n630 --> n656
    n563 --> n573
    n599 --> n619
    n572 --> n594
    n699 --> n708
    n566 --> n574
    n710 --> n717
    n608 --> n679
    n610 --> n679
    n662 --> n679
    n592 --> n620
    n594 --> n620
    n664 --> n693
    n673 --> n693
    n125 --> n148
    n126 --> n148
    n96 --> n125
    n96 --> n126
    n38 --> n46
    n35 --> n46
    n577 --> n595
    n573 --> n595
    n565 --> n575
    n589 --> n621
    n589 --> n622
    n575 --> n596
    n690 --> n709
    n645 --> n680
    n565 --> n576
    n564 --> n576
    n580 --> n597
    n46 --> n57
    n698 --> n710
    n695 --> n710
    n638 --> n694
    n660 --> n694
    n669 --> n694
    n576 --> n623
    n587 --> n623
    n606 --> n657
    n563 --> n577
    n612 --> n658
    n614 --> n659
    n628 --> n659
    n590 --> n624
    n561 --> n563
    n598 --> n625
    n576 --> n598
    n703 --> n718
    n708 --> n718
    n564 --> n578
    n575 --> n599
    n48 --> n80
    n57 --> n80
    n560 --> n564
    n683 --> n719
    n710 --> n719
    n600 --> n626
    n600 --> n627
    n623 --> n660
    n576 --> n600
    n585 --> n628
    n628 --> n661
    n599 --> n629
    n566 --> n579
    n571 --> n601
    n615 --> n662
    n602 --> n630
    n586 --> n630
    n559 --> n561
    n574 --> n602
    n681 --> n695
    n631 --> n663
    n611 --> n663
    n722 --> n724
    n696 --> n711
    n676 --> n711
    n583 --> n631
    n673 --> n696
    n627 --> n664
    n634 --> n664
    n616 --> n664
    n662 --> n681
    n635 --> n682
    n590 --> n632
    n38 --> n559
    n593 --> n633
    n651 --> n683
    n641 --> n684
    n607 --> n665
    n629 --> n666
    n619 --> n666
    n560 --> n565
    n677 --> n697
    n561 --> n566
    n681 --> n698
    n679 --> n698
    n684 --> n699
    n567 --> n580
    n659 --> n685
    n678 --> n700
    n600 --> n634
    n655 --> n686
    n720 --> n725
    n560 --> n567
    n675 --> n701
    n671 --> n701
    n568 x--x n580
    n635 x--x n641
    n702 x--x n703
    n702 x--x n708
    n638 x--x n669
    n638 x--x n660
    n713 x--x n715
    n606 x--x n633
    n669 x--x n660
    n640 x--x n623
    n703 x--x n708
    n609 x--x n626
    n687 x--x n674
    n687 x--x n654
    n611 x--x n631
    n674 x--x n654
    n571 x--x n574
    n572 x--x n578
    n560 x--x n561
    n38 x--x n40
    n598 x--x n600
    n564 x--x n565
    n627 x--x n634
```

# GER_pass_the_beck_constiution_copy

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n163["GER_dstp_in_coalition"]
        n164{"GER_dvu_in_coalition"}
        n232["GER_form_the_stasi_new"]
        n140["GER_hold_new_elections"]
        n343["GER_introduce_the_jugendweihe"]
        n243["GER_limited_reconciliation"]
        n169["GER_nraf_in_coalition"]
        n39(("GER_pass_the_beck_constiution_copy"))
        n174["GER_spd_in_coalition"]
        n271["GER_towards_state_atheism"]
    end
    subgraph tier_1["Tier 1"]
        n162{"GER_dnvp_in_coalition"}
        n176["GER_zentrum_in_coalition"]
    end
    subgraph tier_2["Tier 2"]
        n178["GER_adenauers_chance"]
        n191["GER_goerdelers_new_party"]
        n192{"GER_highten_nationalist_rethoric"}
        n193["GER_hugenburgs_legacy"]
        n200["GER_positive_christianty"]
        n203["GER_readdress_the_kaiserfrage"]
        n206{"GER_revive_gestapo_remnants"}
        n209["GER_the_legacy_of_the_sozialistengesetze"]
        n210["GER_the_party_under_stegerwald"]
        n212["GER_undo_the_secularization_of_germany"]
        n213["GER_utilize_pro_democratic_propaganda"]
        n215["GER_wirths_new_zentrum"]
    end
    subgraph tier_3["Tier 3"]
        n218["GER_an_eye_towards_the_east"]
        n219["GER_apply_the_reichskonkordat_to_the_republic"]
        n225["GER_combat_the_reactionary"]
        n230["GER_expand_the_kaisers_duties"]
        n233["GER_foster_christian_democracy"]
        n235["GER_fully_rebuild_the_secret_police"]
        n245["GER_manipulate_the_churches"]
        n248["GER_organize_german_labor"]
        n250["GER_politicize_the_trade_unions"]
        n251["GER_proper_agrarian_policy"]
        n253["GER_radicalize_german_nationalism"]
        n255["GER_rebuild_the_prussian_bastion"]
        n256["GER_rebuild_the_shattered_zentrum"]
        n257["GER_rehabilitate_mueller"]
        n258["GER_restore_the_state_churches"]
        n260["GER_sensible_fiscal_policy"]
        n263["GER_strengthen_the_responsible_elites"]
        n265["GER_the_fight_against_german_antisemitism"]
        n266["GER_the_new_federalism"]
        n268["GER_the_socialist_traitor"]
        n275["GER_weaken_the_presidents_power"]
        n276["GER_work_towards_fiscal_stability"]
    end
    subgraph tier_4["Tier 4"]
        n278["GER_a_coup_in_all_but_name"]
        n279["GER_a_new_age_of_peace"]
        n282["GER_a_second_restoration"]
        n283["GER_a_time_for_protectionism"]
        n284["GER_abandon_the_post_alltogether"]
        n285["GER_alliance_with_the_junkers"]
        n286["GER_bring_about_a_new_social_order"]
        n287["GER_bring_back_einstein"]
        n291["GER_consultations_with_the_experts"]
        n297["GER_engrain_antiurbanism"]
        n298["GER_ensure_a_loyal_clergyship"]
        n300["GER_federalism_a_hedge_against_radicalism"]
        n304["GER_improve_railway_economics"]
        n305["GER_increase_municipal_autonomy"]
        n307["GER_integrate_our_new_lands"]
        n311["GER_national_economic_coordination"]
        n316["GER_strike_the_baltic"]
        n322["GER_upkeep_german_order"]
        n323["GER_watch_the_churches"]
    end
    subgraph tier_5["Tier 5"]
        n325["GER_a_new_era_of_german_science"]
        n326["GER_a_patriotic_german_church"]
        n328["GER_an_era_of_german_wealth"]
        n330["GER_build_germany_from_the_apartment_up"]
        n333["GER_corporatism_with_catholic_characteristics"]
        n334["GER_demand_state_approval_for_clergy"]
        n337["GER_ensure_permanent_food_security"]
        n342["GER_intertwine_the_state_and_the_church"]
        n345["GER_prioritise_the_rheinland"]
        n348["GER_restore_the_old_estates"]
        n352["GER_technocracy_with_strong_limits"]
        n354["GER_the_spirit_of_blut_and_boden"]
    end
    subgraph tier_6["Tier 6"]
        n362["GER_ensure_the_gradual_withering_away_of_religion"]
        n363["GER_germany_glorious_as_it_once_was"]
        n364["GER_help_the_church_permeate_everyday_german_life"]
        n365["GER_the_end_of_class_warfare"]
    end
    n230 --> n278
    n225 --> n279
    n233 --> n279
    n287 --> n325
    n298 --> n326
    n230 --> n282
    n251 --> n283
    n275 --> n284
    n176 --> n178
    n164 --> n178
    n251 --> n285
    n311 --> n328
    n192 --> n218
    n212 --> n219
    n250 --> n286
    n248 --> n286
    n265 --> n287
    n300 --> n330
    n305 --> n330
    n215 --> n225
    n178 --> n225
    n276 --> n291
    n286 --> n333
    n323 --> n334
    n140 --> n162
    n39 --> n162
    n251 --> n297
    n257 --> n298
    n245 --> n298
    n307 --> n337
    n343 --> n362
    n334 --> n362
    n203 --> n230
    n266 --> n300
    n215 --> n233
    n178 --> n233
    n206 --> n235
    n297 --> n363
    n348 --> n363
    n354 --> n363
    n162 --> n191
    n164 --> n191
    n342 --> n364
    n162 --> n192
    n169 --> n192
    n164 --> n192
    n164 --> n193
    n162 --> n193
    n276 --> n304
    n266 --> n305
    n218 --> n307
    n286 --> n342
    n258 --> n342
    n200 --> n245
    n260 --> n311
    n210 --> n248
    n210 --> n250
    n169 --> n200
    n162 --> n200
    n164 --> n200
    n305 --> n345
    n193 --> n251
    n192 --> n253
    n164 --> n203
    n162 --> n203
    n213 --> n255
    n178 --> n256
    n200 --> n257
    n285 --> n348
    n212 --> n258
    n164 --> n206
    n169 --> n206
    n162 --> n206
    n191 --> n260
    n178 --> n263
    n218 --> n316
    n291 --> n352
    n304 --> n352
    n333 --> n365
    n191 --> n265
    n169 --> n209
    n164 --> n209
    n162 --> n209
    n178 --> n266
    n176 --> n210
    n164 --> n210
    n215 --> n268
    n283 --> n354
    n162 --> n212
    n176 --> n212
    n164 --> n212
    n263 --> n322
    n256 --> n322
    n174 --> n213
    n163 --> n213
    n176 --> n213
    n271 --> n323
    n235 --> n323
    n232 --> n323
    n213 --> n275
    n176 --> n215
    n215 --> n276
    n140 --> n176
    n39 --> n176
    n232 x--x n235
    n191 x--x n193
    n243 x--x n253
```

# GER_prioritize_economic_growth

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n726["GER_autarky_efforts"]
        n727(("GER_prioritize_economic_growth"))
        n728["GER_the_four_year_plan"]
    end
    subgraph tier_1["Tier 1"]
        n729["GER_construct_the_reichsautobahn"]
        n730["GER_currency_reforms"]
        n731["GER_rally_the_technocrats"]
    end
    subgraph tier_2["Tier 2"]
        n732["GER_build_defense_industry_r56"]
        n733["GER_build_the_rur_dam"]
        n734["GER_housing_developments"]
        n735["GER_kdf_wagen_factories"]
        n736["GER_lower_taxes"]
        n737["GER_tie_the_aristocracy_into_the_nsdap"]
        n738["GER_trade_deal_with_sweden"]
    end
    subgraph tier_3["Tier 3"]
        n739{"GER_abolish_price_controls"}
        n740["GER_develop_heraeus_facilities"]
        n741["GER_expand_the_reichsautobahn_east"]
        n742["GER_expand_the_reichsautobahn_south"]
        n743{"GER_industrial_expansion"}
        n744["GER_stabilize_the_heavy_industry"]
        n745["GER_war_production_r56"]
        n746{"GER_workers_rights"}
    end
    subgraph tier_4["Tier 4"]
        n747["GER_agricultural_reforms"]
        n748["GER_exploit_trade_dependence"]
        n749["GER_invest_in_vereinigte_stahlwerke"]
        n750{"GER_liberalize_the_economy"}
        n751{"GER_limited_social_reform"}
        n752["GER_secure_a_full_economic_recovery"]
        n753{"GER_towards_a_workers_democracy"}
        n754["GER_war_fueled_economy_building"]
    end
    subgraph tier_5["Tier 5"]
        n755["GER_a_planned_economy"]
        n756["GER_maintain_state_influence_on_the_economy"]
        n757["GER_move_towards_full_deregulation"]
        n758["GER_support_the_families"]
        n759["GER_support_the_industries"]
        n760["GER_support_the_workers"]
        n761["GER_urbanization"]
        n762["GER_wirtschaftswunder"]
    end
    subgraph tier_6["Tier 6"]
        n763["GER_build_defense_industry"]
        n764["GER_enact_drastic_tax_cuts"]
        n765{"GER_fight_employment_discrimination"}
        n766["GER_help_the_worker_through_his_company"]
        n767["GER_mass_production"]
        n768{"GER_set_prices_in_stone"}
        n769["GER_state_economy_simbiosis"]
        n770{"GER_strengthen_the_bedrock_of_the_family"}
    end
    subgraph tier_7["Tier 7"]
        n771["GER_achieve_secure_long_term_economic_growth"]
        n772["GER_become_the_model_social_market_economy"]
        n773["GER_socialism_with_german_characteristics"]
        n774["GER_war_production"]
    end
    n753 --> n755
    n736 --> n739
    n766 --> n771
    n769 --> n771
    n764 --> n771
    n743 --> n747
    n746 --> n747
    n770 --> n772
    n765 --> n772
    n762 --> n763
    n730 --> n732
    n729 --> n733
    n730 --> n733
    n727 --> n729
    n728 --> n729
    n727 --> n730
    n735 --> n740
    n757 --> n764
    n735 --> n741
    n735 --> n742
    n739 --> n748
    n760 --> n765
    n759 --> n766
    n730 --> n734
    n734 --> n743
    n736 --> n743
    n743 --> n749
    n739 --> n749
    n729 --> n735
    n739 --> n750
    n743 --> n750
    n746 --> n751
    n743 --> n751
    n730 --> n736
    n750 --> n756
    n762 --> n767
    n750 --> n757
    n727 --> n731
    n744 --> n752
    n755 --> n768
    n765 --> n773
    n768 --> n773
    n732 --> n744
    n737 --> n744
    n756 --> n769
    n758 --> n770
    n751 --> n758
    n751 --> n759
    n751 --> n760
    n753 --> n760
    n730 --> n737
    n746 --> n753
    n729 --> n738
    n726 --> n738
    n747 --> n761
    n745 --> n754
    n744 --> n754
    n767 --> n774
    n763 --> n774
    n732 --> n745
    n749 --> n762
    n747 --> n762
    n734 --> n746
    n755 x--x n760
    n772 x--x n773
    n750 x--x n751
    n750 x--x n753
    n751 x--x n753
    n756 x--x n757
    n727 x--x n728
    n758 x--x n759
    n758 x--x n760
    n759 x--x n760
```

# GER_remilitarize_the_rhineland

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n428{"GER_asia_department"}
        n35["GER_die_letzte_verschwoerung"]
        n399["GER_kill_hitler"]
        n508["GER_oppose_hitler"]
        n38["GER_oppose_hitler_ww"]
        n40{"GER_remilitarize_the_rhineland"}
    end
    subgraph tier_1["Tier 1"]
        n398{"GER_anti_comintern_pact"}
        n445["GER_befriend_china"]
        n775{"GER_bribe_senior_officers"}
        n776{"GER_fuhrerprinzip"}
        n37["GER_heed_von_neuraths_concerns"]
        n777["GER_legion_condor"]
        n778{"GER_reorganize_the_wehrmacht"}
    end
    subgraph tier_2["Tier 2"]
        n463["GER_ally_chiang_kai_shek"]
        n779{"GER_anschluss"}
        n780["GER_anti_soviet_pact"]
        n781["GER_army_indoctrination"]
        n782["GER_ascension_of_goebbels"]
        n783["GER_ascension_of_goring"]
        n784{"GER_ascension_of_himmler"}
        n785["GER_ascension_of_speer"]
        n786["GER_ascension_of_todt"]
        n787["GER_autonomy_in_the_kriegsschulen"]
        n446["GER_befriend_japan"]
        n466["GER_claim_old_colonies_in_the_east"]
        n788["GER_demonstration_of_military_achievements"]
        n789["GER_expand_ss_recruitment"]
        n790["GER_molotov_ribbentrop_pact"]
        n791["GER_party_chancellor_bormann"]
        n792["GER_party_chancellor_hess"]
        n476["GER_re_establish_german_control_over_qingdao"]
        n47{"GER_step_back_into_the_international_community"}
        n793["GER_uplift_the_rosenberg_office"]
        n794["GER_war_preparations"]
        n795["GER_war_with_the_ussr"]
    end
    subgraph tier_3["Tier 3"]
        n796["GER_an_invincible_army"]
        n51["GER_an_outstreched_arm_towards_the_east"]
        n797{"GER_befriend_czechoslovakia"}
        n798["GER_befriend_turkey"]
        n52{"GER_build_a_pakt_around_berlin"}
        n799["GER_demand_slovenia"]
        n800["GER_demand_sudetenland"]
        n801{"GER_employ_philipp_holzmann"}
        n802["GER_expand_gestapo"]
        n803["GER_expand_ss_security_duties"]
        n804["GER_expand_the_truppenschulen"]
        n805{"GER_form_organization_todt"}
        n53["GER_heavy_handed_foreign_policy"]
        n806["GER_innovative_warfare"]
        n473["GER_japanese_naval_cooperation"]
        n807["GER_ministry_of_public_enlightenment"]
        n475["GER_negotiate_old_colonies_in_the_east"]
        n808["GER_optimize_reich_labour_service"]
        n809["GER_prepare_for_the_next_blockade_ww"]
        n810{"GER_prioritize_the_four_year_plan"}
        n55{"GER_reaffirm_territorial_claims"}
        n56{"GER_reapproach_the_west"}
        n811{"GER_reassert_eastern_claims"}
        n812["GER_reorganize_secret_services"]
        n813["GER_resolve_the_balkan_flank"]
        n814["GER_strafbataillon"]
        n815["GER_support_a_coup_in_liechtenstein"]
        n816["GER_support_finland"]
        n817["GER_the_final_blow_to_communism"]
        n818["GER_the_triumphant_will"]
        n819{"GER_treaty_with_the_ussr"}
    end
    subgraph tier_4["Tier 4"]
        n62["GER_a_europe_around_the_reich"]
        n63["GER_a_europe_of_the_fatherlands"]
        n64["GER_a_human_face_for_europe"]
        n820["GER_absorb_the_abwehr"]
        n821["GER_alliance_with_the_ussr"]
        n822["GER_autonomous_organization_todt"]
        n483["GER_create_asian_reichskommissariat"]
        n823{"GER_danzig_or_war"}
        n66["GER_encircle_the_entente_powers"]
        n67["GER_end_the_austria_debate"]
        n824["GER_expand_claims_in_baltic"]
        n825["GER_first_ljubljana_award"]
        n826["GER_first_vienna_award"]
        n827["GER_fund_the_film_department"]
        n828["GER_glorify_party_rallies"]
        n829{"GER_influence_the_baltics"}
        n830["GER_integrate_czechoslovakia"]
        n69["GER_liberation_for_the_sudetendeutsche"]
        n831["GER_plenipotentiary_of_armaments"]
        n832["GER_plenipotentiary_of_the_four_year_plan"]
        n833["GER_rally_the_industrialists"]
        n77{"GER_rekindle_the_franco_german_rivalry"}
        n78["GER_renegotiate_versailles_new"]
        n82["GER_secure_western_science_funding"]
        n490["GER_sentinels_of_the_pacific"]
        n83{"GER_solve_the_danzig_issue"}
        n491["GER_south_east_asian_natural_wealth"]
        n834["GER_strengthen_the_waffen_ss"]
        n835["GER_subversive_infiltrators"]
        n836["GER_the_supreme_leader"]
    end
    subgraph tier_5["Tier 5"]
        n89["GER_align_the_balkans"]
        n499["GER_blitzkrieg_across_the_pacific"]
        n93["GER_clear_the_facist_lair"]
        n97["GER_establish_the_european_coal_and_steel_community"]
        n837{"GER_fate_of_czechoslovakia"}
        n838{"GER_fate_of_yugoslavia"}
        n101["GER_germans_everywhere_united"]
        n839{"GER_hegemony_of_the_ss"}
        n103["GER_increase_factional_defenses"]
        n840{"GER_integration_of_puppet_economies"}
        n105["GER_move_to_restore_brest_litovsk"]
        n841{"GER_propaganda_master"}
        n842["GER_puppet_turkey"]
        n109["GER_reestablish_colonial_claims"]
        n501["GER_the_proud_eagle_and_the_resurgent_dragon"]
        n843{"GER_total_control_over_domestic_affairs"}
        n113["GER_towards_a_european_research_sphere"]
        n844["GER_utilize_the_nordliche_gesellschaft"]
        n845{"GER_wunderwaffe"}
    end
    subgraph tier_6["Tier 6"]
        n846["GER_a_strong_successor"]
        n847{"GER_befriend_poland"}
        n848["GER_influence_the_middle_east"]
        n849["GER_integrate_czech_manufacturers"]
        n850["GER_loyalty_to_the_fuhrer"]
        n851["GER_second_ljubljana_award"]
        n852{"GER_second_vienna_award"}
        n132["GER_vanquish_the_eastern_threat"]
        n853["GER_war_with_greece"]
    end
    subgraph tier_7["Tier 7"]
        n136["GER_approach_the_anglosphere"]
        n854{"GER_around_maginot"}
        n855["GER_danzig_for_slovakia"]
        n856["GER_fate_of_greece"]
        n857{"GER_form_rome_berlin_axis"}
        n858{"GER_influence_the_benelux"}
        n146["GER_open_the_asia_department"]
        n147["GER_open_up_a_latin_connection"]
        n859["GER_operation_weserubung"]
        n860["GER_subjugate_romanian_economy"]
    end
    subgraph tier_8["Tier 8"]
        n861["GER_demands_to_sweden"]
        n862{"GER_invade_italy"}
        n863["GER_secure_finland"]
        n864{"GER_war_with_france"}
    end
    subgraph tier_9["Tier 9"]
        n865{"GER_alliance_with_spain"}
        n866{"GER_operation_felix"}
        n867["GER_operation_sea_lion"]
        n868["GER_operation_tannenbaum"]
        n869["GER_reclaim_former_african_colonies"]
        n870["GER_reintegrate_luxemburg_and_alsace_lorraine"]
        n871["GER_the_swiss_gold"]
    end
    subgraph tier_10["Tier 10"]
        n872["GER_alliance_with_portugal"]
        n873["GER_crossing_the_atlantic"]
        n874["GER_mittelafrika"]
        n875["GER_operation_green"]
        n876["GER_operation_isabella"]
    end
    subgraph tier_11["Tier 11"]
        n877["GER_challenge_the_monroe_doctrine"]
        n878["GER_operation_bolivar"]
        n879["GER_shatter_usas_hegemony"]
    end
    subgraph tier_12["Tier 12"]
        n880["GER_establish_protectorates_in_america"]
    end
    n52 --> n62
    n52 --> n63
    n52 --> n64
    n839 --> n846
    n845 --> n846
    n840 --> n846
    n841 --> n846
    n843 --> n846
    n802 --> n820
    n69 --> n89
    n67 --> n89
    n865 --> n872
    n866 --> n872
    n857 --> n865
    n862 --> n865
    n819 --> n821
    n445 --> n463
    n788 --> n796
    n47 --> n51
    n778 --> n779
    n40 --> n398
    n398 --> n780
    n109 --> n136
    n101 --> n136
    n103 --> n136
    n132 --> n136
    n775 --> n781
    n847 --> n854
    n823 --> n854
    n776 --> n782
    n776 --> n783
    n776 --> n784
    n776 --> n785
    n776 --> n786
    n805 --> n822
    n775 --> n787
    n40 --> n445
    n428 --> n445
    n779 --> n797
    n398 --> n446
    n428 --> n446
    n837 --> n847
    n797 --> n847
    n795 --> n798
    n490 --> n499
    n491 --> n499
    n40 --> n775
    n47 --> n52
    n873 --> n877
    n445 --> n466
    n77 --> n93
    n56 --> n93
    n463 --> n483
    n475 --> n483
    n867 --> n873
    n847 --> n855
    n811 --> n823
    n779 --> n799
    n779 --> n800
    n859 --> n861
    n37 --> n788
    n778 --> n788
    n785 --> n801
    n52 --> n66
    n53 --> n66
    n55 --> n67
    n877 --> n880
    n879 --> n880
    n78 --> n97
    n811 --> n824
    n784 --> n802
    n37 --> n789
    n778 --> n789
    n784 --> n803
    n787 --> n804
    n826 --> n837
    n851 --> n856
    n825 --> n838
    n799 --> n825
    n813 --> n825
    n800 --> n826
    n786 --> n805
    n837 --> n857
    n852 --> n857
    n40 --> n776
    n807 --> n827
    n69 --> n101
    n83 --> n101
    n67 --> n101
    n808 --> n828
    n791 --> n828
    n47 --> n53
    n40 --> n37
    n820 --> n839
    n834 --> n839
    n62 --> n103
    n63 --> n103
    n811 --> n829
    n847 --> n858
    n823 --> n858
    n842 --> n848
    n798 --> n848
    n781 --> n806
    n787 --> n806
    n830 --> n849
    n837 --> n849
    n797 --> n830
    n832 --> n840
    n854 --> n862
    n858 --> n862
    n446 --> n473
    n40 --> n777
    n55 --> n69
    n839 --> n850
    n845 --> n850
    n840 --> n850
    n841 --> n850
    n843 --> n850
    n782 --> n807
    n869 --> n874
    n778 --> n790
    n83 --> n105
    n446 --> n475
    n109 --> n146
    n101 --> n146
    n103 --> n146
    n132 --> n146
    n109 --> n147
    n101 --> n147
    n103 --> n147
    n132 --> n147
    n873 --> n878
    n857 --> n866
    n862 --> n866
    n867 --> n875
    n866 --> n876
    n865 --> n876
    n864 --> n867
    n864 --> n868
    n823 --> n859
    n847 --> n859
    n792 --> n808
    n791 --> n808
    n776 --> n791
    n776 --> n792
    n801 --> n831
    n810 --> n832
    n794 --> n809
    n783 --> n810
    n827 --> n841
    n821 --> n842
    n808 --> n833
    n792 --> n833
    n445 --> n476
    n47 --> n55
    n47 --> n56
    n779 --> n811
    n862 --> n869
    n864 --> n869
    n77 --> n109
    n56 --> n109
    n864 --> n870
    n55 --> n77
    n56 --> n78
    n794 --> n812
    n40 --> n778
    n779 --> n813
    n838 --> n851
    n837 --> n852
    n797 --> n852
    n859 --> n863
    n844 --> n863
    n56 --> n82
    n473 --> n490
    n475 --> n490
    n873 --> n879
    n55 --> n83
    n463 --> n491
    n475 --> n491
    n37 --> n47
    n35 --> n47
    n781 --> n814
    n803 --> n834
    n847 --> n860
    n823 --> n860
    n812 --> n835
    n779 --> n815
    n780 --> n816
    n795 --> n817
    n463 --> n501
    n483 --> n501
    n796 --> n836
    n864 --> n871
    n779 --> n818
    n828 --> n843
    n833 --> n843
    n63 --> n113
    n790 --> n819
    n37 --> n793
    n778 --> n793
    n829 --> n844
    n64 --> n132
    n105 --> n132
    n37 --> n794
    n854 --> n864
    n859 --> n864
    n838 --> n853
    n398 --> n795
    n822 --> n845
    n831 --> n845
    n62 x--x n63
    n64 x--x n105
    n846 x--x n850
    n872 x--x n876
    n865 x--x n866
    n821 x--x n795
    n780 x--x n790
    n781 x--x n787
    n854 x--x n858
    n822 x--x n831
    n822 x--x n832
    n445 x--x n446
    n797 x--x n800
    n847 x--x n823
    n799 x--x n813
    n35 x--x n40
    n824 x--x n829
    n802 x--x n803
    n857 x--x n862
    n37 x--x n778
    n399 x--x n40
    n868 x--x n871
    n859 x--x n844
    n508 x--x n40
    n38 x--x n40
    n791 x--x n792
    n831 x--x n832
    n56 x--x n77
    n109 x--x n78
    n851 x--x n853
```

# GER_shake_off_the_fascist_yoke_dummy

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n235["GER_fully_rebuild_the_secret_police"]
        n140["GER_hold_new_elections"]
        n169{"GER_nraf_in_coalition"}
        n41(("GER_shake_off_the_fascist_yoke_dummy"))
        n174["GER_spd_in_coalition"]
    end
    subgraph tier_1["Tier 1"]
        n167["GER_kpd_in_coalition"]
    end
    subgraph tier_2["Tier 2"]
        n183{"GER_deal_with_the_officier_corps"}
        n185{"GER_embrace_secularism"}
        n194["GER_industrial_collectivization"]
        n197["GER_legalize_the_kjvd"]
        n202{"GER_radicalize_the_workers"}
        n204["GER_reapproachment_with_moscow"]
        n205["GER_redistribute_wealth"]
        n207{"GER_revolution_in_german_culture"}
        n211{"GER_undermine_german_democracy"}
    end
    subgraph tier_3["Tier 3"]
        n224["GER_collapse_our_institutions"]
        n227["GER_deal_with_the_conciliators"]
        n232["GER_form_the_stasi_new"]
        n237["GER_guarantee_religious_freedom"]
        n240["GER_land_reform"]
        n241["GER_learn_from_the_enabling_act"]
        n244["GER_mandatory_membership"]
        n249["GER_peace_in_the_east"]
        n271["GER_towards_state_atheism"]
        n272["GER_uplift_the_antifa"]
        n273["GER_uplift_the_black_front"]
        n274["GER_uplift_the_sa"]
    end
    subgraph tier_4["Tier 4"]
        n296["GER_enforce_a_secularized_curriculum"]
        n299["GER_expand_recruitment"]
        n301["GER_fight_fascism_in_all_its_forms"]
        n302["GER_german_entry_into_the_comintern"]
        n303["GER_honor_the_legacy_of_marx"]
        n306["GER_industrial_cooperation_2"]
        n313["GER_phase_out_the_standing_army"]
        n320["GER_towards_a_party_state"]
        n323["GER_watch_the_churches"]
    end
    subgraph tier_5["Tier 5"]
        n329["GER_ban_the_reactionaries"]
        n332["GER_construct_the_karl_marx_cultural_instutute"]
        n334["GER_demand_state_approval_for_clergy"]
        n339["GER_form_the_sed"]
        n343["GER_introduce_the_jugendweihe"]
        n347["GER_resource_trade_2"]
        n349["GER_revolution_by_every_worker"]
        n351["GER_tech_sharing_2"]
        n355["GER_the_state_safe_from_within"]
    end
    subgraph tier_6["Tier 6"]
        n362["GER_ensure_the_gradual_withering_away_of_religion"]
        n366["GER_the_will_of_the_people_unopposed"]
        n368["GER_undermine_international_fascism"]
    end
    n320 --> n329
    n202 --> n224
    n211 --> n224
    n301 --> n332
    n303 --> n332
    n207 --> n227
    n167 --> n183
    n169 --> n183
    n323 --> n334
    n174 --> n185
    n167 --> n185
    n237 --> n296
    n271 --> n296
    n343 --> n362
    n334 --> n362
    n232 --> n299
    n227 --> n301
    n320 --> n339
    n207 --> n232
    n249 --> n302
    n185 --> n237
    n244 --> n303
    n227 --> n303
    n167 --> n194
    n249 --> n306
    n296 --> n343
    n271 --> n343
    n140 --> n167
    n41 --> n167
    n205 --> n240
    n202 --> n241
    n211 --> n241
    n167 --> n197
    n197 --> n244
    n207 --> n244
    n204 --> n249
    n274 --> n313
    n272 --> n313
    n273 --> n313
    n167 --> n202
    n167 --> n204
    n169 --> n205
    n174 --> n205
    n167 --> n205
    n306 --> n347
    n313 --> n349
    n167 --> n207
    n306 --> n351
    n299 --> n355
    n339 --> n366
    n329 --> n366
    n241 --> n320
    n224 --> n320
    n185 --> n271
    n167 --> n211
    n355 --> n368
    n183 --> n272
    n169 --> n273
    n183 --> n273
    n169 --> n274
    n183 --> n274
    n271 --> n323
    n235 --> n323
    n232 --> n323
    n224 x--x n241
    n232 x--x n235
    n237 x--x n271
    n272 x--x n273
    n272 x--x n274
    n273 x--x n274
```

# GER_strengthen_the_kriegsmarine

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n881(("GER_strengthen_the_kriegsmarine"))
        n391["GER_torpedobomber"]
    end
    subgraph tier_1["Tier 1"]
        n882["GER_plan_z"]
        n883["GER_re_establish_the_seekriegsleitung"]
        n884["GER_trade_interdiction"]
    end
    subgraph tier_2["Tier 2"]
        n885["GER_atlantic_naval_bases"]
        n886{"GER_cruiser_warfare"}
        n887["GER_expand_kriegsmarinewerft"]
        n888["GER_marinestosstrupp"]
        n889{"GER_wolfpack_tactics"}
    end
    subgraph tier_3["Tier 3"]
        n890["GER_atlantic_naval_dominance"]
        n378["GER_construct_aircraft_carriers"]
        n891["GER_grosskampfschiff_construction"]
        n892["GER_high_seas_fleet"]
        n893["GER_panzerschiff_raiders"]
        n894["GER_u_boat_efforts"]
    end
    subgraph tier_4["Tier 4"]
        n393["GER_establish_carrier_groups"]
        n895["GER_unrestricted_convoy_raiding"]
    end
    subgraph tier_5["Tier 5"]
        n896["GER_seeherrschaft"]
    end
    n883 --> n885
    n888 --> n890
    n885 --> n890
    n887 --> n378
    n884 --> n886
    n391 --> n393
    n378 --> n393
    n882 --> n887
    n887 --> n891
    n887 --> n892
    n883 --> n888
    n886 --> n893
    n881 --> n882
    n881 --> n883
    n892 --> n896
    n895 --> n896
    n881 --> n884
    n889 --> n894
    n893 --> n895
    n894 --> n895
    n884 --> n889
    n893 x--x n894
```

# GER_the_four_year_plan

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n730["GER_currency_reforms"]
        n727["GER_prioritize_economic_growth"]
        n728{"GER_the_four_year_plan"}
    end
    subgraph tier_1["Tier 1"]
        n897["GER_accelerate_the_rearmament_program"]
        n726["GER_autarky_efforts"]
        n898["GER_coerce_the_technocrats"]
        n729["GER_construct_the_reichsautobahn"]
        n899["GER_push_a_moderate_reamament_program"]
    end
    subgraph tier_2["Tier 2"]
        n733["GER_build_the_rur_dam"]
        n900["GER_coal_liquefaction"]
        n901["GER_concentrated_armament_program"]
        n902["GER_establish_production_targets"]
        n903["GER_establish_the_reichswerke"]
        n904["GER_institute_price_controls"]
        n735["GER_kdf_wagen_factories"]
        n738["GER_trade_deal_with_sweden"]
    end
    subgraph tier_3["Tier 3"]
        n740["GER_develop_heraeus_facilities"]
        n905["GER_establish_buna_werke"]
        n741["GER_expand_the_reichsautobahn_east"]
        n742["GER_expand_the_reichsautobahn_south"]
        n906["GER_seize_foreign_industries"]
        n907["GER_subsidize_hoesch_benzin"]
        n908["GER_zentrale_planung"]
    end
    subgraph tier_4["Tier 4"]
        n909["GER_armament_rationalization"]
        n910["GER_autarky_achieved"]
        n911["GER_create_rustungsstab"]
    end
    subgraph tier_5["Tier 5"]
        n912["GER_totaler_krieg"]
    end
    n728 --> n897
    n908 --> n909
    n906 --> n910
    n907 --> n910
    n905 --> n910
    n728 --> n726
    n729 --> n733
    n730 --> n733
    n726 --> n900
    n728 --> n898
    n899 --> n901
    n897 --> n901
    n727 --> n729
    n728 --> n729
    n908 --> n911
    n735 --> n740
    n900 --> n905
    n899 --> n902
    n897 --> n902
    n726 --> n903
    n735 --> n741
    n735 --> n742
    n726 --> n904
    n729 --> n735
    n728 --> n899
    n903 --> n906
    n900 --> n907
    n911 --> n912
    n909 --> n912
    n729 --> n738
    n726 --> n738
    n901 --> n908
    n902 --> n908
    n897 x--x n899
    n727 x--x n728
```
