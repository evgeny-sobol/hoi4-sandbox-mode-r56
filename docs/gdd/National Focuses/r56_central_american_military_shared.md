# CENAM_armies_of_the_isthmus

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n1{"CENAM_armies_of_the_isthmus"}
    end
    subgraph tier_1["Tier 1"]
        n2["CENAM_arms_from_abroad"]
        n3{"CENAM_escuela_militar"}
        n4["CENAM_german_military_mission"]
        n5["CENAM_rural_reserves"]
        n6["CENAM_soviet_military_mission"]
        n7["CENAM_us_military_mission"]
    end
    subgraph tier_2["Tier 2"]
        n8["CENAM_army_road_battalions"]
        n9["CENAM_canal_zone_training"]
        n10["CENAM_loyal_army"]
        n11["CENAM_mausers_from_germany"]
        n12["CENAM_professional_army"]
        n13["CENAM_red_army_doctrine"]
        n14["CENAM_standardize_the_rifle"]
        n15["CENAM_tropical_medicine"]
    end
    subgraph tier_3["Tier 3"]
        n16["CENAM_fighters_of_the_sierra"]
        n17["CENAM_jungle_columns"]
        n18["CENAM_pack_artillery"]
        n19["CENAM_the_general_staff"]
        n20["CENAM_trucks_for_the_army"]
    end
    subgraph tier_4["Tier 4"]
        n21["CENAM_field_maneuvers"]
        n22["CENAM_light_tanks_for_the_isthmus"]
        n23["CENAM_mountain_guns"]
        n24["CENAM_mule_trains"]
    end
    subgraph tier_5["Tier 5"]
        n25["CENAM_escuela_superior_de_guerra"]
        n26["CENAM_machete_and_rifle"]
    end
    n1 --> n2
    n2 --> n8
    n7 --> n9
    n1 --> n3
    n21 --> n25
    n19 --> n21
    n17 --> n21
    n15 --> n16
    n1 --> n4
    n15 --> n17
    n18 --> n22
    n20 --> n22
    n3 --> n10
    n24 --> n26
    n19 --> n26
    n4 --> n11
    n16 --> n23
    n18 --> n23
    n17 --> n24
    n16 --> n24
    n14 --> n18
    n3 --> n12
    n6 --> n13
    n1 --> n5
    n1 --> n6
    n2 --> n14
    n12 --> n19
    n10 --> n19
    n5 --> n15
    n8 --> n20
    n1 --> n7
    n4 x--x n6
    n4 x--x n7
    n10 x--x n12
    n6 x--x n7
```
