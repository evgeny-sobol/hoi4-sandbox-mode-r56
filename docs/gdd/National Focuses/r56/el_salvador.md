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
        n16["ELS_production_development_institute"]
        n17["ELS_technical_schools"]
    end
    subgraph tier_3["Tier 3"]
        n18["ELS_cement_works"]
        n19["ELS_coffee_research_institute"]
    end
    subgraph tier_4["Tier 4"]
        n20["ELS_national_research_center"]
    end
    n15 --> n18
    n17 --> n18
    n17 --> n19
    n16 --> n19
    n11 --> n12
    n14 --> n15
    n11 --> n13
    n18 --> n20
    n19 --> n20
    n12 --> n16
    n13 --> n17
    n11 --> n14
```

# ELS_one_central_america

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n21(("ELS_one_central_america"))
    end
    subgraph tier_1["Tier 1"]
        n22{"ELS_beyond_coffee"}
        n23["ELS_state_mining_corporation"]
        n24{"ELS_the_pan_american_highway"}
        n25["ELS_the_peso_centroamericano"]
    end
    subgraph tier_2["Tier 2"]
        n26["ELS_alta_verapaz_oil"]
        n27["ELS_central_american_common_market"]
        n28["ELS_highland_mines"]
        n29["ELS_invite_panama"]
        n30["ELS_nationalize_united_fruit"]
        n31["ELS_panamanian_concessions"]
        n32["ELS_partner_with_united_fruit"]
        n33["ELS_purchase_belize"]
        n34["ELS_revolution_in_panama"]
        n35["ELS_trans_isthmian_railway"]
    end
    subgraph tier_3["Tier 3"]
        n36["ELS_arsenals_of_the_union"]
        n37["ELS_atlantic_rubber_plantations"]
        n38["ELS_central_american_research_institute"]
        n39["ELS_costa_rican_bauxite"]
        n40["ELS_seize_the_panama_canal"]
        n41["ELS_the_canal_for_an_alliance"]
    end
    subgraph tier_4["Tier 4"]
        n42["ELS_survey_the_nicaraguan_canal"]
    end
    subgraph tier_5["Tier 5"]
        n43["ELS_fortify_the_canal"]
    end
    n23 --> n26
    n35 --> n36
    n26 --> n37
    n21 --> n22
    n25 --> n27
    n27 --> n38
    n28 --> n39
    n41 --> n43
    n40 --> n43
    n42 --> n43
    n23 --> n28
    n24 --> n29
    n22 --> n30
    n23 --> n31
    n22 --> n32
    n24 --> n33
    n24 --> n34
    n34 --> n40
    n21 --> n23
    n36 --> n42
    n29 --> n41
    n21 --> n24
    n21 --> n25
    n24 --> n35
    n29 x--x n34
    n30 x--x n32
```

