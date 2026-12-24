v0.6.1:
* fix: a guarantee or non-aggression pact that ends because one side became a puppet, or a guarantee that ends because one side joined another faction, no longer costs anyone Honor
* fix: when rebels win a civil war, even if a peace conference removes the old government, the countries that guaranteed it or had a non-aggression pact with it no longer lose Honor or stay bound to the new regime, as if they had broken their word themselves
* fix: going to war with a country you guaranteed or had a non-aggression pact with no longer also counts as withdrawing from it in peacetime
* fix: a subject's overlord is no longer offered or picked as its rival, nor picked to join its subject's scenario, and a country that holds core land of another now sees that country as a likelier rival
* fix: staying out of a war that an enemy declared on a guaranteed country or a faction ally now costs Honor every month, at most 10 in total; wars they started or only joined cost nothing, their own civil wars cost nothing, and neither does an enemy you guarantee or have a non-aggression pact with
* fix: AI countries no longer receive the Feud warning meant for the player, so they no longer raise their rivalry in answer to it
* fix: a puppet whose government is changed in the same hour it leaves a faction no longer loses Honor for leaving
* fix: military access given by backing a side in a civil war is now taken back when the backing ends
* fix: a scenario no longer invites another country's subject to join its war
* fix: the Feud war spirit now appears as soon as a war with a Feud rival is declared, not up to a month later
* fix: a civil war that is over no longer counts towards the civil-war limit or gets backing when the game still treats a country as split by it
* fix: in a civil war with three or more sides, a side that is still fighting no longer gets a new Honor, Tyranny and personal rival each time another side is defeated; only the last side left does
* fix: the scenario log now records when an aggressor turns down its crisis, so a refusal no longer looks like a crisis that never happened

v0.6.0:
* feat: AI countries now weigh the combined strength of a target and its allies, subjects, overlord and guarantors (counting both deployed battalions and military factories) before picking war focuses - single-target, multi-target and state-owner focuses alike - avoiding suicidal wars while leaving human players unrestricted
* feat: scenario aggressors actively build up their army and military industry from the start of their arc whenever their coalition falls short of surpassing their strongest target's coalition
* feat: scenario aggressors hold back from declaring war on any target whose coalition outmatches them (including Honor-aware handling of overlapping allies and guarantors), gradually relaxing the threshold during the peak window and backing down as deterred if they still cannot match any live target by the end of peak

v0.5.3:
* fix: the scenario was not actually random - a script error pinned the draw to the first arc that qualified, so every session (and every repick) got the same one; arcs are drawn evenly again
* fix: the civil-war limit was missing from the vanilla civil wars this version still runs - in France, Germany, Britain, the USA, Sweden, Bulgaria, Yugoslavia, India, the Netherlands, Poland, Japan, Indonesia, Argentina, Chile, Austria, Ethiopia, Estonia, Lithuania and Italy, plus the generic low-stability civil wars; they respect it now, as in the vanilla version of the mod
* fix: the Israeli and Palestinian uprisings, the Mandate's Syrian peace mission, Romania's Iron Guard insurrection, Japan's invasion of Mengkukuo and Estonia's Vaps crackdown wait for a free slot when their mission runs out, instead of breaking out over the limit
* fix: Austria's Bundeslaender civil war, which breaks out when Austria is at war with Germany or sits in its faction, now respects the civil-war limit and waits for a free slot
* fix: the waiting Austrian Heimwehr crisis and the Afghan civil wars could not clear their waiting state because of a script error; they clear it again once they break out or are no longer needed
* fix: with the old Soviet focus tree game rule, the Trotskyist civil wars that follow a skipped Great Purge respect the civil-war limit, and the AI takes the Great Purge at a quarter of its weight, like every other focus that starts a civil war
* fix: the Spanish Civil War is no longer held back by the civil-war limit or the cool-down between civil wars - they could push it from 1936 into 1937, and then it broke out over the limit anyway through the plot missions. Spain's war of 1936 now breaks out on its own schedule, and it still takes a slot once it starts
* fix: the Mandate of Palestine's collapse, which releases Israel and Palestine at war with each other, slipped past the civil-war limit; it now waits for a free slot and breaks out once one frees up
* fix: Egypt's Sudanese agitation mission waits for a free slot instead of starting the war with Sudan over the limit, and while the limit is full the AI settles the Sudanese crisis peacefully instead of going to war
* fix: 23 focuses that start a civil war - in Argentina, Britain, Ethiopia, Germany, Greece, Italy, Japan, Lithuania, Norway, Persia, Portugal, the Soviet Union, Spain, Turkey and Venezuela, among them Italy's Defy the Duce, Turkey's Traditionalize the Ataturk Legacy and Venezuela's Second Alvarado Rebellion - ran at full weight; the AI now takes them at a quarter of its weight, like every other focus that starts a civil war
* fix: the civil-war limit no longer checks two Polish Sanation decisions that Road to 56 removed, which wrote an error to the log every week

