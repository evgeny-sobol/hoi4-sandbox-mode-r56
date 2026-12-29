<!-- source: bc3e20bd48e725a359235d89770b299217c948eb -->
# Common blocks - RU

## `ai_will_do` - RU

### Basic modifiers - RU

**Каждый** national focus:
```
    ai_will_do:
      +modifier:
        $ai_sandbox_modifier()
```

Каждый **root** в дереве нацфокусов:
```
      +modifier:
        $root_modifier()
```

**Взаимоисключающие** фокусы, которые:
- реально доступны одновременно (`N` - число конкурентных, а не размер списка `mutually_exclusive`)
- **опциональны** (доктрина, MIC, "улучшить истребители против бомбардировщиков"), а не политический или сюжетный бит
- еще не разбиты весами популярности партий
- еще не разбиты Tyranny-факторами (развилка "репрессии против реформ")
- еще не гейтятся `available`-проверкой популярности партии `> 0.5`
- еще не гейтятся конфликтующими проверками `has_government` (разные правящие идеологии одновременно не встречаются)
- **ни у одного** из конкурентных вариантов нет `FOCUS_FILTER_POLITICAL` или `FOCUS_FILTER_POLITICAL_CHARACTER` в `search_filters` (если хоть у одного сиблинга есть любой из фильтров - убрать `$crossroad_modifier` со всей эксклюзивной группы, например `GER_heed_von_neuraths_concerns` / `GER_reorganize_the_wehrmacht`)
```
      +modifier:
        $crossroad_modifier(N)
```

**Crossroad- и MIC-факторы в живой арке сценария**: в свободной игре crossroad-фактор делает так, что N вариантов весят как один фокус, а `$ai_mic_modifier()` понижает вес фокуса, пока world tension низкий. Любой из них может погасить буст сценария и отдать победу другой ветке дерева. Поэтому на каждом фокусе, нужном подключенной арке, `build_scenario_catalog.py` дописывает под фактором `$unless_drives_arc(арка)` или `$unless_drives_arc_variant(арка, вариант)`: фактор не действует, пока страна ведет эту арку (этот вариант). Нужными считаются фокусы пути, их единственные пререквизиты и все альтернативы OR-группы, выбор в которой путь оставляет открытым; suppressed-фокус альтернативой не считается, и альтернатива, без которой обходится любой маршрут, не нужна. Военные веса военного фокуса остаются ("War or no war", оценка сил): они удерживают от цели войны, которой агрессор по слабости не сможет воспользоваться. Вне арки веса не меняются. Эти строки не пишутся руками; `--check` падает, если строка пропущена или устарела.

`$ai_sandbox_modifier()` - это `factor(0)` **и** `add(40)` в **одном** блоке `modifier`. Не разносить их по модификаторам: движок перемножает каждый `factor` в итоговый вес, так что отдельно стоящий `factor(0)` оставляет фокус на 0 в aiview даже после сработавшего позже `add(40)`. Чтобы гейтить корень на завершенный политический фокус, положить `factor(0)` + `add(N)` в один модификатор с триггером `has_completed_focus`, а отдельный `factor(0)` - только в комплементарный случай `NOT`.

### Party-popularity modifiers - RU

Взвешивать фокус через `mtth:democracy_factor`, `mtth:monarchy_factor`, `mtth:communism_factor` и/или `mtth:fascism_factor`, когда выбор ИИ - **политический путь**: опции стоят за разные правящие идеологии или партийные constituency. 

Эти факторы **не** использовать для доктринальных, MIC- или чисто дипломатических развилок.

Если `available` уже требует партию выше 50% (`democratic > 0.5`, `neutrality > 0.5`, `communism > 0.5` или `fascism > 0.5`), пропустить и `$crossroad_modifier`, и party-popularity фактор: игра уже отфильтровала выбор.

То же верно, когда эксклюзивные опции требуют разные правящие идеологии (`has_government`): они никогда не конкурентны, так что `$crossroad_modifier` не нужен, а party-popularity фактор под ту же идеологию ничего не добавляет.

**Неконституционные** фокусы смены правительства ("захватить власть", "запретить партию", "приостановить выборы", путчи) получают `$ai_high_tyranny_tilt()` из "Domestic-politics modifiers", чтобы деспоты предпочитали путч, а либералы ждали бюллетень. Задуманный Authoritarian-обход популярностного гейта (`docs/gdd/Tyranny System.md`, "Gating focuses by band") **отложен**: проверки популярности живут в ванильных блоках `available`, а include умеет только дописывать условия в существующий блок, а не оборачивать ванильное условие в `OR`. Не пытаться эмулировать через `+available:`; ждать replace-возможности в компиляторе.

