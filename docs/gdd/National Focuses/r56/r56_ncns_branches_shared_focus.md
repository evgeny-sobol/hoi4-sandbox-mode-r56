# CHI_republic_of_china_navy

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n1{"CHI_republic_of_china_navy"}
    end
    subgraph tier_1["Tier 1"]
        n2["CHI_deny_the_enemy"]
        n3["CHI_develop_northern_naval_logistics"]
        n4["CHI_develop_southern_naval_logistics"]
        n5["CHI_dominate_the_enemy"]
        n6["CHI_foreign_acquisition"]
    end
    subgraph tier_2["Tier 2"]
        n7["CHI_concerted_push"]
        n8["CHI_fund_the_naval_air_establishment"]
        n9{"CHI_heavy_ship_research"}
        n10["CHI_local_alloy_commission"]
        n11["CHI_navy_spooks"]
        n12["CHI_promote_admiral"]
        n13{"CHI_strike_from_below"}
    end
    subgraph tier_3["Tier 3"]
        n14["CHI_battleship_focus"]
        n15["CHI_coastal_defence"]
        n16["CHI_defend_our_coasts"]
        n17["CHI_early_detections"]
        n18["CHI_heavy_cruiser_focus"]
        n19["CHI_long_range"]
        n20["CHI_mobile_bases"]
    end
    subgraph tier_4["Tier 4"]
        n21["CHI_long_range_screens"]
        n22["CHI_naval_separate_defense_plan"]
        n23["CHI_the_seas_of_tomorrow"]
    end
    n9 --> n14
    n13 --> n15
    n3 --> n7
    n4 --> n7
    n8 --> n16
    n1 --> n2
    n1 --> n3
    n1 --> n4
    n1 --> n5
    n8 --> n17
    n1 --> n6
    n2 --> n8
    n9 --> n18
    n5 --> n9
    n3 --> n10
    n4 --> n10
    n13 --> n19
    n14 --> n21
    n18 --> n21
    n20 --> n21
    n15 --> n21
    n19 --> n21
    n9 --> n20
    n20 --> n22
    n5 --> n11
    n2 --> n12
    n5 --> n12
    n2 --> n13
    n14 --> n23
    n18 --> n23
    n20 --> n23
    n15 --> n23
    n19 --> n23
    n14 x--x n18
    n15 x--x n19
    n2 x--x n5
```

# CHI_rocaf

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n24{"CHI_rocaf"}
    end
    subgraph tier_1["Tier 1"]
        n25["CHI_bring_the_war_home"]
        n26["CHI_controlling_our_skies"]
        n27["CHI_open_afamf_plants"]
        n28["CHI_projecting_power"]
        n29{"CHI_reorganise_the_central_armys_academy_aviation_corps"}
    end
    subgraph tier_2["Tier 2"]
        n30["CHI_SINAW_primacy"]
        n31["CHI_an_appropriate_design"]
        n32["CHI_camco_primacy"]
        n33["CHI_formalise_training_regime"]
        n34["CHI_interception_detection"]
        n35{"CHI_strike_at_what_is_weak"}
    end
    subgraph tier_3["Tier 3"]
        n36["CHI_a_wind_that_rises_in_the_daytime_lasts_long"]
        n37["CHI_but_a_night_breeze_soon_falls"]
        n38["CHI_conserve_our_pilots"]
        n39["CHI_effectivize_ground_crew_usage"]
        n40["CHI_focus_on_positional_advantage"]
    end
    subgraph tier_4["Tier 4"]
        n41["CHI_coordinate_with_the_army"]
        n42["CHI_escort_efficiency"]
    end
    subgraph tier_5["Tier 5"]
        n43["CHI_VTOL_experiments"]
        n44["CHI_officialize_the_rocaf"]
    end
    subgraph tier_6["Tier 6"]
        n45["CHI_focus_on_the_Tianlong_project"]
        n46["CHI_hongxiang_force"]
        n47["CHI_initiate_the_sky_projects"]
    end
    n29 --> n30
    n32 --> n43
    n30 --> n43
    n41 --> n43
    n35 --> n36
    n28 --> n31
    n26 --> n31
    n24 --> n25
    n35 --> n37
    n29 --> n32
    n33 --> n38
    n26 --> n38
    n24 --> n26
    n40 --> n41
    n39 --> n41
    n34 --> n39
    n37 --> n42
    n36 --> n42
    n34 --> n40
    n44 --> n45
    n29 --> n33
    n44 --> n46
    n44 --> n47
    n26 --> n34
    n41 --> n44
    n42 --> n44
    n24 --> n27
    n24 --> n28
    n24 --> n29
    n28 --> n35
    n30 x--x n32
    n36 x--x n37
    n26 x--x n28
```