v0.5.2:
* feat: the mod now runs on the 7 December Road to 56 release and on Hearts of Iron IV 1.20.2
* fix: Britain would have stayed on its focus tree from before that release - the update removed 21 British focuses the sandbox weighting file still pointed at, so the mod kept exporting the old tree. Britain now plays the patched tree, and its 13 new focuses weigh the sandbox way
* fix: the focuses the release added - 79 for El Salvador, three for Germany and one for Liechtenstein - were running on their vanilla weights; they now weigh like the rest of their trees
* fix: AI plans that ignored sandbox mode are switched off there now: Britain's four new alternate plans, the three Chinese warlord plans (Wang Jingwei, fascist, democratic) that Road to 56 now ships, and Romania's To The Bitter End plans, including the two that game update 1.20.2 added
* fix: with To The Bitter End, Romania's focus tree from that DLC now follows the sandbox rules in the Road to 56 version too, instead of vanilla priorities
* fix: civil wars that slipped past the civil-war limit now respect it: the Congolese independence struggle, El Salvador's revolution, about thirty decisions (among them Armenian and Georgian national governments, the Hungarian and Swedish governments in exile, Israeli, Mongolian, Norwegian, Palestinian, Indian, Romanian, Saudi and Mengkukuo uprisings, and Peru's propaganda campaigns)
* fix: the Polish Sanation uprisings, the Afghan internal crisis, the Egyptian nationalist uprising, the Lithuanian communist revolution and the Chilean nationalist uprising now wait while the civil-war limit is full instead of breaking out anyway
* fix: Afghanistan's total-control civil war, the Austrian Heimwehr crisis and the March on Tehran no longer vanish when the civil-war limit is full - they wait and break out once a slot frees up, provided the situation still calls for them
* fix: the Greek and Paraguayan civil-war choices now also respect the cool-down between civil wars, not just the limit
* fix: the AI takes the 24 focuses that start a civil war, in Germany, Austria, Algeria, Czechoslovakia, Italy, Denmark, Indonesia, Malaysia, Mongolia, Norway, Sweden, Lithuania, Portugal, Romania and Peru, at a quarter of its usual weight, like every other focus that starts a civil war
* fix: about 740 focuses in the Siamese, Danish, Indian, Portuguese, Pakistani, Malaysian, Czechoslovak, Spanish, Finnish, Ethiopian, Turkish, Chinese Communist and Liechtenstein trees carried two priority blocks at once, so the sandbox weighting could be overridden by the original one; each has a single block again

v0.5.1:
* feat: the mod text is now shipped in all ten game languages - Brazilian Portuguese, English, French, German, Japanese, Korean, Polish, Russian, Simplified Chinese and Spanish - instead of falling back to raw keys outside English
* fix: the Statecraft levers Emergency Crackdown, Constitutional Concessions, Suppress Opposition and Reaffirm Commitments show their Tyranny and Honor change in the tooltip again instead of an internal variable name