Назначить каждой опции поддерживающие ее партии.

Отмасштабировать доли, чтобы эксклюзивный сет суммировался в `N` (каждая опция в среднем весит как синглтон). Убрать `$crossroad_modifier`.

**Непересекающиеся** партийные наборы (ни одна партия не поддерживает больше одной опции): сумма поддерживающих факторов, умножить на `N`:

```
      +modifier:
        f = (mtth:democracy_factor + mtth:communism_factor) * 2
        factor(f)
        is_sandbox_mode_on()
```

```
      +modifier:
        f = (mtth:monarchy_factor + mtth:fascism_factor) * 2
        factor(f)
        is_sandbox_mode_on()
```

**Пересекающиеся** партийные наборы (одна и та же партия поддерживает больше одной опции): поддерживающие партии в числитель; в знаменателе посчитать каждую партию по разу за каждую claiming ее опцию; умножить на `N`:

```
      +modifier:
        f = (mtth:democracy_factor + mtth:communism_factor) /
          (mtth:democracy_factor + 2 * mtth:monarchy_factor + mtth:communism_factor + mtth:fascism_factor) * 3
        factor(f)
        is_sandbox_mode_on()
```

Фокус, только **клонящий** к партии, без раздела развилки, использует boost вместо доли. Не добавлять `$crossroad_modifier` на тот же эксклюзивный сет: `1 + factor` и так на синглтон-весе или выше.

```
      +modifier:
        f = 1 + mtth:communism_factor
        factor(f)
        is_sandbox_mode_on()
```

### Diplomacy modifiers - RU

**Кооперация** - схема любого фокуса, который идет навстречу партнеру или помогает ему (пакт, торговля, договор, инвестиции, помощь, дружественное правительство), а не только фокуса, ведущего к альянсу. Чем лучше ИИ относится к партнеру, тем охотнее берет фокус; фокус, сближающий с одним партнером за счет другого, взвешивает только партнера; фокус без партнера opinion не взвешивает.

**Кооперация** с *одной* страной. Ривалы (`docs/gdd/Rivals System.md`) блокируют кооперацию: гейт в `available` использует `$not_rival_of_PREV($TAG)` - `$is_rival_of()` (в войне, или любая сторона держит другую в `rivals[]`), обернутый в `country_exists`-гейт для безопасности алиасов тегов - а вес ИИ зануляется, когда цель в нашем `rivals[]`. Ривальские opinion-модификаторы (-20/-10) уже снижают `$ai_cooperation_modifier`, так что отдельный rivalry-фактор здесь не нужен.
```
    available:
      $not_rival_of_PREV($TAG)
    ai_will_do:
      +modifier:
        $ai_cooperation_modifier($TAG)
      +modifier:
        factor(0)
        $TAG in rivals[]
        is_sandbox_mode_on()
```
Использовать `+available:`, если у ванильного фокуса нет блока `available`.

**Кооперация** с *двумя* странами:
```
    available:
      $not_rival_of_PREV($TAG1)
      $not_rival_of_PREV($TAG2)
    ai_will_do:
      +modifier:
        cooperation = 1 + ($opinion_factor($TAG1) + $opinion_factor($TAG2)) / 2
        factor(cooperation)
        is_sandbox_mode_on()
      +modifier:
        factor(0)
        or:
          $TAG1 in rivals[]
          $TAG2 in rivals[]
        is_sandbox_mode_on()
```

**Исключение: умиротворение и примирение.** У фокуса, смысл которого - умиротворить опасного соседа или помириться с ним, **нет** rival-гейта и **нет** `factor(0)`, только cooperation-фактор: ривал и есть та страна, ради которой такой фокус нужен. Решать по назначению фокуса (название, описание, награда) и держать группу узкой; обычный торговый или союзный фокус в нее не входит. Группа:

| Фокус                                                                | Партнер |
|----------------------------------------------------------------------|---------|
| `LIT_appease_nazis`, `POL_seek_accommodation_with_germany`           | GER     |
| `HOL_cave_to_the_germans`, `ENG_noninterference_treaty_with_germany` | GER     |
| `LIT_appease_soviets`, `POL_seek_accommodation_with_USSR`            | SOU     |
| `ROM_a_deal_with_the_devil`                                          | SOV     |
| `HOL_cave_to_the_british`                                            | ENG     |
| `YUG_slovenia_for_support`                                           | ITA     |
| `BUL_the_salonika_agreement`                                         | GRE     |
| `BUL_treaty_of_perpetual_friendship`                                 | YUG     |
| `XIC_discussions_in_luochuan`                                        | PRC     |

