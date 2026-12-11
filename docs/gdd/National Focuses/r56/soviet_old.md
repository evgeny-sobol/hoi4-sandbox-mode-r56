# SOV_Social_Welfare_old

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n1["SOV_Develop_Oil_Concern"]
        n2(("SOV_Social_Welfare_old"))
        n3["SOV_workers_culture"]
    end
    subgraph tier_1["Tier 1"]
        n4["SOV_Education_Initiative"]
        n5["SOV_Mass_Immunizations_old"]
    end
    subgraph tier_2["Tier 2"]
        n6["SOV_Invest_in_Engineering_old"]
        n7["SOV_progress_cult_old"]
    end
    subgraph tier_3["Tier 3"]
        n8["SOV_rocket_focus"]
        n9["SOV_socialist_science"]
        n10["SOV_urbanization_old"]
    end
    subgraph tier_4["Tier 4"]
        n11["SOV_copy_yaroslav_rubber_factory"]
        n12["SOV_industrial_cities"]
        n13["SOV_nuke_focus"]
    end
    subgraph tier_5["Tier 5"]
        n14["SOV_further_the_progress_cult"]
    end
    n2 --> n4
    n3 --> n6
    n4 --> n6
    n2 --> n5
    n9 --> n11
    n10 --> n11
    n1 --> n11
    n12 --> n14
    n13 --> n14
    n11 --> n14
    n10 --> n12
    n1 --> n12
    n9 --> n13
    n8 --> n13
    n4 --> n7
    n5 --> n7
    n7 --> n8
    n7 --> n9
    n6 --> n9
    n6 --> n10
```

# SOV_finish_the_five_year_plan_old

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n15(("SOV_finish_the_five_year_plan_old"))
        n13["SOV_nuke_focus"]
        n9["SOV_socialist_science"]
        n16["SOV_tranformation_of_nature"]
        n10["SOV_urbanization_old"]
    end
    subgraph tier_1["Tier 1"]
        n17["SOV_improve_western_railnetworks"]
        n18["SOV_siberian_railnetworks"]
    end
    subgraph tier_2["Tier 2"]
        n19["SOV_Develop_The_Ural_Moutain_Region"]
        n20["SOV_Improve_TransSiberian_Railway"]
    end
    subgraph tier_3["Tier 3"]
        n1["SOV_Develop_Oil_Concern"]
        n21["SOV_Siberian_Industry"]
    end
    subgraph tier_4["Tier 4"]
        n22["SOV_Develop_Vladivstok"]
        n11["SOV_copy_yaroslav_rubber_factory"]
        n12["SOV_industrial_cities"]
    end
    subgraph tier_5["Tier 5"]
        n14["SOV_further_the_progress_cult"]
    end
    n16 --> n1
    n19 --> n1
    n17 --> n19
    n21 --> n22
    n17 --> n20
    n18 --> n20
    n20 --> n21
    n9 --> n11
    n10 --> n11
    n1 --> n11
    n12 --> n14
    n13 --> n14
    n11 --> n14
    n15 --> n17
    n10 --> n12
    n1 --> n12
    n15 --> n18
```

