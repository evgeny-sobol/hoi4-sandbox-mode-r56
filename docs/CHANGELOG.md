v0.7.1:
* fix: during a scenario the AI that drives it and the AI of a country it is aimed at no longer sign a non-aggression pact with each other, and a country that defies the scenario's ultimatum ends the pact it has with the driving country; before, such a pact could stay in force next to the war goal
* fix: a scenario pinned by the game rule now rolls its set of targets after other random numbers, because it came up with the first set every time; random scenarios keep the same odds
* fix: during a scenario the AI that drives it no longer loses interest in a focus the scenario needs because the focus is one of several options or because world tension is still low; before, it could leave the scenario's way through the focus tree for months or years. War focuses keep their caution about strength
* fix: a country that a scenario is aimed at no longer follows the path of its own scenario with the scenario's focus weights; only the country that drives the running scenario gets them. Before, for example, Japan as a target of the communist America scenario chased the militarist path as if its own scenario were running
* fix: in the Arabian expansion scenario the AI Saudi Arabia now sticks to the scenario's path in the choice between oil partners and in the step after the fascist government; before, those steps weighed less than or about as much as the army branch, so it could leave the path for years and the scenario ran out of time
* fix: a scenario whose driving country capitulates, becomes a subject, or loses the government the scenario needs after spending the focus for it now ends within a month, and a subject is no longer chosen to drive one; before, such a scenario could go on for years with nothing to do. A civil war of the scenario's own path does not end it
* fix: an AI embargo that ends without a war now gets the same six-month pause as one the AI lifts itself; before, the same embargo could be sent again at once, month after month
* fix: the AI no longer embargoes a country it is at war with; an embargo it holds against a new war enemy is withdrawn at the start of the next month, so the place is free for a rival it is at peace with
* fix: in the militarist Japan scenario the AI Japan now puts down the February 26 mutiny and stays on the militarist path; before, the event could turn it democratic, communist or neutral and close the scenario's way. With another Japan path set in the game rules the scenario is not drawn; if you pick the scenario yourself in the game rules, it wins over that path and Japan still puts the mutiny down
* fix: a lifted embargo is now lifted only once; before, the same embargo could be lifted again month after month, another one could be forgotten and never lifted, and some lifts gave no pause before a new embargo; an embargo ended by a war no longer takes one of the two places a country has for embargoes
* fix: in sandbox mode, Peru loses no Honor for the war on Ecuador that breaks out by itself in 1941, and the two countries are released from their pact and guarantees
* fix: a scenario that waits for its country to change government now ends at once when that government can no longer come, or was lost and the way through the focus tree is closed; before, no scenario did anything for up to three years
* fix: in sandbox mode, when Greece backs Tito, the Yugoslav communist rebels now join the faction of Greece instead of Yugoslavia, and Yugoslavia loses no Honor for the war on Greece
* fix: during a scenario the AI that drives it no longer takes focuses that close the scenario's way through the focus tree, such as a rival political choice or a competing alliance, so scenarios no longer stall halfway
* fix: in the Ottoman Restoration scenario aimed at Greece and Iraq, Turkey no longer waits for Secure the Iraqi Oil, which it could never take; the war goal against Iraq comes from the ultimatum
* fix: an AI that drives a scenario with more than one possible set of targets now favours the focuses that belong to the set chosen for this game; before, with the first set it favoured the focuses of every set, and with any other set none of the focuses that belong only to it, so it could walk the wrong way and close its own path
* fix: during a scenario the AI that drives it no longer attacks a country on which it has a war goal while that country and its allies are stronger, also when the country is not one of the scenario's targets; before, its own focuses could send it into a war it had no chance to win. This includes Germany and Poland when the scenario aims at France and Britain: a weak Germany now builds up first, and the scenario may end without a war
* fix: Honor, Tyranny and the personal rival are now rerolled only when the ruling party really changes; before, a country could get new ones while the same party stayed in power
* feat: leaving a faction whose leader is only fighting wars it started itself now costs 10 Honor, as in peace, instead of 30; it still costs 30 when the leader was attacked, joined somebody else's war or is in a civil war
* fix: the Communist America scenario now waits until communist support in the USA is above 30% before it moves on, and gives way to another scenario if that does not happen within 30 months
* feat: the Communist America scenario now puts an AI USA on the communist path with the advisor Earl Browder, so that communist support can grow; it is not chosen when the game rules set the USA to a fascist or democratic path (unless you pick the scenario yourself) or when Browder can no longer take office
* fix: a war focus aimed at the owners of certain lands no longer stays closed because you already hold some of those lands yourself, as happened to Britain with the British Isles, to Hungary with its Balkan ambitions and to the Congo
* fix: many other war focuses in The Road to 56 that stayed closed unless your leader was Treacherous can be taken again, among them focuses of the Baltic states and the Chinese warlords; such a focus now looks at the countries it really attacks and is closed only while one of them is a friend that your Honor does not allow you to attack
* fix: the AI now decides on these war focuses by the countries they really attack instead of judging its own country
* fix: several war focuses in The Road to 56 watched the wrong lands when checking for a friend in the way and when the AI weighed the war, among them Chile's two Patagonia focuses, the Chinese focuses on Indochina, Hungary's Balkan ambitions and Norway's claims on Sweden and Scotland; they now watch the lands each focus really takes
* fix: in several scenarios of The Road to 56 a country that gave in to an ultimatum kept part of the land demanded, such as southern Sudetenland, the Ardennes, Antwerp and Basra; Afghanistan also no longer hands Bamian to Persia, which was never part of the demand
* fix: a scenario no longer asks the leader of a faction, or a country already at war, to join its side; before, a leader that accepted walked out of its own faction, which then fell apart, even in the middle of a war
* fix: war focuses that attack every country of a kind - by ideology, by continent, all the major powers or whoever holds certain lands - are now closed while one of those countries is a friend that your Honor does not allow you to attack; before, they watched only a few named countries, or none, so Hungary's War on Atheism, for example, could start a war with its own friends
* fix: the AI now decides on these war focuses by its war support and by whether it would have to betray a friend, not by its view of one named country
* fix: the AI no longer counts its own country among the targets of a focus; before, it saw itself as a friend it would have to betray, so an AI with an Honor of 25 or more never took many war and diplomacy focuses, such as Bulgaria's approach to Germany or Portugal's support for a side in the Spanish Civil War, and it also added its own strength to the enemy's when it judged whether to take them
* fix: focuses that only approach or help another country - a pact, trade, a treaty, investments, aid or a friendly government - or that only change your own lands, such as granting autonomy, are no longer closed because one of the countries involved is your friend and your Honor does not allow you to attack it; Persia's trade chamber with Germany is one of them
* feat: the AI no longer judges these peaceful focuses as war plans, by its war support and the strength of the other country; it now takes a focus that approaches or helps a partner the more gladly, the better it sees that partner
* feat: a peaceful focus with one or two partners is now closed while one of them is your rival or you are at war with it; focuses meant to appease a dangerous neighbour or to make peace with it, such as Lithuania's appeasement of Germany or Poland's accommodation with the Soviet Union, stay open
* fix: war focuses that give you a war goal, or declare war, at once on certain countries or on whoever holds certain lands are now closed while one of those countries is a friend that your Honor does not allow you to attack; before, they could start a war with your own friend, as with Our Rightful Domain for Saudi Arabia, Unify the Isles for Britain or the revenge claims of Austria
* feat: the AI now weighs its war support and whether it would betray a friend before taking these focuses, and for focuses aimed at certain countries also its view of them, their strength and its rivalry
* fix: The Last Break Southward stayed open as long as any one of the countries it attacks was not your friend; now each of them counts
* fix: AI Romania no longer holds back from reclaiming its land and from the Caucasus when no friend stands in the way
* fix: focuses that annex your own subjects or free you from your overlord are no longer closed to a leader who is not Treacherous because the game counts them as your friends; the Netherlands can absorb Indonesia again and a Polish puppet can break free, and the AI no longer treats this as betrayal
* fix: in the Sanation revanchism scenario Poland can take Align with the West even while France or Britain is its rival, so the scenario no longer stalls there
* fix: Honor no longer closes any war focus against your own subject, your overlord or another subject of your overlord, and the AI no longer counts such a war as a betrayal; before, these focuses were open only to a Treacherous leader, so a Germany that had made Poland its puppet could not use its focus on Poland to annex it
* fix: when a scenario starts, its second or third target no longer pushes an earlier one out of the aggressor's rivals, and a target that is already in the aggressor's faction or is its subject no longer takes a rival slot; before, the aggressor could go on with no rivalry against its main target, or against any of its targets
* fix: a scenario is no longer chosen for a country that is in a civil war, the American one against the CSA included; it can be chosen later, when another scenario ends after that war is over. Before, a scenario could start for a country too weakened to carry it out
* fix: while another civil war is running, the AI already refused to start one through an election result, the Greek coup, the Baltic communists or a German coup abroad; it now keeps the same restraint during the pause after a civil war, instead of starting the next one at once
* fix: during the Japanese and Italian scenarios the AI no longer takes focuses that close the scenario's way through the focus tree for good, such as Okada's military purge speech in Japan or Italy's turn against the Duce
* fix: during the Romanov Russia scenario the AI no longer solidifies the provisional government, which closed the Zemsky Sobor for good and ended with a democratic Russia
* fix: a country that leaves a faction and is back in it within the hour no longer loses Honor for leaving
* fix: the Estado Novo scenario no longer waits for Brazil to take its attack focuses on Bolivia and Chile, which the AI avoids while their allies are strong; after the domination of the Americas it goes straight to its ultimatums
* fix: in the Romanov Russia scenario aimed at the Pacific, Pacify the Rim no longer asks for Vladivostok when it was promised to Japan, so the scenario no longer stalls there, and the focus no longer builds in Vladivostok while you do not own and control it
* fix: a country that vanishes right after leaving a faction and returns later no longer loses Honor for that old exit
* fix: during the Communist America scenario a USA that is communist already can take Continue the New Deal and the Agricultural Adjustment Act; before, they asked for a democracy, so the scenario could not follow its way
* fix: the AI is no longer reluctant to take focuses that were wrongly counted as starting a civil war: Argentina's Joint Military Exercises, Britain's Isolate the Mediterranean Threat, Germany's Rally the Nation and Portugal's Ally Anti-Colonial Resistance and Center Stage Against Communism; for Britain this also restores the full weight of that focus in the scenario that needs it
* fix: the Romanian scenario now drives Romania through the focus tree of To The Bitter End, and in the game without Road to 56 the Hungarian one drives Hungary through the tree of Gotterdammerung; before, the AI got no push towards their focuses. A scenario is no longer drawn while the country that drives it has another focus tree than the one it was written for. The scenario is now drawn an hour after the game starts
* fix: an AI Romania now weighs how strong the other country is before it takes a focus against it in the focus tree of To The Bitter End, as in the game without Road to 56
* fix: during the Saudi scenario the AI now takes Spread Islam by Force, which Road to 56 had closed to it, so the scenario can go on. While that scenario runs, Saudi Arabia no longer asks to join Germany's faction, and the scenario is not drawn while Saudi Arabia is in a faction before it has founded its own
* fix: when Germany or Italy turns Greece down, the Greek pact no longer takes Turkey out of the faction it is already in, which cost Turkey Honor for leaving its allies in the middle of a war
* fix: in sandbox mode a country that is in another faction is no longer pulled out of it without being asked and no longer pays Honor for that: Turkey when Italy or Germany answers the Greek request, Yugoslavia when Britain supports it against Germany, a Spanish side that Belgium or France intervenes for, a country that agreed to the Baltic Entente before it joined another faction, and an attacked country whose ally in the Little Entente or the Balkan Pact honours the alliance; the Saudi rebellions in Syria, Lebanon and the Trucial States stay closed while one of the released rebel countries is in another faction; everything else in these events and decisions happens as before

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