**Исключение: арка Санации.** Пока Польша ведет свою арку санационного реваншизма (`sandbox_is_sanation_arc_aggressor`), у `POL_align_with_the_west` в `_sandbox-r56` нет ни гейта на ривала, ни `factor(0)`: это единственный путь варианта A к `POL_lithuanian_annexation`, а FRA или ENG часто годами остаются ривалом Польши. Вес кооперации остается.

**Кооперация** с *тремя и больше* странами (приглашения строительства фракций вроде `USA_hemisphere_defense`, `ITA_south_american_alliances`, `GER_safeguard_the_baltic`, `SOV_our_slavic_commitments`): **без** rival-гейта и **без** `factor(0)`. Национальных ривалов набирают из соседей и своего континента, так что при многих приглашенных один из них почти всегда ривал, и гейт запретит фокус навсегда и игроку, и ИИ. Оставить только усредненный cooperation-фактор; ривальские opinion-модификаторы его тянут вниз, а ИИ самого ривала отклоняет альянс (`alliance -200`).
```
    ai_will_do:
      +modifier:
        cooperation = 1 + ($opinion_factor($TAG1) + $opinion_factor($TAG2) +
          $opinion_factor($TAG3)) / 3
        factor(cooperation)
        is_sandbox_mode_on()
```

**Война или нет войны.** War goal гейт и военные веса (war support, антагонизм, rivalry, предательство) положены фокусу, чья награда приносит войну. У мирного фокуса нет ни того, ни другого: он берет cooperation-схему к своему партнеру или обходится без дипломатического модификатора, если партнера нет. Награда, враждебная без war goal (claim, аннексия, эмбарго, осуждение, поддержка врага, открытое решение на войну, партнер, который может объявить нам войну), под это правило не подпадает и остается как есть. `check_acceptance_static.py` (проверка 15) читает каждую награду и падает на war goal гейте или военном весе там, где войны нет; в `NO_WAR_EXEMPT` перечислены с причинами враждебные награды и войны, которых разбор не видит. Награда с `will_lead_to_war_with` считается войной. Rival-гейт проверка не смотрит.

**Своя иерархия - не друг.** Игра считает субъекта, сюзерена и соседнего субъекта того же сюзерена союзниками. Для фокуса они не друзья (решено 2026-12-26): никто из них не закрывает военный фокус ни при какой чести, и ИИ не считает нападение на них предательством. Это часть общего правила, поэтому оно действует для всех военных фокусов:
- `wargoal_allowed_for` пропускает для них всю проверку (`sandbox_is_hierarchy_of_PREV` / `_ROOT`, THIS = цель), поэтому ни одна невыполненная строка их не называет.
- `is_friend_of_PREV` и `is_betrayal_target_of_ROOT` для них ложны. Вес, читающий владельцев из списка, использует `is_foreign_friend_of_ROOT`, а не `is_friend_of_ROOT`; `check_acceptance_static.py` (проверка 17) на этом падает.
- Важно только отношение к стране фокуса: субъект другого члена нашего альянса остается союзником. Члены альянса, гарантируемые страны и партнеры по пакту вне иерархии по-прежнему защищены полосами чести.
- Читатели, не являющиеся фокусами, по-прежнему считают иерархию друзьями: решение о поводе к войне против соперника (`sandbox_can_PREV_press_casus_on_THIS`), штраф чести за оправдание войны, обновление соперничества и скореры соперников.
- Собственные условия фокусов из игры не меняются, поэтому сюзерен все еще может закрыть фокус, требующий, чтобы мы были вне его альянса, например `PHI_traitors_back_home` (USA), `SAF_get_rid_of_the_british` (ENG, Rt56), `PAL_avenge_sykes_picot` (ENG не должна быть союзником PAL, Rt56) и `RAJ_nothing_personal` (хотя бы одна из ENG, AST, BRM, SAF, CAN и NZL не должна быть ни нашим субъектом, ни в нашем альянсе).

**Веса по отношению к своей иерархии.** У враждебного без casus belli фокуса, цель которого - один из этих трех (он аннексирует своего или соседнего субъекта либо освобождает от сюзерена), гейта нет. Для своего субъекта нет и war support, антагонизма и rivalry: земля и так наша; по отношению к сюзерену они остаются, потому что он может ответить войной, и по отношению к соседнему субъекту тоже остаются. Если тот же фокус может затронуть и страну вне иерархии, `sandbox_is_outside_hierarchy_of_PREV` (THIS = цель) оставляет эти веса только для такого случая. Он проверяет отношение, а не тег:
```
    available:
      INS->can_PREV_get_wargoal_on_THIS()
    ai_will_do:
      +modifier:
        $ai_antagonism_modifier($INS)
        $INS->sandbox_is_outside_hierarchy_of_PREV()
      +modifier:
        $ai_betrayal_modifier_vs($INS)
```

