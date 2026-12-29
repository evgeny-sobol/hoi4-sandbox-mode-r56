v0.7.1:
* feat: focuses that only approach or help another country, such as a pact, trade, a treaty or aid, or that only change your own lands, no longer count as war plans: friendship with the country involved does not close them. A focus with one or two partners is instead closed while one of them is your rival or at war with you, unless it is meant to appease that country or make peace with it. The AI takes such focuses more gladly the better it sees the partner
* feat: leaving a faction whose leader is only fighting wars it started itself now costs 10 Honor, as in peace, instead of 30
* feat: when the countries a scenario is aimed at include an overlord and its subject, only the overlord now gets the ultimatum at the peak of the scenario. It answers for both, and the ultimatum names the subjects it covers; before, the overlord could give in while its subject refused, and the war never came
* feat: the Communist America scenario now gives an AI USA the advisor Earl Browder, so that communist support can grow, and waits until that support is above 30%. If this takes more than 30 months, another scenario takes over. The scenario is not drawn when the game rules set the USA to a fascist or democratic path, and a USA that is communist already can now follow it too
* fix: a country that gives in to a scenario ultimatum is now safe from the war goals the country driving the scenario holds on it; before, it paid the price and could still be attacked once the pact ended
* fix: a non-aggression pact no longer stands in the way of a scenario's war: a pact the AI driving the scenario signs with an AI target soon ends at no Honor cost, and a country that defies the ultimatum ends its pact with the driving country
* fix: scenarios no longer stall halfway because the AI strays from their way through the focus tree: it no longer takes focuses that close that way or make its country a subject, no longer loses interest in the focuses the scenario needs, and follows only the set of targets chosen for this game
* fix: a country that a scenario is aimed at no longer behaves as if its own scenario were running
* fix: in the militarist Japan scenario the AI Japan now puts down the February 26 mutiny and stays on the militarist path. The scenario is not drawn when the game rules set another path for Japan; if you pick the scenario yourself, it wins over that rule
* fix: several scenarios no longer stall at a focus that could not be taken or that the AI avoided: Poland can align with the West even while France or Britain is its rival, an AI Saudi Arabia takes Spread Islam by Force and founds its own faction instead of asking to join Germany's, Brazil goes straight to its ultimatums after the domination of the Americas, Turkey no longer waits for Secure the Iraqi Oil, and Romanov Russia no longer asks for Vladivostok when it was promised to Japan
* fix: in several scenarios a country that gave in to an ultimatum kept part of the land demanded, such as southern Sudetenland, the Ardennes, Antwerp and Basra; it now hands over all of it. Afghanistan no longer gives Bamian to Persia, which was never part of the demand
* fix: the Romanian scenario now follows the focus tree of To The Bitter End; before, the AI got no push towards its focuses. A scenario is no longer drawn for a country that uses another focus tree than the scenario needs
* fix: a scenario that can no longer succeed, because its driving country capitulated, became a subject, or lost or can no longer get the government it needs, now ends within a month and makes room for another; before, nothing could happen for years
* fix: a scenario is no longer drawn for a country that is a subject or in a civil war
* fix: the AI that drives a scenario no longer declares war on a country that is stronger together with its allies, even when its own focuses give it the war goal; it builds up first, and the scenario may end without a war
* fix: a scenario with several targets no longer makes its driving country drop the rivalry with an earlier target in favour of a later one
* fix: a scenario no longer asks the leader of a faction, or a country already at war, to join its side; before, a leader that accepted left its own faction, which then fell apart
* fix: war focuses are now closed whenever one of the countries they attack is a friend that your Honor does not allow you to attack. This now covers focuses aimed at a whole ideology or continent, at all major powers or at the holders of certain lands, and those that give a war goal or declare war at once; before, Hungary's War on Atheism or Britain's Unify the Isles, for example, could start a war with your own friends
* fix: many war focuses that stayed closed unless your leader was Treacherous can be taken again, among them focuses of the Baltic states and the Chinese warlords. A focus is no longer closed because you already hold some of the lands it aims at, as happened to Britain with the British Isles, or because the target is your subject, your overlord or another subject of your overlord: the Netherlands can absorb Indonesia again, and a Polish puppet can break free
* fix: several war focuses watched the wrong lands when checking for a friend in the way, among them Chile's two Patagonia focuses, the Chinese focuses on Indochina, Hungary's Balkan ambitions and Norway's claims on Sweden and Scotland; they now watch the lands they really take
* fix: the AI now judges war focuses by the countries they really attack, by its war support and by whether it would betray a friend. It no longer mistakes its own country for a target, which kept an AI with an Honor of 25 or more away from many focuses, and AI Romania, Argentina, Britain, Germany and Portugal no longer hold back from some focuses without reason. An AI Romania also weighs the strength of the other country again in the focus tree of To The Bitter End
* fix: in sandbox mode events and decisions no longer pull a country out of its faction without asking and then charge it Honor: Turkey after the Greek request to Germany or Italy, Yugoslavia when Britain supports it, a side of the Spanish Civil War that Belgium or France intervenes for, countries that agreed to the Baltic Entente, and an attacked country whose ally in the Little Entente or the Balkan Pact honours the alliance. The Saudi rebellions in Syria, Lebanon and the Trucial States stay closed while one of the rebel countries is in another faction. When Greece backs Tito, his rebels now join the Greek faction instead of Yugoslavia
* fix: a country no longer loses Honor for leaving a faction when it is back within the hour, or when it vanished right after leaving and returned later
* fix: Peru no longer loses Honor for the war on Ecuador that breaks out by itself in 1941
* fix: Honor, Tyranny and the personal rival are now rerolled only when the ruling party really changes
* fix: the AI no longer embargoes a country it is at war with, and no longer sends or lifts the same embargo month after month: every embargo that ends without a war is followed by a six-month pause. Ended embargoes no longer take up one of the two places a country has for them
* fix: the AI no longer starts a new civil war during the pause after the last one through an election result, the Greek coup, the Baltic communists or a German coup abroad