# SOV_form_a_fifth_column_old

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n23{"SOV_form_a_fifth_column_old"}
        n24["SOV_great_purge"]
        n25["SOV_lessons_of_war_old"]
        n26{"SOV_socialism_in_one_country_old"}
    end
    subgraph tier_1["Tier 1"]
        n27["SOV_counter_coup_old"]
        n28{"SOV_trotskyite_victory"}
    end
    subgraph tier_2["Tier 2"]
        n29["SOV_initial_reforms"]
        n30{"SOV_permanent_revolution"}
        n31{"SOV_power_struggle_old"}
        n32["SOV_solidify_internal_control"]
    end
    subgraph tier_3["Tier 3"]
        n33{"SOV_improve_stalin_line"}
        n34["SOV_in_the_name_of_the_czar_old"]
        n35["SOV_industrial_strategy"]
        n36{"SOV_middle_east_diplomacy_old"}
        n37{"SOV_new_vozhd_old"}
        n38["SOV_peoples_virtue_old"]
        n39["SOV_policy_of_collective_security_old"]
        n40{"SOV_policy_of_individual_security_old"}
        n41["SOV_send_military_advisors_to_spain_old"]
        n42["SOV_world_revolution_old"]
    end
    subgraph tier_4["Tier 4"]
        n43["SOV_adopt_soviet_policies_old"]
        n44["SOV_amnesty_for_political_opponents_old"]
        n45["SOV_anti_fascist_policies_old"]
        n46["SOV_approach_germany_old"]
        n47["SOV_begin_destalinization_old"]
        n48["SOV_claims_in_baltic_old"]
        n49["SOV_conduct_nationwide_inspections_old"]
        n50{"SOV_far_east_fortification_old"}
        n51["SOV_form_solider_committees_old"]
        n52["SOV_form_the_white_emigres_old"]
        n53["SOV_promote_the_asno_detachment_old"]
        n54["SOV_purge_splinter_factions_old"]
        n55["SOV_reconcile_japan_old"]
        n56["SOV_respect_baltic_self_determination_old"]
        n57["SOV_southern_thrust"]
        n58{"SOV_state_of_perpetual_warfare"}
        n59["SOV_status_of_labour_unions_old"]
        n60["SOV_support_afghan_ideology_old"]
    end
    subgraph tier_5["Tier 5"]
        n61["SOV_abolish_death_penalty_old"]
        n62["SOV_agrarian_socialism_old"]
        n63["SOV_cultural_autonomy_old"]
        n64["SOV_follow_corportism_old"]
        n65["SOV_ideological_propaganda_old"]
        n66["SOV_operation_zet"]
        n67["SOV_orthadox_resurgance_old"]
        n68["SOV_preemptive_invasion_of_iran_old"]
        n69["SOV_recalibration_of_quotas_old"]
        n70["SOV_reinstate_royal_exiles_old"]
        n71{"SOV_secure_leningrad_old"}
        n72["SOV_seek_a_defense_pact_with_the_allies_old"]
        n73["SOV_trotskyite_narrative_old"]
        n74["SOV_two_red_flags_old"]
        n75["SOV_white_exiles_old"]
        n76{"SOV_workers_of_the_world_unite_old"}
    end
    subgraph tier_6["Tier 6"]
        n77["SOV_accept_constituion_old"]
        n78["SOV_annex_tannu_tuva_old"]
        n79["SOV_anti_colonialist_rebels"]
        n80{"SOV_claims_on_poland_old"}
        n81{"SOV_commit_to_the_orthodox_church_old"}
        n82["SOV_control_scandinavia_old"]
        n83["SOV_create_a_national_directory_old"]
        n84["SOV_impose_national_unions_old"]
        n85["SOV_intervention_in_china_old"]
        n86["SOV_localized_quality_control_old"]
        n87["SOV_purge_religous_beurocracy_old"]
        n88{"SOV_reject_cosmopolitanism_old"}
        n89["SOV_the_khakimov_proposal_old"]
        n90["SOV_war_with_japan"]
    end
    subgraph tier_7["Tier 7"]
        n91["SOV_carry_revolution_east_old"]
        n92{"SOV_claim_bessarabia"}
        n93["SOV_demand_eastern_poland_old"]
        n94["SOV_fortify_mongolian_border_old"]
        n95{"SOV_invite_romania_old"}
        n96["SOV_offer_poland_protection_old"]
        n97["SOV_russian_women_fascist_movement_old"]
        n98["SOV_the_free_russian_people_old"]
        n99["SOV_the_onslaught_on_colonialism_old"]
        n100["SOV_union_of_fascist_little_ones_old"]
    end
    subgraph tier_8["Tier 8"]
        n101["SOV_all_russian_alligences_old"]
        n102["SOV_baltic_freedom_old"]
        n103["SOV_demand_balkan_submission_old"]
        n104["SOV_increased_autonomy"]
        n105{"SOV_polish_autonomy_old"}
        n106["SOV_seek_balkan_cooperation_old"]
        n107["SOV_the_end_of_the_imperialist_era_old"]
        n108["SOV_war_with_germany"]
    end
    subgraph tier_9["Tier 9"]
        n109["SOV_claim_on_the_straits_old"]
        n110{"SOV_imperial_legacy_old"}
        n111["SOV_iron_curtain_old"]
    end
    subgraph tier_10["Tier 10"]
        n112["SOV_expand_western_spy_rings_old"]
        n113{"SOV_incite_a_greek_revolution_old"}
        n114["SOV_reclaim_polish_overlordship_old"]
        n115["SOV_restore_the_triple_entente_old"]
        n116["SOV_return_dalian_old"]
        n117["SOV_return_to_the_baltics_old"]
        n118["SOV_rule_over_the_mongols_old"]
        n119["SOV_slavic_brotherhood"]
        n120["SOV_solve_the_karelian_question_old"]
        n121["SOV_strike_the_eagle_old"]
    end
    subgraph tier_11["Tier 11"]
        n122["SOV_crush_our_eastern_rival_old"]
        n123["SOV_exploit_capitalist_instability"]
        n124["SOV_facilitate_a_balkan_federation_old"]
        n125["SOV_interest_in_cuba_old"]
        n126["SOV_our_american_holding_old"]
        n127["SOV_overthrow_weak_king_old"]
        n128["SOV_reclaim_bessarabia_old"]
        n129["SOV_sino_soviet_treaty_old"]
        n130["SOV_take_out_tito_old"]
    end
    subgraph tier_12["Tier 12"]
        n131{"SOV_comecon"}
        n132["SOV_support_vietnamese_revolutionaries_old"]
    end
    subgraph tier_13["Tier 13"]
        n133["SOV_a_cold_war_old"]
        n134["SOV_extend_the_curtain_outwards_old"]
    end
    n131 --> n133
    n44 --> n61
    n51 --> n61
    n67 --> n77
    n75 --> n77
    n34 --> n43
    n44 --> n62
    n51 --> n62
    n100 --> n101
    n97 --> n101
    n38 --> n44
    n66 --> n78
    n55 --> n78
    n74 --> n78
    n65 --> n79
    n73 --> n79
    n39 --> n45
    n40 --> n46
    n98 --> n102
    n35 --> n47
    n79 --> n91
    n80 --> n92
    n76 --> n92
    n103 --> n109
    n106 --> n109
    n33 --> n48
    n71 --> n80
    n129 --> n131
    n125 --> n131
    n124 --> n131
    n130 --> n131
    n127 --> n131
    n64 --> n81
    n35 --> n49
    n71 --> n82
    n23 --> n27
    n62 --> n83
    n61 --> n83
    n63 --> n83
    n118 --> n122
    n44 --> n63
    n51 --> n63
    n92 --> n103
    n95 --> n103
    n80 --> n93
    n111 --> n112
    n112 --> n123
    n131 --> n134
    n113 --> n124
    n39 --> n50
    n53 --> n64
    n52 --> n64
    n38 --> n51
    n37 --> n52
    n85 --> n94
    n90 --> n94
    n42 --> n65
    n47 --> n65
    n77 --> n110
    n101 --> n110
    n64 --> n84
    n30 --> n33
    n26 --> n33
    n31 --> n34
    n111 --> n113
    n98 --> n104
    n29 --> n35
    n32 --> n35
    n28 --> n29
    n112 --> n125
    n74 --> n85
    n66 --> n85
    n80 --> n95
    n76 --> n95
    n25 --> n111
    n108 --> n111
    n69 --> n86
    n73 --> n86
    n30 --> n36
    n26 --> n36
    n31 --> n37
    n80 --> n96
    n50 --> n66
    n40 --> n66
    n43 --> n67
    n118 --> n126
    n113 --> n127
    n31 --> n38
    n28 --> n30
    n26 --> n39
    n30 --> n39
    n26 --> n40
    n30 --> n40
    n98 --> n105
    n27 --> n31
    n60 --> n68
    n37 --> n53
    n62 --> n87
    n61 --> n87
    n63 --> n87
    n34 --> n54
    n49 --> n69
    n59 --> n69
    n114 --> n128
    n110 --> n114
    n40 --> n55
    n43 --> n70
    n54 --> n70
    n64 --> n88
    n33 --> n56
    n105 --> n115
    n110 --> n115
    n111 --> n116
    n110 --> n117
    n110 --> n118
    n88 --> n97
    n56 --> n71
    n48 --> n71
    n45 --> n72
    n92 --> n106
    n95 --> n106
    n26 --> n41
    n30 --> n41
    n116 --> n129
    n110 --> n119
    n105 --> n119
    n28 --> n32
    n110 --> n120
    n36 --> n57
    n42 --> n58
    n35 --> n59
    n105 --> n121
    n110 --> n121
    n36 --> n60
    n129 --> n132
    n113 --> n130
    n99 --> n107
    n91 --> n107
    n83 --> n98
    n87 --> n98
    n45 --> n89
    n57 --> n89
    n68 --> n89
    n79 --> n99
    n47 --> n73
    n49 --> n73
    n23 --> n28
    n50 --> n74
    n81 --> n100
    n92 --> n108
    n95 --> n108
    n66 --> n90
    n74 --> n90
    n54 --> n75
    n58 --> n76
    n30 --> n42
    n133 x--x n134
    n92 x--x n95
    n48 x--x n56
    n80 x--x n76
    n27 x--x n28
    n103 x--x n106
    n93 x--x n96
    n124 x--x n127
    n124 x--x n130
    n23 x--x n24
    n52 x--x n53
    n34 x--x n37
    n34 x--x n38
    n37 x--x n38
    n66 x--x n55
    n66 x--x n74
    n127 x--x n130
    n30 x--x n26
    n39 x--x n40
    n114 x--x n119
    n97 x--x n100
    n57 x--x n60