| Фокус                                                                      | Цель               | Гейт и веса                             |
|----------------------------------------------------------------------------|--------------------|-----------------------------------------|
| `CZE_integrate_lost_territories`, `MEX_focus_redeem_aztlan`                | свой субъект       | гейта нет                               |
| `POL_the_national_commonwealth`, `GRE_making_use_of_our_islands` (vanilla) | свой субъект       | гейта нет                               |
| `MAN_tsr_the_new_beiyang_government`, `MAN_tsr_zhao_shangzhis_coup`        | свой субъект       | гейта нет                               |
| `MAN_tsr_vassalize_mengukuo`, `MAN_vassalize_mengukuo`                     | соседний субъект   | гейта нет                               |
| `AST_under_the_rule_of_canberra`                                           | субъекты ENG       | гейта нет                               |
| `POL_com_independence`, `POL_declare_independence`                         | свой сюзерен       | гейта нет                               |
| `RAJ_swaraj`                                                               | ENG                | гейт; веса к ENG остаются               |
| `HOL_continue_the_war_in_batavia`, `..._taog`                              | INS                | гейт; веса, пока INS вне нашей иерархии |
| `LIT_POL_union`, `LIT_restore_order`                                       | POL                | гейт; веса, пока POL вне нашей иерархии |
| `GRE_making_use_of_our_islands` (Rt56)                                     | CYP                | гейт; веса, пока CYP вне нашей иерархии |
| `EST_form_scandinavia`                                                     | NOR, SWE, DEN, FIN | FIN - член альянса, не субъект          |

Фокусы, ведущие к войне против **друга** (союзник, гарант или партнер по пакту о ненападении вне своей иерархии; `is_friend_of_PREV`), - это **betrayal-фокусы**. Никогда не гейтить их напрямую через `is_honored_leader(no)`: он игнорирует Honor-тиры. Два макроса в `macros.hml` несут AI-сторону (`docs/gdd/Honor System.md`, "AI weighting"); фактор - `clamp((25 - honor) / 125, 0, 1)`, так что Treacherous-ИИ предает на полном весе, а Inglorious-ИИ около 25 - почти никогда. Фокус, чьи цели не друзья, не затрагивается, потому что триггер падает и модификатор не применяется:
```
macro ai_betrayal_modifier():
  betrayal = clamp((25 - honor) / 125, 0, 1)
  factor(betrayal)
  is_sandbox_mode_on()

macro ai_betrayal_modifier_vs(_tag_):
  $ai_betrayal_modifier()
  country_exists(_tag_)
  _tag_->is_friend_of_PREV()
```

Сам Honor-штраф никогда не пишется в блоке фокуса. Ванильные фокусы снимают пакты своим `diplomatic_relation`, который include заменить не может; -50 charged by `on_declare_war` через недельный снимок и 6-месячное dropped-obligation окно (`docs/gdd/Honor System.md`, "Honor losses"). Только sandbox-авторские фокусы, снимающие пакт, используют `$break_non_aggression_pact_with($TAG)`, который применяет `$add_honor(-50)` напрямую. Войны на гарантируемые страны и выходы из фракций аналогично charged by on_actions.

**Антагонизм** с *одной* страной (для фокуса, ведущего к войнам). `can_PREV_get_wargoal_on_THIS` тирирован по Honor (см. `docs/gdd/Honor System.md`): NAP требует Inglorious или хуже, гарантия - Dishonorable или хуже, союзник по фракции - Treacherous; не-друг разрешен всегда, как и сама страна, ее субъекты, ее сюзерен и соседние субъекты.
```
    available:
      $TAG->can_PREV_get_wargoal_on_THIS()
    ai_will_do:
      +modifier:
        $ai_war_support_modifier()
      +modifier:
        $ai_antagonism_modifier($TAG)
      +modifier:
        $ai_rivalry_modifier($TAG)
      +modifier:
        $ai_betrayal_modifier_vs($TAG)
```
Использовать `+available:`, если у ванильного фокуса нет блока `available`.

`$ai_rivalry_modifier($TAG)` (`docs/gdd/Rivals System.md`, "National focuses") - это `factor(1 + rivalry_vs / 50)`, где `rivalry_vs` - максимальный `rivalry` по нашим слотам с `TAG` (0 для не-ривала): x1 для stranger, x2 для ривала на 50, x3 на Feud. Стоит рядом, а не вместо `$ai_antagonism_modifier`: ривальские opinion-модификаторы уже поднимают antagonism, а rivalry-фактор добавляет интенсивность, которую opinion выразить не может.