v0.5.0:
* feat: Honor carries diplomatic weight now - the Honor bands gain pariah and coalition-anchor opinion modifiers, so oathbreakers are shunned and trusted partners are anchored, and starting a justification against a friend costs Honor from the first daily pulse (-10, then -5 every 30 days; scenario enemies are exempt)
* feat: Tyranny's band traits are real trade-offs now - Libertarian and Liberal gain research speed, cheaper consumer goods and open trade and pay in justification time, political power and drift defence; Authoritarian and Despotic gain political power, faster justification and war-time stability and pay in research, consumer goods and occupation resistance
* feat: Tyranny drifts with your laws - a total mobilization state creeps toward repression, while a civilian free-trade state drifts back
* feat: Feud has combat stakes now - a country in Feud gets a Feud war spirit, and you get a Feud warning when a country slides into Feud with you, or an embargo notice when one embargoes you
* feat: a new Statecraft panel shows your Honor, Tyranny, rivals, incoming threats and the world crisis, with four levers: Emergency Crackdown, Constitutional Concessions, Suppress Opposition and Reaffirm Commitments
* feat: the Statecraft panel also holds rivalry levers - Seek Detente, Stoke Rivalry, Declare National Rival and Press Casus Belli
* feat: a human major can back a civil-war side from the Statecraft panel with Back Kin Side (25 political power) or Withdraw Backing; auto-enrolment stays AI-only
* feat: a human can join an arc's war as a third party while a crisis is on the ladder, and invited joiners are tracked for the war they were recruited for, so they cannot be pulled into a later arc
* feat: Submit has a real price now - all sixteen peak ultimatums transfer a border state, puppet a micro-state or pay concessions, and an arc closes as Appeasement once every live target has yielded
* feat: each arc posts a world news item when its crisis starts and another at its peak
* fix: crises follow their own variant's lead target, so a variant whose target is gone no longer heats the wrong country, and each German ultimatum target has its own text
* fix: a defied peak ultimatum in Germany, Italy and Japan now gives the aggressor a wargoal against the defier, so the arc no longer sits at peak until it times out
* fix: a human's Honor is deterministic - it starts at 0, keeps half its value on a ruling-party change and returns to 0 after winning a civil war
* fix: France yields Alsace-Lorraine as well as Lorraine, and the Soviet variant B crisis broadcast names Warsaw and Bucharest
* fix: repaired the script errors the playtest found - declared arc targets are no longer counted as joiners, the feud cooldown parses, rival candidates read the right scope, and a pact is written once
* fix: two Spanish focuses added by the Road to 56 patch, Factory and Plant Committees and To Do That Which Is Right, had no sandbox gate and were weighted at vanilla priority; both now follow the sandbox rules

v0.4.5:
* feat: the mod now runs on the 23 November Road to 56 release, so it stays in step with the version everybody downloads
* fix: Romania stayed on the focus tree from before that patch - the update renamed six of its focuses, the sandbox weighting file no longer matched them, and the mod exported the old tree instead. Romania now plays the patched tree, and its AI weighs the renamed focuses the sandbox way instead of drifting back to vanilla priorities

v0.4.4:
* feat: the mod now runs on Hearts of Iron IV 1.20, so the game no longer flags it as outdated
* fix: the Siamese and Australian focus trees carried a gate that never actually blocked anything - it asked whether a country may attack itself, which is always allowed, so the AI was steered by an empty condition and a nonsense line in the tooltip. The gates now name the real rival or are gone, and every remaining focus in both trees is weighed again
* fix: 26 Siamese and 9 Australian focuses were never gated at all, so their AI took them at vanilla priority; they now weigh like the rest of their trees

v0.4.3:
* feat: El Salvador now plays by sandbox rules - its focus tree and its AI plans are wired in like every other country's, so the AI stops following vanilla priorities and its old plans no longer run alongside them
* feat: the new central American military branch gets the same treatment, and Guangxi's plan is switched off in sandbox mode too
* fix: AI countries stopped starting civil wars through national focuses once the first one was running - the civil-war cap was being applied to focuses the design exempts, so those war paths went quiet for the rest of the game
* fix: the Chinese focus tree stays weighted correctly after the Road to 56 update moved 47 of its focuses, so Chinese AI keeps choosing them on purpose

v0.4.2:
* feat: the mod now carries the November Road to 56 update, so El Salvador arrives with a full tree and Siam, Australia, the Philippines and Germany get reworked branches
* fix: after a scenario's war broke out, the scenario system went quiet for the rest of the game - it now records the finished arc and picks a fresh one, so the next crisis still comes
* fix: the scenario pick could hand a whole arc to the country you were playing, which no AI lever can move - a demand you never press just sits there until it times out. Your country is no longer drawn as the aggressor, though it can still be a target
* fix: a scenario could be handed an aggressor already at war with the country it was meant to threaten, so the war declared itself and the arc was spent in a month. A spent pair is now skipped and stays available for a later pick
* fix: countries were growing a rivalry out of nothing - every pair took a permanent +2 a month, so a neighbour you had never fought climbed to Feud on its own and stayed there for years. Rivalries that nothing feeds now cool down
* fix: a country could hold the same rival in two of its three slots, and could even count itself as one, which made a grudge grow twice as fast and had the AI embargoing itself. Each rival now holds one slot, and a country never holds itself
* fix: the Chinese focus tree is patched again after the Road to 56 update moved 47 of its focuses, so Chinese AI keeps weighting them as intended
