# ELS_ilopango_air_base

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n1(("ELS_ilopango_air_base"))
    end
    subgraph tier_1["Tier 1"]
        n2["ELS_army_cooperation"]
        n3["ELS_escuela_militar_de_aviacion"]
        n4["ELS_taca_airlines"]
    end
    subgraph tier_2["Tier 2"]
        n5["ELS_air_defense_of_the_capital"]
        n6["ELS_battlefield_support"]
        n7["ELS_coastal_air_patrols"]
    end
    subgraph tier_3["Tier 3"]
        n8["ELS_ground_attack_squadron"]
        n9["ELS_squadrons_for_ilopango"]
    end
    subgraph tier_4["Tier 4"]
        n10["ELS_fuerza_aerea_salvadorena"]
    end
    n3 --> n5
    n1 --> n2
    n2 --> n6
    n4 --> n7
    n1 --> n3
    n9 --> n10
    n8 --> n10
    n7 --> n8
    n6 --> n8
    n5 --> n9
    n7 --> n9
    n1 --> n4
```

# ELS_industrial_promotion_law

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n11(("ELS_industrial_promotion_law"))
    end
    subgraph tier_1["Tier 1"]
        n12["ELS_harness_the_rio_lempa"]
        n13["ELS_national_radio_network"]
        n14["ELS_textile_mills"]
    end
    subgraph tier_2["Tier 2"]
        n15["ELS_national_arsenal"]
        n16["ELS_national_geological_survey"]
        n17["ELS_production_development_institute"]
        n18["ELS_technical_schools"]
    end
    subgraph tier_3["Tier 3"]
        n19["ELS_cement_works"]
        n20["ELS_coffee_research_institute"]
        n21["ELS_expand_the_maestranza"]
        n22["ELS_national_fuel_reserve"]
    end
    subgraph tier_4["Tier 4"]
        n23["ELS_national_research_center"]
        n24["ELS_national_steel_mill"]
    end
    n15 --> n19
    n16 --> n19
    n18 --> n20
    n17 --> n20
    n15 --> n21
    n11 --> n12
    n14 --> n15
    n17 --> n22
    n13 --> n16
    n11 --> n13
    n20 --> n23
    n19 --> n24
    n12 --> n17
    n13 --> n18
    n11 --> n14
```