**Антагонизм** с *несколькими* странами:
```
    available:
      $TAG1->can_PREV_get_wargoal_on_THIS()
      $TAG2->can_PREV_get_wargoal_on_THIS()
    ai_will_do:
      +modifier:
        $ai_war_support_modifier()
      +modifier:
        antagonism = 1 - ($opinion_factor($TAG1) + $opinion_factor($TAG2)) / 2
        factor(antagonism)
        is_sandbox_mode_on()
      +modifier:
        $ai_rivalry_modifier_max($TAG1, $TAG2)
      +modifier:
        $ai_betrayal_modifier()
        or:
          $TAG1->is_friend_of_PREV()
          $TAG2->is_friend_of_PREV()
```
Использовать `+available:`, если у ванильного фокуса нет блока `available`. `$ai_rivalry_modifier_max` берет максимальный `rivalry` по обеим целям, так что фокус против одного ривала и одного stranger весит как фокус против одного ривала.

**Антагонизм** с *тремя и больше* странами: макросы фиксированной арности, так что расписать тот же модификатор по одной строке `$rivalry_vs_into($TAG)` на цель (макрос только поднимает `rivalry_vs`, так что строки складываются):
```
      +modifier:
        rivalry_vs = 0
        $rivalry_vs_into($TAG1)
        $rivalry_vs_into($TAG2)
        $rivalry_vs_into($TAG3)
        f = 1 + rivalry_vs / 50
        factor(f)
        is_sandbox_mode_on()
```
Каждый `$ai_antagonism_modifier` и каждый мультитаргетный блок `antagonism = ...` должен иметь рядом rivalry-модификатор, общие деревья (`*_shared`, `*_joint`, `TSR_*`) включены.

**Антагонизм** с *владельцами перечисленных стейтов* (страны - не фиксированные теги). Еженедельный `update_<TAG>_national_focuses()` хранит **по одному владельцу на стейт** (одна и та же страна может встретиться несколько раз, так что тултип фокуса называет каждого владельца стейта). AI-фактор усредняет только уникальных владельцев-чужих. Затем фокус использует эти слоты как `SOV_the_rightful_heir_to_the_empire` / `GER_demand_slovenia`:

```
    available:
      var:focus_targets[0]->can_PREV_get_wargoal_on_THIS()
      var:focus_targets[1]->can_PREV_get_wargoal_on_THIS()
    ai_will_do:
      +modifier:
        $ai_war_support_modifier()
      +modifier:
        factor(focus_antagonism)
        is_sandbox_mode_on()
      +modifier:
        $ai_betrayal_modifier()
        any_other_country:
          THIS in ROOT.focus_targets[]
          is_foreign_friend_of_ROOT()
```

Если возможен только один владелец, достаточно одного `var:focus_targets[0]->can_PREV_get_wargoal_on_THIS()`. Использовать `+available:`, если у ванильного фокуса нет блока `available`. State-owner фокусы учитывают rivalry только через opinion; rivalry-фактор по динамическим целям - follow-up (`docs/gdd/Rivals System.md`, "Out of scope").

**ID стейтов у каждого мода свои.** Rt56 заменяет `history/states` и отдает часть ванильных ID другим землям, поэтому updater-ы в core не называют ни одного стейта: каждый вызывает `$sandbox_states_<list>()` - макрос из собственного `common/sandbox_state_lists.hml` мода, который не синхронизируется. В `_sandbox` там ванильные ID; в `_sandbox-r56` - то, что берет награда Rt56-фокуса (claim и core без war goal не считаются). Include проверяет ровно по одному `var:<list>_targets[i]` на элемент, поэтому список и его гейт меняются вместе; длины в двух модах могут различаться. `check_acceptance_static.py` проверяет ID (проверка 10) и число проверок в гейте (проверка 11). Файл должен сортироваться после `macros.hml`, чей `add_state_owner_to_targets` он вызывает.