```

# SOV_great_purge

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n23["SOV_form_a_fifth_column_old"]
        n24(("SOV_great_purge"))
        n25["SOV_lessons_of_war_old"]
        n30{"SOV_permanent_revolution"}
        n76{"SOV_workers_of_the_world_unite_old"}
    end
    subgraph tier_1["Tier 1"]
        n135{"SOV_stalin_constitution"}
    end
    subgraph tier_2["Tier 2"]
        n136["SOV_nkvd_primacy_old"]
        n137["SOV_smersh_old"]
        n26{"SOV_socialism_in_one_country_old"}
        n138["SOV_stalins_cult_of_personality_old"]
    end
    subgraph tier_3["Tier 3"]
        n139["SOV_claim_on_sinkiang"]
        n33{"SOV_improve_stalin_line"}
        n36{"SOV_middle_east_diplomacy_old"}
        n140["SOV_nkvd_divisions"]
        n141["SOV_partisan_suppression_old"]
        n39["SOV_policy_of_collective_security_old"]
        n40{"SOV_policy_of_individual_security_old"}
        n41["SOV_send_military_advisors_to_spain_old"]
    end
    subgraph tier_4["Tier 4"]
        n45["SOV_anti_fascist_policies_old"]
        n46["SOV_approach_germany_old"]
        n48["SOV_claims_in_baltic_old"]
        n50{"SOV_far_east_fortification_old"}
        n142["SOV_into_the_plateau_old"]
        n55["SOV_reconcile_japan_old"]
        n56["SOV_respect_baltic_self_determination_old"]
        n57["SOV_southern_thrust"]
        n60["SOV_support_afghan_ideology_old"]
    end
    subgraph tier_5["Tier 5"]
        n66["SOV_operation_zet"]
        n68["SOV_preemptive_invasion_of_iran_old"]
        n71{"SOV_secure_leningrad_old"}
        n72["SOV_seek_a_defense_pact_with_the_allies_old"]
        n74["SOV_two_red_flags_old"]
    end
    subgraph tier_6["Tier 6"]
        n78["SOV_annex_tannu_tuva_old"]
        n80{"SOV_claims_on_poland_old"}
        n82["SOV_control_scandinavia_old"]
        n85["SOV_intervention_in_china_old"]
        n89["SOV_the_khakimov_proposal_old"]
        n90["SOV_war_with_japan"]
    end
    subgraph tier_7["Tier 7"]
        n92{"SOV_claim_bessarabia"}
        n93["SOV_demand_eastern_poland_old"]
        n94["SOV_fortify_mongolian_border_old"]
        n95{"SOV_invite_romania_old"}
        n96["SOV_offer_poland_protection_old"]
    end
    subgraph tier_8["Tier 8"]
        n103["SOV_demand_balkan_submission_old"]
        n106["SOV_seek_balkan_cooperation_old"]
        n108["SOV_war_with_germany"]
    end
    subgraph tier_9["Tier 9"]
        n109["SOV_claim_on_the_straits_old"]
        n111["SOV_iron_curtain_old"]
    end
    subgraph tier_10["Tier 10"]
        n112["SOV_expand_western_spy_rings_old"]
        n113{"SOV_incite_a_greek_revolution_old"}
        n116["SOV_return_dalian_old"]
    end
    subgraph tier_11["Tier 11"]
        n123["SOV_exploit_capitalist_instability"]
        n124["SOV_facilitate_a_balkan_federation_old"]
        n125["SOV_interest_in_cuba_old"]
        n127["SOV_overthrow_weak_king_old"]
        n129["SOV_sino_soviet_treaty_old"]
        n130["SOV_take_out_tito_old"]
    end
    subgraph tier_12["Tier 12"]
        n131{"SOV_comecon"}
        n132["SOV_support_vietnamese_revolutionaries_old"]
    end
    subgraph tier_13["Tier 13"]
        n133["SOV_a_cold_war_old"]
        n134["SOV_extend_the_curtain_outwards_old"]
    end
    n131 --> n133
    n66 --> n78
    n55 --> n78
    n74 --> n78
    n39 --> n45
    n40 --> n46
    n80 --> n92
    n76 --> n92
    n26 --> n139
    n103 --> n109
    n106 --> n109
    n33 --> n48
    n71 --> n80
    n129 --> n131
    n125 --> n131
    n124 --> n131
    n130 --> n131
    n127 --> n131
    n71 --> n82
    n92 --> n103
    n95 --> n103
    n80 --> n93
    n111 --> n112
    n112 --> n123
    n131 --> n134
    n113 --> n124
    n39 --> n50
    n85 --> n94
    n90 --> n94
    n30 --> n33
    n26 --> n33
    n111 --> n113
    n112 --> n125
    n74 --> n85
    n66 --> n85
    n139 --> n142
    n80 --> n95
    n76 --> n95
    n25 --> n111
    n108 --> n111
    n30 --> n36
    n26 --> n36
    n136 --> n140
    n135 --> n136
    n80 --> n96
    n50 --> n66
    n40 --> n66
    n113 --> n127
    n137 --> n141
    n26 --> n39
    n30 --> n39
    n26 --> n40
    n30 --> n40
    n60 --> n68
    n40 --> n55
    n33 --> n56
    n111 --> n116
    n56 --> n71
    n48 --> n71
    n45 --> n72
    n92 --> n106
    n95 --> n106
    n26 --> n41
    n30 --> n41
    n116 --> n129
    n135 --> n137
    n135 --> n26
    n36 --> n57
    n24 --> n135
    n135 --> n138
    n36 --> n60
    n129 --> n132
    n113 --> n130
    n45 --> n89
    n57 --> n89
    n68 --> n89
    n50 --> n74
    n92 --> n108
    n95 --> n108
    n66 --> n90
    n74 --> n90
    n133 x--x n134
    n92 x--x n95
    n48 x--x n56
    n80 x--x n76
    n103 x--x n106
    n93 x--x n96
    n124 x--x n127
    n124 x--x n130
    n23 x--x n24
    n66 x--x n55
    n66 x--x n74
    n127 x--x n130
    n30 x--x n26
    n39 x--x n40
    n57 x--x n60
```