# ELS_one_central_america

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n25(("ELS_one_central_america"))
    end
    subgraph tier_1["Tier 1"]
        n26{"ELS_beyond_coffee"}
        n27{"ELS_our_place_in_the_americas"}
        n28["ELS_state_mining_corporation"]
        n29["ELS_the_federal_armed_forces"]
        n30{"ELS_the_pan_american_highway"}
        n31["ELS_the_peso_centroamericano"]
        n32["ELS_welcome_european_refugees"]
    end
    subgraph tier_2["Tier 2"]
        n33["ELS_alta_verapaz_oil"]
        n34["ELS_central_american_common_market"]
        n35["ELS_federal_air_force"]
        n36["ELS_federal_conscription_law"]
        n37["ELS_good_neighbors"]
        n38["ELS_highland_mines"]
        n39["ELS_invite_panama"]
        n40["ELS_isthmian_hegemony"]
        n41["ELS_nationalize_united_fruit"]
        n42["ELS_panamanian_concessions"]
        n43["ELS_partner_with_united_fruit"]
        n44["ELS_purchase_belize"]
        n45["ELS_revolution_in_panama"]
        n46["ELS_the_federal_navy"]
        n47["ELS_trans_isthmian_railway"]
        n48["ELS_workers_of_the_americas"]
    end
    subgraph tier_3["Tier 3"]
        n49["ELS_arsenals_of_the_union"]
        n50["ELS_atlantic_rubber_plantations"]
        n51["ELS_bank_of_central_america"]
        n52["ELS_central_american_intelligence_agency"]
        n53["ELS_central_american_research_institute"]
        n54["ELS_central_american_state_companies"]
        n55["ELS_costa_rican_bauxite"]
        n56["ELS_defend_our_skies"]
        n57["ELS_establish_a_naval_headquarters"]
        n58["ELS_exporting_the_revolution"]
        n59["ELS_guard_the_frontiers"]
        n60["ELS_mastery_of_the_caribbean"]
        n61["ELS_ports_on_two_oceans"]
        n62["ELS_reclaim_the_soconusco"]
        n63["ELS_seize_the_panama_canal"]
        n64["ELS_the_canal_for_an_alliance"]
        n65["ELS_the_caribbean_bureau"]
        n66["ELS_the_good_neighbor_treaty"]
        n67["ELS_the_pan_american_conference"]
        n68["ELS_the_south_american_bureau"]
    end
    subgraph tier_4["Tier 4"]
        n69["ELS_army_of_the_five_republics"]
        n70["ELS_atomic_research_program"]
        n71["ELS_integrate_the_conquests"]
        n72["ELS_light_carriers"]
        n73["ELS_patrol_the_caribbean"]
        n74["ELS_survey_the_nicaraguan_canal"]
        n75["ELS_the_african_bureau"]
        n76["ELS_the_caribbean_league"]
        n77["ELS_the_hour_of_revolution"]
        n78["ELS_the_north_american_bureau"]
    end
    subgraph tier_5["Tier 5"]
        n79["ELS_arms_for_the_comrades"]
        n80["ELS_federal_marine_corps"]
        n81["ELS_fortify_the_canal"]
        n82["ELS_guardians_of_the_hemisphere"]
        n83["ELS_the_federal_bomber_fleet"]
    end
    subgraph tier_6["Tier 6"]
        n84["ELS_beacon_of_the_americas"]
        n85["ELS_the_revolutionary_front_of_the_americas"]
    end
    n28 --> n33
    n77 --> n79
    n59 --> n69
    n47 --> n49
    n33 --> n50
    n53 --> n70
    n34 --> n51
    n79 --> n84
    n25 --> n26
    n31 --> n34
    n34 --> n52
    n34 --> n53
    n34 --> n54
    n38 --> n55
    n35 --> n56
    n46 --> n57
    n48 --> n58
    n29 --> n35
    n29 --> n36
    n69 --> n80
    n72 --> n80
    n64 --> n81
    n63 --> n81
    n74 --> n81
    n27 --> n37
    n36 --> n59
    n76 --> n82
    n28 --> n38
    n62 --> n71
    n60 --> n71
    n30 --> n39
    n27 --> n40
    n61 --> n72
    n57 --> n72
    n40 --> n60
    n26 --> n41
    n25 --> n27
    n28 --> n42
    n26 --> n43
    n56 --> n73
    n61 --> n73
    n57 --> n73
    n46 --> n61
    n30 --> n44
    n40 --> n62
    n30 --> n45
    n45 --> n63
    n25 --> n28
    n49 --> n74
    n65 --> n75
    n39 --> n64
    n48 --> n65
    n66 --> n76
    n67 --> n76
    n25 --> n29
    n73 --> n83
    n29 --> n46
    n37 --> n66
    n58 --> n77
    n68 --> n78
    n37 --> n67
    n25 --> n30
    n25 --> n31
    n79 --> n85
    n48 --> n68
    n30 --> n47
    n25 --> n32
    n27 --> n48
    n37 x--x n40
    n37 x--x n48
    n39 x--x n45
    n40 x--x n48
    n41 x--x n43