**Антагонизм** с *владельцами перечисленных стейтов, проверяемыми прямо в стейте* (без списка владельцев). Фокусу на перечисленные стейты не нужен еженедельный апдейт: владелец проверяется прямо в скопе стейта, по одной строке на стейт. Внутри `PREV` - это стейт, поэтому гейт - `sandbox_can_ROOT_get_wargoal_on_THIS` (то же правило, что у `can_PREV_get_wargoal_on_THIS`, одно тело в `macros.hml`; ванильный `can_ROOT_get_wargoal_on_THIS` - другая, более узкая проверка, и он остается как есть). Тултип при этом называет блокирующего владельца:
```
    available:
      856->owner->sandbox_can_ROOT_get_wargoal_on_THIS()
      857->owner->sandbox_can_ROOT_get_wargoal_on_THIS()
    ai_will_do:
      +modifier:
        $ai_war_support_modifier()
      +modifier:
        $ai_betrayal_modifier()
        or:
          856->owner->is_betrayal_target_of_ROOT()
          857->owner->is_betrayal_target_of_ROOT()
```
Антагонизма и rivalry здесь нет: для таких фокусов ИИ не сравнивает ни силу, ни opinion. Если награда целится в контроллера, использовать `controller`. Если награда пропускает часть стран (`NOT = { is_subject_of = ROOT }` и подобное), это условие повторяется: триггер `sandbox_war_gate_*` выполняет гейт под ним, а `sandbox_war_betray_*` добавляет его в проверку предательства. Списки владельцев выше остаются для фокусов, которые их уже используют.

**Антагонизм** с *открытым множеством* (все страны, подходящие под условие: континент, идеология, соседи, core-стейты). Фокус закрыт, когда одна из его текущих целей - друг, которого диапазон Honor атаковать не позволяет. ИИ берет военную поддержку и, когда текущая цель - друг, фактор предательства: ни антагонизма, ни rivalry. Гейт задает условие награды каждой стране:
```
# common/scripted_triggers/99_sandbox_war_targets.hsl
sandbox_war_target_<focus>:          # THIS = candidate, the reward limit
  capital_scope:
    is_on_continent(europe)
  has_government(fascism)

sandbox_war_open_<focus>:
  custom_trigger_tooltip:
    tooltip(sandbox_war_target_friend_tt)
    all_other_country:
      OR:
        can_PREV_get_wargoal_on_THIS()
        not sandbox_war_target_<focus>()

sandbox_war_friend_<focus>:
  any_other_country:
    is_betrayal_target_of_ROOT()
    sandbox_war_target_<focus>()

# the focus include
    available:
      sandbox_war_open_<focus>()
    ai_will_do:
      +modifier:
        $ai_war_support_modifier()
      +modifier:
        $ai_betrayal_modifier()
        sandbox_war_friend_<focus>()
```
- Триггер цели повторяет limit награды. Если ветка награды выполняется только при условии, то же условие стоит перед ее гейтом (`sandbox_war_guard_*`).
- Следовать итератору: `all_neighbor_country` для `every_neighbor_country`. Внутри `ENG = {}` гейт использует `sandbox_can_ROOT_get_wargoal_on_THIS`, потому что `PREV` там - `ENG`.
- `tooltip(...)` обязателен: без него невыполненная строка печатает сырое условие.
- Блоки вынесены в скриптовые триггеры, потому что `.include` читает строку `name:` как путь внутрь существующего блока.
- Если сама награда пропускает все виды друзей (союзник, гарантируемый, пакт о ненападении), гейт не ставится.
- Своя иерархия проходит любой гейт, поэтому у награды, пропускающей членов альянса, гарантируемых и партнеров по пакту, гейту некого блокировать.
- Множество - это все, кого награда атакует в итоге: через события (требование с casus belli при отказе), скриптовые эффекты и массивы так же, как в самом фокусе. Где награда атакует фиксированный тег, пока он существует, и открытое множество иначе, каждый гейт стоит под своим условием.
- Исключение: награда или ее ветка, которая только предлагает что-то своим союзникам или субъектам и дает casus belli при отказе, гейта не получает (`BUL_the_unification_of_the_balkans`, ветка субъекта в `GER_fate_of_czechoslovakia`). Если тот же фокус еще и дает casus belli сразу (`EST_baltic_unification`, `PRC_allow_autonomous_regions`), его гейт и веса ИИ смотрят только на тех, кто его получает, по условию этой ветки: союзники, получающие лишь предложение, не закрывают фокус и не учитываются в весах, а сама страна фокуса целью не бывает никогда.
- Награда, намеренно целящаяся в друзей (`GER_the_end_to_fascist_europe`, `JAP_strike_down_the_enemy_of_the_people`), подчиняется тому же правилу и открывается в том диапазоне Honor, который соответствует атакуемым друзьям.
- У каждого мода свой `99_sandbox_war_targets.hsl`: деревья, награды и id стейтов различаются.
- `check_acceptance_static.py` (проверка 13) читает каждую награду и падает на открытом множестве, где гейта нет или он называет только часть тегов, а также на антагонизме, rivalry или фиксированном друге за открытым гейтом. Список фокусов печатает `analyze_war_focus_targets.py --open`.