# SOV_grieve_stalin_old

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n143{"SOV_grieve_stalin_old"}
    end
    subgraph tier_1["Tier 1"]
        n144["SOV_berias_goons_strike_old"]
        n145["SOV_consolidate_malenkovs_position_old"]
        n146["SOV_khruschev_takes_the_lead_old"]
    end
    n143 --> n144
    n143 --> n145
    n143 --> n146
    n144 x--x n145
    n144 x--x n146
    n145 x--x n146
```

# SOV_motherland_defense

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n147(("SOV_motherland_defense"))
        n148["SOV_peoples_commissariat"]
    end
    subgraph tier_1["Tier 1"]
        n149["SOV_defense_of_moscow"]
        n150["SOV_move_industry_to_urals"]
        n151["SOV_purchase_allied_weaponry_old"]
    end
    subgraph tier_2["Tier 2"]
        n152["SOV_defense_of_leningrad_old"]
        n153["SOV_defense_of_stalingrad_old"]
        n154["SOV_lease_british_planes_old"]
    end
    subgraph tier_3["Tier 3"]
        n155["SOV_move_capital_to_sverdlovsk_old"]
    end
    n149 --> n152
    n147 --> n149
    n149 --> n153
    n151 --> n154
    n153 --> n155
    n152 --> n155
    n147 --> n150
    n148 --> n150
    n147 --> n151
```