# ELS_state_of_the_nation

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n44{"ELS_state_of_the_nation"}
    end
    subgraph tier_1["Tier 1"]
        n45["ELS_bring_araujo_home"]
        n46["ELS_continue_consilidation"]
        n47["ELS_vengeance_for_la_matanza"]
    end
    subgraph tier_2["Tier 2"]
        n48["ELS_ban_communism"]
        n49["ELS_expand_national_guard"]
        n50["ELS_free_elections"]
        n51["ELS_organize_the_coffee_pickers"]
        n52["ELS_rebuild_the_party_cells"]
        n53["ELS_restore_civil_liberties"]
        n54["ELS_return_of_miguel_marmol"]
    end
    subgraph tier_3["Tier 3"]
        n55["ELS_huelga_de_brazos_caidos"]
        n56["ELS_press_censorship"]
        n57["ELS_restore_the_constitution"]
        n58["ELS_support_the_franquistats"]
        n59["ELS_the_theosophist_president"]
    end
    subgraph tier_4["Tier 4"]
        n60["ELS_ban_elections"]
        n61["ELS_cult_of_personality"]
        n62["ELS_dissolve_the_guardia_nacional"]
        n63{"ELS_expropriate_the_fourteen_families"}
        n64["ELS_international_brigades"]
        n65{"ELS_labor_protections"}
        n66{"ELS_land_reforms"}
        n67["ELS_mysticism_and_militarism"]
        n68{"ELS_public_hospitals"}
        n69{"ELS_public_schools"}
        n70["ELS_stabilise_coffee_economy"]
        n71["ELS_study_civil_war"]
    end
    subgraph tier_5["Tier 5"]
        n72["ELS_aid_for_the_republic"]
        n73["ELS_ban_unions"]
        n74["ELS_central_american_cooperation"]
        n75["ELS_coffee_cooperatives"]
        n76["ELS_collectivize_the_fincas"]
        n77["ELS_peoples_militias"]
        n78["ELS_protect_coffee_oligarchy"]
        n79["ELS_secret_police"]
        n80["ELS_state_serves_military"]
        n81["ELS_strengthen_the_republic"]
    end
    subgraph tier_6["Tier 6"]
        n82["ELS_civil_service_reform"]
        n83["ELS_expand_the_militias"]
        n84["ELS_military_technical_academy"]
        n85["ELS_regional_development"]
        n86["ELS_repudiate_the_1922_loan"]
        n87["ELS_solidarity_until_victory"]
        n88["ELS_support_the_republicans"]
        n89{"ELS_trade_deals"}
    end
    subgraph tier_7["Tier 7"]
        n90["ELS_anti_corruption_legislation"]
        n91["ELS_central_american_customs_union"]
        n92["ELS_independent_judiciary"]
        n93["ELS_join_allies"]
        n94["ELS_join_axis"]
        n95["ELS_joint_military_exercises"]
        n96{"ELS_national_literacy_campaign"}
        n97{"ELS_nationalize_healthcare"}
        n98["ELS_neutrality_above_all"]
        n99{"ELS_restore_the_tierras_comunales"}
        n100["ELS_spanish_refugees"]
    end
    subgraph tier_8["Tier 8"]
        n101["ELS_central_american_defense_pact"]
        n102["ELS_defend_the_hemisphere"]
        n103["ELS_settle_the_bolson_dispute"]
        n104["ELS_spread_the_revolution"]
        n105["ELS_the_moscow_line"]
        n106["ELS_trade_and_investment_commission"]
        n107["ELS_university_of_el_salvador"]
    end
    subgraph tier_9["Tier 9"]
        n108["ELS_civilian_controlled_military"]
        n109["ELS_fund_the_revolutionary_cells"]
        n110["ELS_shared_foreign_policy"]
        n111["ELS_smash_reaction_in_the_isthmus"]
        n112["ELS_soviet_industrial_aid"]
        n113["ELS_welfare_expansion"]
    end
    subgraph tier_10["Tier 10"]
        n114["ELS_against_the_dictators"]
        n115["ELS_central_american_revolutionary_front"]
        n116["ELS_draft_federal_constitution"]
        n117["ELS_soviet_military_mission"]
        n118["ELS_the_caribbean_revolution"]
    end
    subgraph tier_11["Tier 11"]
        n119["ELS_morazans_sword"]
        n120["ELS_proclaim_the_union"]
        n121["ELS_revolution_in_mexico"]
        n122["ELS_salvadoran_five_year_plan"]
    end
    subgraph tier_12["Tier 12"]
        n123["ELS_strike_the_capitalist"]
    end
    n108 --> n114
    n113 --> n114
    n64 --> n72
    n82 --> n90
    n46 --> n48
    n56 --> n60
    n70 --> n73
    n44 --> n45
    n65 --> n74
    n68 --> n74
    n69 --> n74
    n66 --> n74
    n85 --> n91
    n95 --> n101
    n91 --> n101
    n109 --> n115
    n81 --> n82
    n106 --> n108
    n63 --> n75
    n63 --> n76
    n44 --> n46
    n59 --> n61
    n93 --> n102
    n55 --> n62
    n110 --> n116
    n46 --> n49
    n77 --> n83
    n55 --> n63
    n45 --> n50
    n104 --> n109
    n54 --> n55
    n52 --> n55
    n51 --> n55
    n82 --> n92
    n55 --> n64
    n89 --> n93
    n89 --> n94
    n85 --> n95
    n57 --> n65
    n57 --> n66
    n80 --> n84
    n116 --> n119
    n59 --> n67
    n86 --> n96
    n86 --> n97
    n89 --> n98
    n47 --> n51
    n62 --> n77
    n48 --> n56
    n115 --> n120
    n70 --> n78
    n57 --> n68
    n57 --> n69
    n47 --> n52
    n74 --> n85
    n76 --> n86
    n75 --> n86
    n45 --> n53
    n53 --> n57
    n50 --> n57
    n86 --> n99
    n47 --> n54
    n118 --> n121
    n117 --> n122
    n61 --> n79
    n94 --> n103
    n101 --> n110
    n105 --> n111
    n104 --> n111
    n72 --> n87
    n105 --> n112
    n112 --> n117
    n88 --> n100
    n99 --> n104
    n97 --> n104
    n96 --> n104
    n59 --> n70
    n67 --> n80
    n65 --> n81
    n68 --> n81
    n69 --> n81
    n66 --> n81
    n121 --> n123
    n58 --> n71
    n49 --> n58
    n81 --> n88
    n74 --> n88
    n111 --> n118
    n99 --> n105
    n97 --> n105
    n96 --> n105
    n48 --> n59
    n49 --> n59
    n92 --> n106
    n73 --> n89
    n78 --> n89
    n90 --> n107
    n44 --> n47
    n107 --> n113
    n45 x--x n46
    n45 x--x n47
    n74 x--x n81
    n75 x--x n76
    n46 x--x n47
    n93 x--x n94
    n93 x--x n98
    n94 x--x n98
    n104 x--x n105
```

# ELS_the_coffee_fleet

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n124(("ELS_the_coffee_fleet"))
    end
    subgraph tier_1["Tier 1"]
        n125["ELS_coastal_submarines"]
        n126["ELS_escort_destroyers"]
        n127["ELS_merchant_marine"]
    end
    subgraph tier_2["Tier 2"]
        n128["ELS_escuela_naval"]
        n129["ELS_mine_the_gulf_of_fonseca"]
        n130["ELS_port_of_acajutla"]
    end
    subgraph tier_3["Tier 3"]
        n131["ELS_destroyers_for_the_coast"]
        n132["ELS_protect_the_trade_routes"]
        n133["ELS_submarine_flotilla"]
    end
    subgraph tier_4["Tier 4"]
        n134["ELS_commission_a_flagship"]
    end
    n124 --> n125
    n131 --> n134
    n132 --> n134
    n133 --> n134
    n128 --> n131
    n124 --> n126
    n126 --> n128
    n124 --> n127
    n125 --> n129
    n127 --> n130
    n130 --> n132
    n129 --> n133
```