Категорию, названную наградой (`is_literally_china`), можно вместо этого перечислить по тегам, когда список равен всей категории; такой фокус сохраняет схему фиксированных тегов.

Фокус, называющий фиксированные теги с условием (правительство, нет войны), сохраняет полную схему по каждому тегу, а каждый гейт стоит под этим условием (`sandbox_war_tag_gate_*`). Никогда не направлять гейт или вес на `$PREV` или `$ROOT` на уровне фокуса: это сама страна, и `check_acceptance_static.py` на этом падает.

**У каждого casus belli, выдаваемого сразу, есть гейт.** Фокус, награда которого дает casus belli или объявляет войну без чьего-либо выбора - в самом фокусе, в его скриптовых эффектах или в событии через блок `immediate` или единственную опцию, - закрыт, пока одна из его нынешних целей - друг, которого диапазон Honor не позволяет атаковать. Гейт и веса ИИ следуют виду цели выше: фиксированные теги получают полную схему, владельцы перечисленных стейтов - war support и фактор предательства. Casus belli, следующий за требованием или предложением, на которое другая сторона может ответить по-разному (тултип, событие с несколькими опциями), не выдается сразу. Сохраненный event target (`event_target:UK_INDIA`) проверяется в этом scope, под `has_event_target` там, где он может быть не задан, и получает war support и фактор предательства: это не фиксированный тег. Где награда идет под условием (правительство цели, владение стейтом, DLC), гейт и проверка предательства повторяют это условие. Гейта нет там, где единственная цель - собственный субъект, сюзерен или отколовшаяся часть, где это своя гражданская война или война за независимость, а также где фокус никогда не доступен. `check_acceptance_static.py` (проверка 16) падает на любом другом фокусе, который сразу идет в войну без гейта, и перечисляет эти исключения с причиной.

**Сама страна фокуса никогда не является его целью.** Игра считает страну своим союзником, поэтому проверка дружбы с собственным тегом всегда истинна и фактор предательства действует всегда: при Honor от 25 вес равен 0, ниже - уменьшен; собственная мощь учитывалась бы среди целей, а opinion о себе смещал бы среднее. Поэтому ни один вес не называет страну, берущую фокус, даже если фокус касается и ее: ни opinion, ни `$force_assessment_target_into`, ни `$rivalry_vs_into`, ни проверки дружбы. В дереве, которое берут несколько стран, строка по каждому тегу остается, а страна пропускается при выполнении фокуса: `is_friend_of_PREV` (через `$is_foreign_friend_of`) ложен для самой страны и ее иерархии, `$force_assessment_target_into` ее пропускает, а средний opinion собирается через `$antagonism_into_other($TAG)` между `$limited_antagonism_init()` и `$limited_antagonism_finish(antagonism)` или через `$cooperation_into_other($TAG)` между `$limited_cooperation_init()` и `$limited_cooperation_finish(cooperation)`. `$is_friend_of()` (`ROOT` / `FROM`) по-прежнему считает страну своим другом, и иерархию тоже: на это опирается расчет rivalry для ривала, который воюет с нами. `check_acceptance_static.py` (проверка 14) падает на весе, называющем единственную страну дерева, и на отсутствующей защите.

**Антагонизм** с *алиасом тега*. Некоторые теги ванильных деревьев фокусов - не страны, а алиасы из `common/country_tag_aliases/tag_aliases.txt` (`SPA`, `SPB`, `SPC`, `SPD`, `VIC`, `SOU`, `SOB`, `SOS`, `SOT`, `SOP`, `BUF`, `BUZ`, `FGR`, `FNO`, `MOT`, `RDS`, `RSI`, `SB1`-`SB4`). Алиас резолвится в страну, только пока держится его триггер (например `SOS` - сталинистская половина советской гражданской войны); иначе это `None`, и вход в него как в скоп (`$SOS->...`) логирует `Invalid Scope` в `error.log` при каждом вычислении блока. Обычные теги безопасны, даже если страны нет на карте. Для алиасов никогда не входить в скоп без гейта:
```
    available:
      $can_get_wargoal_on($ALIAS)         # OR: NOT country_exists / ALIAS->can_PREV_get_wargoal_on_THIS
    ai_will_do:
      +modifier:
        $ai_betrayal_modifier_vs($ALIAS)  # already checks country_exists before the scope
      +modifier:
        $ai_betrayal_modifier()
        or:
          $TAG1->is_friend_of_PREV()
          and:
            country_exists($ALIAS)
            $ALIAS->is_friend_of_PREV()
```
Формы значений (`$opinion_factor($ALIAS)`, `has_war_with = ALIAS`) в скоп не входят и гейта не требуют. Триггерные блоки вычисляются по порядку и останавливаются на первом падающем (`and`) или проходящем (`or`) триггере, так что `country_exists` должен стоять **до** скопа.