# SOV_ocean_going_navy

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n147["SOV_motherland_defense"]
        n156(("SOV_ocean_going_navy"))
        n157["SOV_rehabilitated_military_old"]
        n158["SOV_transpolar_flights_old"]
    end
    subgraph tier_1["Tier 1"]
        n148["SOV_peoples_commissariat"]
    end
    subgraph tier_2["Tier 2"]
        n159["SOV_aviation_cult"]
        n160["SOV_expand_red_fleet"]
        n161["SOV_mass_firearms_production_old"]
        n162["SOV_militarized_schools_old"]
        n150["SOV_move_industry_to_urals"]
    end
    subgraph tier_3["Tier 3"]
        n163{"SOV_expand_the_agitprop_old"}
        n164["SOV_improve_our_naval_doctrine_old"]
        n165["SOV_shocktroops_old"]
        n166{"SOV_tank_programs"}
        n167["SOV_women_pilots"]
    end
    subgraph tier_4["Tier 4"]
        n168["SOV_collectivist_propaganda_old"]
        n169["SOV_mass_tank_production_old"]
        n170["SOV_positive_heroism_old"]
        n171["SOV_tank_improvements"]
    end
    subgraph tier_5["Tier 5"]
        n172["SOV_cat_killers"]
        n173["SOV_establish_tankograd"]
    end
    n148 --> n159
    n158 --> n159
    n171 --> n172
    n163 --> n168
    n169 --> n173
    n148 --> n160
    n156 --> n160
    n162 --> n163
    n159 --> n163
    n160 --> n164
    n162 --> n164
    n157 --> n161
    n148 --> n161
    n166 --> n169
    n148 --> n162
    n147 --> n150
    n148 --> n150
    n158 --> n148
    n156 --> n148
    n163 --> n170
    n161 --> n165
    n166 --> n171
    n162 --> n166
    n159 --> n167
    n168 x--x n170
    n169 x--x n171