v0.7.0:
* feat: sixteen new scenarios join the six existing ones, each with its own crisis, ultimatums and war: Poland's Sanation revanchism, Romania's Balkan dominance, Hungary's Habsburg restoration, Persia's Pahlavi imperium, Turkey's Ottoman restoration, Brazil's Estado Novo, KMT China, Germany's Last Conspiracy, Romanov Russia, Communist America, Communist France, Communist Britain, Gran Colombia, Greater Yugoslavia, Saudi Arabia's Arabian Expansion and Portugal's Brazil Revenge
* feat: a new scenario can be drawn at random like the old ones or chosen in the scenario game rule; the random draw skips a scenario when you do not own the DLC it needs
* feat: the Spanish Civil War no longer uses up the civil-war limit, so another civil war can break out elsewhere while Spain fights
* feat: a civil war that drags on for more than a year stops counting towards the civil-war limit, so one stalled war no longer keeps every other one from starting
* feat: the war between the USA and the Confederate States is now treated as a civil war: it counts towards the limit, and the major powers back its sides
* feat: in the Last Conspiracy scenario, Germany's coup may start its civil war even when the civil-war limit is full, because the scenario cannot go on without it
* fix: a random scenario is no longer wasted on a country that can no longer play it: scenarios are skipped when the lead country has capitulated or closed that path in its focus tree, or when all its targets are gone
* fix: when a scenario ended early, its replacement could be an unfinished fascist America scenario in which nothing ever happened; it is no longer drawn
* fix: several scenarios waited for national focuses the lead country could never take, and reached their peak late because of it; their paths can be completed now
* fix: a scenario no longer invites another country's subject to join its war
* fix: the American and Soviet civil wars could be lost for good when their moment came while the civil-war limit was full; a civil war started by a national focus now always breaks out
* fix: the communist uprising in Germany's civil war never happened for the AI; it can break out now
* fix: AI Indonesia could spark revolutions in other countries regardless of the civil-war limit; it now waits for a free slot
* fix: the coup in Manchukuo now respects the civil-war limit as well
* fix: annexing Haiti froze the scenario, the pause between civil wars and foreign backing of civil wars for the rest of the game; everything keeps running now
* fix: a civil war that is over no longer counts towards the civil-war limit or draws foreign backing
* fix: a major power now backs only one side of a civil war - the government if it is a kindred one - instead of several sides at once
* fix: when a major power stops backing a side in a civil war, the military access that came with it ends too
* fix: in a civil war with three or more sides, those still fighting no longer get a new Honor, Tyranny and personal rival each time one side falls; only the final winner does
* fix: you no longer lose Honor for leaving a faction when it was not your choice: when the faction is disbanded, when you follow your overlord out of it, when you have just been released, or when your government is replaced from outside while you are a subject
* fix: you no longer lose Honor for a guarantee or non-aggression pact that someone else ended - because one side became a puppet, a guaranteed country joined another faction, or an event or another country's decision cancelled it
* fix: when rebels win a civil war, the countries that had guaranteed the old government or had a pact with it no longer lose Honor or stay bound to the new regime
* fix: going to war with a country you guaranteed or had a pact with is punished once, for the war, and no longer also as a broken promise in peacetime
* fix: ignoring an attack on a country you guarantee or on a faction ally now really costs Honor: every month you stay out, up to 10 in total. Wars they started or merely joined, their civil wars, and enemies you have a guarantee or pact with are exempt
* fix: the Feud war spirit now appears the moment war is declared between Feud rivals, not up to a month later
* fix: a subject and its overlord no longer become rivals, and a country that holds another's core land is now more likely to pick that country as its rival
* fix: Feud warnings are meant for the player and no longer reach AI countries, which answered them by raising the rivalry further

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