### Domestic-politics modifiers (Tyranny) - RU

Репрессивные и либеральные фокусы тегируются `$add_tyranny(+/-X)` в `completion_reward` по классификации из `docs/gdd/Tyranny System.md` ("Changes from national focuses"); гейты и веса ниже - фокусная сторона-партнер. Mtth-факторы `low_tyranny_factor`, `medium_tyranny_factor` и `high_tyranny_factor` пикируют в полосах Libertarian / Moderate / Despotic и доходят до нуля на полосу в сторону.

**Гейт**: фокусы чисток и тайной полиции (класс `+20`) недоступны лидерам Liberal-or-lower (`docs/gdd/Tyranny System.md`, "Gating focuses by band"):

```
    available:
      +is_liberal_leader(no)
```

Authoritarian-обход для неконституционных фокусов смены правительства отложен (см. "Party-popularity modifiers"); такие фокусы получают только наклон ниже.

### Civil-war focuses - RU

Alt-history ветки, начинающие гражданскую войну, взвешиваются отдельно (`docs/gdd/Civil Wars.md`). `$ai_sandbox_modifier()` по-прежнему применяется. Поверх него:

**Ignition** (фокус, чья награда или всегда вызываемый им ивент может `start_civil_war` для ROOT):
```
      +modifier:
        $ai_civil_war_ignition_modifier()   # factor 0.25 in sandbox
      +modifier:
        factor(0)
        sandbox_civil_war_cap_reached()     # 3 distinct original_tags already in a civil war
```

**Root** такой ветки (первый эксклюзивный выбор, фиксирующий ее): только `$ai_civil_war_root_modifier()` (те же 0.25, **без** капа - иначе одна идущая гражданская война заморозит каждое alt-history дерево).

Ивенты, миссии, решения, BoP-диапазоны и `on_action`, зовущие `start_civil_war`, капятся так же (`docs/gdd/Civil Wars.md`, "Event and mission overlays"). Не дублировать эти паттерны здесь.

Не тегировать intervention / "lessons from the Spanish Civil War" фокусы. Оставить существующие Tyranny-наклоны на неконституционных ignition; второй tyranny-фактор не стакать. Player `ai_will_do` - единственная поверхность: `available` без изменений.

**Развилка** "репрессии против реформ": обе опции mutually exclusive *друг с другом* и различаются репрессивностью, а не идеологией (`SIA_an_absolute_monarchy` / `SIA_a_constitutional_monarchy`, `POL_codify_national_unity` / `POL_draft_a_new_constitution`). Убрать `$crossroad_modifier`. **Не** умножать на `N` как party-popularity доли: между -25 и 25 оба внешних фактора нулевые, так что у Moderate-ИИ вообще не будет веса; `0.5 +` внутри макросов держит развилку открытой (Despotic 1.5 : 0.5, Moderate 0.5 : 0.5).

```
      +modifier:
        $ai_high_tyranny_fork()
```

```
      +modifier:
        $ai_low_tyranny_fork()
```

С третьим, серединным вариантом дать ему `$ai_medium_tyranny_fork()` (голый `mtth:medium_tyranny_factor`; какой-то фактор тогда всегда ненулевой, так что `0.5 +`-варианты не нужны, а крайние опции используют голые факторы).

Либеральный фокус, чей эксклюзивный сиблинг - **идеологический** выбор (`GER_reestablish_free_elections` против `GER_revive_the_kaiserreich`, `PER_free_elections` против `PER_islamic_restoration`) - не Tyranny-развилка: оставить party-popularity раздел и наклон.

**Наклон**: одиночный репрессивный фокус без развилки или неконституционный фокус смены правительства:

```
      +modifier:
        $ai_high_tyranny_tilt()
```

Одиночный либеральный фокус использует `$ai_low_tyranny_tilt()`. Макросы - это `1 + mtth:high_tyranny_factor` / `1 + mtth:low_tyranny_factor`.

**Не** комбинировать Tyranny-факторы с party-popularity факторами на одной развилке, если опции не различаются и идеологией, и репрессивностью одновременно; в этом случае перемножить две доли.

### Military-industrial complex modifiers - RU

```
      +modifier:
        $ai_mic_modifier()
```