```

# ELS_state_of_the_nation

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n86{"ELS_state_of_the_nation"}
    end
    subgraph tier_1["Tier 1"]
        n87["ELS_bring_araujo_home"]
        n88["ELS_continue_consilidation"]
        n89["ELS_vengeance_for_la_matanza"]
    end
    subgraph tier_2["Tier 2"]
        n90["ELS_ban_communism"]
        n91["ELS_expand_national_guard"]
        n92["ELS_free_elections"]
        n93["ELS_organize_the_coffee_pickers"]
        n94["ELS_rebuild_the_party_cells"]
        n95["ELS_restore_civil_liberties"]
        n96["ELS_return_of_miguel_marmol"]
    end
    subgraph tier_3["Tier 3"]
        n97["ELS_huelga_de_brazos_caidos"]
        n98["ELS_press_censorship"]
        n99["ELS_restore_the_constitution"]
        n100["ELS_support_the_franquistats"]
        n101["ELS_the_theosophist_president"]
    end
    subgraph tier_4["Tier 4"]
        n102["ELS_ban_elections"]
        n103["ELS_cult_of_personality"]
        n104["ELS_dissolve_the_guardia_nacional"]
        n105{"ELS_expropriate_the_fourteen_families"}
        n106["ELS_international_brigades"]
        n107{"ELS_labor_protections"}
        n108{"ELS_land_reforms"}
        n109["ELS_mysticism_and_militarism"]
        n110{"ELS_public_hospitals"}
        n111{"ELS_public_schools"}
        n112["ELS_stabilise_coffee_economy"]
        n113["ELS_study_civil_war"]
    end
    subgraph tier_5["Tier 5"]
        n114["ELS_aid_for_the_republic"]
        n115["ELS_ban_unions"]
        n116["ELS_central_american_cooperation"]
        n117["ELS_coffee_cooperatives"]
        n118["ELS_collectivize_the_fincas"]
        n119["ELS_peoples_militias"]
        n120["ELS_protect_coffee_oligarchy"]
        n121["ELS_secret_police"]
        n122["ELS_state_serves_military"]
        n123["ELS_strengthen_the_republic"]
    end
    subgraph tier_6["Tier 6"]
        n124["ELS_civil_service_reform"]
        n125["ELS_expand_the_militias"]
        n126["ELS_military_technical_academy"]
        n127["ELS_regional_development"]
        n128["ELS_repudiate_the_1922_loan"]
        n129["ELS_solidarity_until_victory"]
        n130["ELS_support_the_republicans"]
        n131["ELS_the_pro_patria_party"]
        n132{"ELS_trade_deals"}
    end
    subgraph tier_7["Tier 7"]
        n133["ELS_anti_corruption_legislation"]
        n134["ELS_central_american_customs_union"]
        n135["ELS_independent_judiciary"]
        n136["ELS_join_allies"]
        n137["ELS_join_axis"]
        n138["ELS_joint_military_exercises"]
        n139{"ELS_national_literacy_campaign"}
        n140{"ELS_nationalize_healthcare"}
        n141["ELS_neutrality_above_all"]
        n142{"ELS_restore_the_tierras_comunales"}
        n143["ELS_spanish_refugees"]
    end
    subgraph tier_8["Tier 8"]
        n144["ELS_aski_mark_trade"]
        n145["ELS_central_american_defense_pact"]
        n146["ELS_coffee_for_the_allies"]
        n147["ELS_dismiss_the_german_director"]
        n148["ELS_sell_to_all_buyers"]
        n149["ELS_spread_the_revolution"]
        n150["ELS_the_german_military_academy"]
        n151["ELS_the_moscow_line"]
        n152["ELS_trade_and_investment_commission"]
        n153["ELS_university_of_el_salvador"]
    end
    subgraph tier_9["Tier 9"]
        n154["ELS_civilian_controlled_military"]
        n155["ELS_coffee_for_tokyo"]
        n156["ELS_defend_the_hemisphere"]
        n157["ELS_fund_the_revolutionary_cells"]
        n158["ELS_guard_our_own_waters"]
        n159["ELS_settle_the_bolson_dispute"]
        n160["ELS_shared_foreign_policy"]
        n161["ELS_smash_reaction_in_the_isthmus"]
        n162["ELS_soviet_industrial_aid"]
        n163["ELS_the_caudillos_accord"]
        n164["ELS_the_proclaimed_list"]
        n165["ELS_welfare_expansion"]
    end
    subgraph tier_10["Tier 10"]
        n166["ELS_a_republic_among_nations"]
        n167["ELS_appeal_to_moscow"]
        n168["ELS_central_american_revolutionary_front"]
        n169["ELS_comintern_outpost_in_the_americas"]
        n170["ELS_draft_federal_constitution"]
        n171["ELS_guarantee_our_neighbors"]
        n172["ELS_intern_the_axis_nationals"]
        n173["ELS_revolution_in_colombia"]
        n174["ELS_soviet_military_mission"]
        n175["ELS_the_caribbean_revolution"]
        n176["ELS_the_isthmian_new_order"]
    end
    subgraph tier_11["Tier 11"]
        n177["ELS_bases_for_the_red_fleet"]
        n178["ELS_morazans_sword"]
        n179["ELS_proclaim_the_union"]
        n180["ELS_revolution_in_mexico"]
        n181["ELS_revolution_in_venezuela"]
        n182["ELS_salvadoran_five_year_plan"]
        n183{"ELS_the_inter_american_coffee_agreement"}
    end
    subgraph tier_12["Tier 12"]
        n184["ELS_gifts_for_the_motherland"]
        n185["ELS_revolution_in_brazil"]
        n186["ELS_soviet_air_bases"]
        n187["ELS_soviet_scientific_cooperation"]
        n188["ELS_stand_with_the_united_states"]
        n189["ELS_strike_the_capitalist"]
        n190["ELS_the_salvadoran_way"]
    end
    subgraph tier_13["Tier 13"]
        n191["ELS_a_citizen_army"]
        n192["ELS_hemispheric_defense_sites"]
        n193["ELS_join_the_allies"]
        n194["ELS_spearhead_of_the_comintern"]
        n195["ELS_the_american_military_mission"]
        n196["ELS_the_democratic_league_of_the_americas"]
        n197["ELS_trade_with_all_nations"]
    end
    subgraph tier_14["Tier 14"]
        n198["ELS_against_the_dictators"]
        n199["ELS_destroyers_for_the_coffee_convoys"]
        n200["ELS_invite_the_caribbean_democracies"]
        n201["ELS_invite_the_south_american_democracies"]
        n202["ELS_lend_lease_for_el_salvador"]
    end
    n190 --> n191
    n154 --> n166
    n165 --> n166
    n196 --> n198
    n106 --> n114
    n124 --> n133
    n162 --> n167
    n137 --> n144
    n88 --> n90
    n98 --> n102
    n112 --> n115
    n167 --> n177
    n86 --> n87
    n107 --> n116
    n110 --> n116
    n111 --> n116
    n108 --> n116
    n127 --> n134
    n138 --> n145
    n134 --> n145
    n157 --> n168
    n123 --> n124
    n152 --> n154
    n105 --> n117
    n136 --> n146
    n144 --> n155
    n105 --> n118
    n161 --> n169
    n86 --> n88
    n101 --> n103
    n146 --> n156
    n193 --> n199
    n136 --> n147
    n97 --> n104
    n160 --> n170
    n88 --> n91
    n119 --> n125
    n97 --> n105
    n87 --> n92
    n149 --> n157
    n169 --> n184
    n180 --> n184
    n181 --> n184
    n158 --> n171
    n163 --> n171
    n148 --> n158
    n188 --> n192
    n96 --> n97
    n94 --> n97
    n93 --> n97
    n124 --> n135
    n164 --> n172
    n97 --> n106
    n196 --> n200
    n196 --> n201
    n132 --> n136
    n132 --> n137
    n188 --> n193
    n127 --> n138
    n99 --> n107
    n99 --> n108
    n193 --> n202
    n122 --> n126
    n170 --> n178
    n101 --> n109
    n128 --> n139
    n128 --> n140
    n132 --> n141
    n89 --> n93
    n104 --> n119
    n90 --> n98
    n168 --> n179
    n112 --> n120
    n99 --> n110
    n99 --> n111
    n89 --> n94
    n116 --> n127
    n118 --> n128
    n117 --> n128
    n87 --> n95
    n95 --> n99
    n92 --> n99
    n128 --> n142
    n89 --> n96
    n181 --> n185
    n161 --> n173
    n175 --> n180
    n173 --> n181
    n174 --> n182
    n103 --> n121
    n141 --> n148
    n150 --> n159
    n145 --> n160
    n151 --> n161
    n114 --> n129
    n177 --> n186
    n151 --> n162
    n162 --> n174
    n182 --> n187
    n130 --> n143
    n184 --> n194
    n142 --> n149
    n140 --> n149
    n139 --> n149
    n101 --> n112
    n183 --> n188
    n109 --> n122
    n107 --> n123
    n110 --> n123
    n111 --> n123
    n108 --> n123
    n180 --> n189
    n100 --> n113
    n91 --> n100
    n123 --> n130
    n116 --> n130
    n188 --> n195
    n161 --> n175
    n148 --> n163
    n190 --> n196
    n137 --> n150
    n166 --> n183
    n159 --> n176
    n142 --> n151
    n140 --> n151
    n139 --> n151
    n121 --> n131
    n147 --> n164
    n183 --> n190
    n90 --> n101
    n91 --> n101
    n135 --> n152
    n115 --> n132
    n120 --> n132
    n190 --> n197
    n133 --> n153
    n86 --> n89
    n153 --> n165
    n87 x--x n88
    n87 x--x n89
    n116 x--x n123
    n117 x--x n118
    n88 x--x n89
    n136 x--x n137
    n136 x--x n141
    n137 x--x n141
    n149 x--x n151
    n188 x--x n190
```

# ELS_the_coffee_fleet

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n203(("ELS_the_coffee_fleet"))
    end
    subgraph tier_1["Tier 1"]
        n204["ELS_coastal_submarines"]
        n205["ELS_escort_destroyers"]
        n206["ELS_merchant_marine"]
    end
    subgraph tier_2["Tier 2"]
        n207["ELS_escuela_naval"]
        n208["ELS_mine_the_gulf_of_fonseca"]
        n209["ELS_port_of_acajutla"]
    end
    subgraph tier_3["Tier 3"]
        n210["ELS_destroyers_for_the_coast"]
        n211["ELS_protect_the_trade_routes"]
        n212["ELS_submarine_flotilla"]
    end
    subgraph tier_4["Tier 4"]
        n213["ELS_commission_a_flagship"]
    end
    n203 --> n204
    n210 --> n213
    n211 --> n213
    n212 --> n213
    n207 --> n210
    n203 --> n205
    n205 --> n207
    n203 --> n206
    n204 --> n208
    n206 --> n209
    n209 --> n211
    n208 --> n212
```