```

# SOV_strengthen_the_mobilization_plan_old

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n148["SOV_peoples_commissariat"]
        n174(("SOV_strengthen_the_mobilization_plan_old"))
        n108["SOV_war_with_germany"]
    end
    subgraph tier_1["Tier 1"]
        n175["SOV_desperate_measures_old"]
        n157["SOV_rehabilitated_military_old"]
    end
    subgraph tier_2["Tier 2"]
        n176["SOV_an_adaptable_army_old"]
        n25["SOV_lessons_of_war_old"]
        n161["SOV_mass_firearms_production_old"]
        n177["SOV_military_reorganization_old"]
        n178["SOV_penal_battalions_old"]
    end
    subgraph tier_3["Tier 3"]
        n179["SOV_experts_in_camouflage_old"]
        n111["SOV_iron_curtain_old"]
        n180["SOV_organization_of_the_partisans_old"]
        n165["SOV_shocktroops_old"]
        n181["SOV_sing_katyusha_sing_focus_old"]
        n182["SOV_swap_to_political_advisors_old"]
    end
    subgraph tier_4["Tier 4"]
        n112["SOV_expand_western_spy_rings_old"]
        n113{"SOV_incite_a_greek_revolution_old"}
        n116["SOV_return_dalian_old"]
        n183["SOV_the_glory_of_the_red_army_alt_old"]
        n184["SOV_the_glory_of_the_red_army_old"]
    end
    subgraph tier_5["Tier 5"]
        n123["SOV_exploit_capitalist_instability"]
        n124["SOV_facilitate_a_balkan_federation_old"]
        n125["SOV_interest_in_cuba_old"]
        n127["SOV_overthrow_weak_king_old"]
        n129["SOV_sino_soviet_treaty_old"]
        n130["SOV_take_out_tito_old"]
    end
    subgraph tier_6["Tier 6"]
        n131{"SOV_comecon"}
        n132["SOV_support_vietnamese_revolutionaries_old"]
    end
    subgraph tier_7["Tier 7"]
        n133["SOV_a_cold_war_old"]
        n134["SOV_extend_the_curtain_outwards_old"]
    end
    n131 --> n133
    n157 --> n176
    n129 --> n131
    n125 --> n131
    n124 --> n131
    n130 --> n131
    n127 --> n131
    n174 --> n175
    n111 --> n112
    n176 --> n179
    n112 --> n123
    n131 --> n134
    n113 --> n124
    n111 --> n113
    n112 --> n125
    n25 --> n111
    n108 --> n111
    n157 --> n25
    n175 --> n25
    n157 --> n161
    n148 --> n161
    n157 --> n177
    n25 --> n180
    n113 --> n127
    n175 --> n178
    n174 --> n157
    n111 --> n116
    n161 --> n165
    n25 --> n181
    n116 --> n129
    n129 --> n132
    n177 --> n182
    n25 --> n182
    n113 --> n130
    n182 --> n183
    n182 --> n184
    n133 x--x n134
    n124 x--x n127
    n124 x--x n130
    n127 x--x n130
```

# SOV_third_five_year_plan_old

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n19["SOV_Develop_The_Ural_Moutain_Region"]
        n4["SOV_Education_Initiative"]
        n7["SOV_progress_cult_old"]
        n8["SOV_rocket_focus"]
        n185(("SOV_third_five_year_plan_old"))
    end
    subgraph tier_1["Tier 1"]
        n186["SOV_steel_industry_improvements"]
        n3["SOV_workers_culture"]
    end
    subgraph tier_2["Tier 2"]
        n6["SOV_Invest_in_Engineering_old"]
        n16["SOV_tranformation_of_nature"]
    end
    subgraph tier_3["Tier 3"]
        n1["SOV_Develop_Oil_Concern"]
        n9["SOV_socialist_science"]
        n10["SOV_urbanization_old"]
    end
    subgraph tier_4["Tier 4"]
        n11["SOV_copy_yaroslav_rubber_factory"]
        n12["SOV_industrial_cities"]
        n13["SOV_nuke_focus"]
    end
    subgraph tier_5["Tier 5"]
        n14["SOV_further_the_progress_cult"]
    end
    n16 --> n1
    n19 --> n1
    n3 --> n6
    n4 --> n6
    n9 --> n11
    n10 --> n11
    n1 --> n11
    n12 --> n14
    n13 --> n14
    n11 --> n14
    n10 --> n12
    n1 --> n12
    n9 --> n13
    n8 --> n13
    n7 --> n9
    n6 --> n9
    n185 --> n186
    n186 --> n16
    n3 --> n16
    n6 --> n10
    n185 --> n3
```

# SOV_transpolar_flights_old

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n147["SOV_motherland_defense"]
        n156["SOV_ocean_going_navy"]
        n157["SOV_rehabilitated_military_old"]
        n158(("SOV_transpolar_flights_old"))
    end
    subgraph tier_1["Tier 1"]
        n148["SOV_peoples_commissariat"]
    end
    subgraph tier_2["Tier 2"]
        n159["SOV_aviation_cult"]
        n160["SOV_expand_red_fleet"]
        n161["SOV_mass_firearms_production_old"]
        n162["SOV_militarized_schools_old"]
        n150["SOV_move_industry_to_urals"]
    end
    subgraph tier_3["Tier 3"]
        n163{"SOV_expand_the_agitprop_old"}
        n164["SOV_improve_our_naval_doctrine_old"]
        n165["SOV_shocktroops_old"]
        n166{"SOV_tank_programs"}
        n167["SOV_women_pilots"]
    end
    subgraph tier_4["Tier 4"]
        n168["SOV_collectivist_propaganda_old"]
        n169["SOV_mass_tank_production_old"]
        n170["SOV_positive_heroism_old"]
        n171["SOV_tank_improvements"]
    end
    subgraph tier_5["Tier 5"]
        n172["SOV_cat_killers"]
        n173["SOV_establish_tankograd"]
    end
    n148 --> n159
    n158 --> n159
    n171 --> n172
    n163 --> n168
    n169 --> n173
    n148 --> n160
    n156 --> n160
    n162 --> n163
    n159 --> n163
    n160 --> n164
    n162 --> n164
    n157 --> n161
    n148 --> n161
    n166 --> n169
    n148 --> n162
    n147 --> n150
    n148 --> n150
    n158 --> n148
    n156 --> n148
    n163 --> n170
    n161 --> n165
    n166 --> n171
    n162 --> n166
    n159 --> n167
    n168 x--x n170
    n169 x--x n171
```
