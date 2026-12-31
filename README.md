# Election candidacies

The dataset covers **46,193 candidacies in 193 direct public elections**. Of 16,570 initial wins, 13,120 link to a person. Sources identify each contest and outcome. We normalized the records and assigned the IDs. See the [schema](candidacies.schema.json) and [evidence and corrections](docs/CONTRIBUTING.md).

| Country | Elections | Candidacies | Linked to a person | Initial wins |
| --- | ---: | ---: | ---: | ---: |
| [Estonia](data/ee.json) | 18 | 38,644 | 29,308 | 9,021 |
| [Finland](data/fi.json) | 15 | 1,700 | 1,191 | 1,700 |
| [Latvia](data/lv.json) | 11 | 642 | 350 | 642 |
| [Lithuania](data/lt.json) | 13 | 1,180 | 317 | 1,180 |
| [Austria](data/at.json) | 7 | 133 | 133 | 133 |
| [Belgium](data/be.json) | 7 | 160 | 154 | 160 |
| [Bulgaria](data/bg.json) | 4 | 68 | 68 | 68 |
| [Croatia](data/hr.json) | 3 | 34 | 31 | 34 |
| [Cyprus](data/cy.json) | 5 | 30 | 30 | 30 |
| [Czechia](data/cz.json) | 5 | 109 | 109 | 109 |
| [Denmark](data/dk.json) | 7 | 100 | 100 | 100 |
| [France](data/fr.json) | 7 | 553 | 553 | 553 |
| [Greece](data/gr.json) | 7 | 159 | 159 | 159 |
| [Hungary](data/hu.json) | 5 | 109 | 109 | 109 |
| [Ireland](data/ie.json) | 7 | 91 | 91 | 91 |
| [Italy](data/it.json) | 7 | 546 | 546 | 546 |
| [Luxembourg](data/lu.json) | 7 | 42 | 41 | 42 |
| [Malta](data/mt.json) | 5 | 28 | 28 | 28 |
| [Netherlands](data/nl.json) | 7 | 197 | 195 | 197 |
| [Poland](data/pl.json) | 5 | 259 | 259 | 259 |
| [Portugal](data/pt.json) | 7 | 159 | 159 | 159 |
| [Romania](data/ro.json) | 4 | 130 | 130 | 130 |
| [Slovakia](data/sk.json) | 5 | 68 | 68 | 68 |
| [Slovenia](data/si.json) | 5 | 39 | 39 | 39 |
| [Spain](data/es.json) | 7 | 401 | 397 | 401 |
| [Sweden](data/se.json) | 7 | 142 | 142 | 142 |
| [United Kingdom](data/gb.json) | 6 | 470 | 470 | 470 |

Use the [person index and lookup example](https://github.com/poliitika/people#name-history) for linked names. An unlinked result retains its ballot name. Pin compatible commits from both repositories.

## European Parliament list ballots in 2024

Outside Estonia, the files cover all 617 initial winners in 25 countries. Of these, 607 have a person link. See the [national totals](https://github.com/poliitika/elections#european-parliament-in-2024) and the [identification checks](https://github.com/poliitika/people/blob/main/docs/PUBLICATION.md#european-parliament-in-2024).

[Austria](https://github.com/poliitika/elections/blob/main/docs/AT-EP-2024.md) · [Belgium](https://github.com/poliitika/elections/blob/main/docs/BE-EP-2024.md) · [Bulgaria](https://github.com/poliitika/elections/blob/main/docs/BG-EP-2024.md) · [Croatia](https://github.com/poliitika/elections/blob/main/docs/HR-EP-2024.md) · [Cyprus](https://github.com/poliitika/elections/blob/main/docs/CY-EP-2024.md) · [Czechia](https://github.com/poliitika/elections/blob/main/docs/CZ-EP-2024.md) · [Denmark](https://github.com/poliitika/elections/blob/main/docs/DK-EP-2024.md) · [Finland](https://github.com/poliitika/elections/blob/main/docs/FI-EP-2024.md) · [France](https://github.com/poliitika/elections/blob/main/docs/FR-EP-2024.md) · [Greece](https://github.com/poliitika/elections/blob/main/docs/GR-EP-2024.md) · [Hungary](https://github.com/poliitika/elections/blob/main/docs/HU-EP-2024.md) · [Ireland](https://github.com/poliitika/elections/blob/main/docs/IE-EP-2024.md) · [Italy](https://github.com/poliitika/elections/blob/main/docs/IT-EP-2024.md) · [Latvia](https://github.com/poliitika/elections/blob/main/docs/LV-EP-2024.md) · [Lithuania](https://github.com/poliitika/elections/blob/main/docs/LT-EP-2024.md) · [Luxembourg](https://github.com/poliitika/elections/blob/main/docs/LU-EP-2024.md) · [Malta](https://github.com/poliitika/elections/blob/main/docs/MT-EP-2024.md) · [Netherlands](https://github.com/poliitika/elections/blob/main/docs/NL-EP-2024.md) · [Poland](https://github.com/poliitika/elections/blob/main/docs/PL-EP-2024.md) · [Portugal](https://github.com/poliitika/elections/blob/main/docs/PT-EP-2024.md) · [Romania](https://github.com/poliitika/elections/blob/main/docs/RO-EP-2024.md) · [Slovakia](https://github.com/poliitika/elections/blob/main/docs/SK-EP-2024.md) · [Slovenia](https://github.com/poliitika/elections/blob/main/docs/SI-EP-2024.md) · [Spain](https://github.com/poliitika/elections/blob/main/docs/ES-EP-2024.md) · [Sweden](https://github.com/poliitika/elections/blob/main/docs/SE-EP-2024.md)

Use `election_id`, `district_code`, `other_list_name` and `ballot_number` together. Finland numbered candidates 2–233 nationally. We [verified 13 links](https://github.com/poliitika/elections/blob/main/docs/FI-EP-2024.md#identity-and-reuse) to earlier Eduskunta winners. The Netherlands and Poland numbered candidates within lists, starting again in each Polish district. All three required a personal vote, recorded in `votes`. List 8 in Poland’s district 3 skips position 7.

In Ireland and Malta `votes` holds first preferences. Read `elected` from the outcome after transfers. Ireland’s `ballot_number` gives the position across a constituency, including independents. For Malta we reconstructed each position within the party from the alphabetical order and marked the missing ballot check in `flags`.

For Belgium the original position belongs to the list within an electoral college. A voter could mark several candidates on the same list. We record personal marks before the distribution of list votes. In Romania the independent winner’s number is option 15 on the national ballot.

In Italy use `result_row` for the one-based order of winners within each district list in the 3 July declaration. Of 61 people with an initial award, 57 kept a seat. The district choices and waivers brought in 19 more people. We record those 76 distinct winners once each. The public declaration supplies no original ballot positions.

Cyprus allows up to two preferences on one list. The original positions remain unverified. We omit `ballot_number` for all six winners. The independent winner’s `votes` come from the Ministry.

On the other lists, the number gives the original one-based position. Denmark uses the printed order. Sweden has one printed list for each winning party. Ineligible positions keep their numbers. France, Hungary, Portugal, Romania and Spain used closed lists. We checked the winning positions against the seats won by each list.

Optional `preference_votes` count marks for a candidate. In Czechia and Slovakia one voter could mark two names, so the sum of preferences can exceed the list vote. Greece allowed four marks and Lithuania five. Austria, Bulgaria, Croatia, Denmark, Slovenia and Sweden allowed one mark. We could not verify the Danish preference counts. Latvia allowed plus marks and deletions. The resulting scores stay separate from vote counts. In Luxembourg `preference_votes` counts individual marks only. Voters could distribute six votes across lists and give a candidate up to two. For Estonia, see the [separate results](#european-parliament-2024).

## European Parliament in 2019

The [national totals](https://github.com/poliitika/elections#european-parliament-in-2019) cover 655 initial wins. The six [Estonian winners](#european-parliament-20042019) and 637 of the 649 winners outside Estonia have a [person link](https://github.com/poliitika/people/blob/main/docs/PUBLICATION.md#european-parliament-in-2019). Count the additional seats that took effect on 1 February 2020 separately.

* [Austria](https://github.com/poliitika/elections/blob/main/docs/AT-EP-2019.md) allowed one preference. We kept the 18 awards in the 12 June declaration, including positions 8 and 11 on list 1. Their selection differs from the calculation using the full April register. The winners received 871,708 preferences.
* [Belgium](https://github.com/poliitika/elections/blob/main/docs/BE-EP-2019.md) elected 21 principal candidates in three colleges. The winners received 2,779,551 personal marks before transfers. Positions restart on each college list. We excluded substitute positions.
* [Bulgaria](https://github.com/poliitika/elections/blob/main/docs/BG-EP-2019.md) allowed one preference. The 17 winners in the declaration received 365,823 preferences. We kept the registered positions, including 3, 4 and 5 on list 20. The published preference codes add 100 to the position.
* [Croatia](https://github.com/poliitika/elections/blob/main/docs/HR-EP-2019.md) allowed one preference. Eight winners reached 10% of list votes. We kept the original list positions and 406,526 preferences of the eleven initial winners. List 28’s fourth award was deferred.
* [Cyprus](https://github.com/poliitika/elections/blob/main/docs/CY-EP-2019.md) allowed two preferences on one list. The six winners received 167,830 marks. We used the Ministry’s candidate numbers within each list. The 2014 and 2024 returns lack comparable positions.
* [Czechia](https://github.com/poliitika/elections/blob/main/docs/CZ-EP-2019.md) allowed up to two preferences. Three invalid nominations leave gaps at positions 3 and 8 on list 13 and position 2 on list 18. The 21 winners received 564,090 marks.
* [Denmark](https://github.com/poliitika/elections/blob/main/docs/DK-EP-2019.md) allowed one preference. The register and actual ballot agree on all 135 positions. We included 13 initial winners from the Ministry’s count and excluded the fourth seat for Venstre. Personal vote totals remain unverified.
* [Finland](https://github.com/poliitika/elections/blob/main/docs/FI-EP-2019.md) numbered candidates 2–270 nationwide. The Ministry of Justice returns give personal votes for all candidates. The 13 winners received 954,368 votes.
* [France](https://github.com/poliitika/elections/blob/main/docs/FR-EP-2019.md) used closed lists. We checked all 74 initial positions against part I of the proclamation. Part II identifies the five deferred awards.
* [Greece](https://github.com/poliitika/elections/blob/main/docs/GR-EP-2019.md) allowed four preference marks. All 21 winning positions agree with the Ministry’s results and account for 4,547,792 marks. The archive covers every polling station. It lacks a final certification flag.
* [Hungary](https://github.com/poliitika/elections/blob/main/docs/HU-EP-2019.md) used closed lists. We checked all 21 awards against the 291 final nominations, the national result and the gazette. Positions start at one on each list.
* [Ireland](https://github.com/poliitika/elections/blob/main/docs/IE-EP-2019.md) used the single transferable vote. The eleven initial winners received 887,201 first preferences. Ballot positions run across each constituency. The last awards in Dublin and South were deferred.
* [Italy](https://github.com/poliitika/elections/blob/main/docs/IT-EP-2019.md) proclaimed 73 distinct initial winners after district choices and waivers. We use the order of winners within each district list in the 25 June gazette. We omitted the three deferred seats, original ballot positions and preference totals.
* [Latvia](https://github.com/poliitika/elections/blob/main/docs/LV-EP-2019.md) numbered candidates within each list. The CVK open data under CC0 give original positions without gaps. Adding positive marks and subtracting strikes from the list total reproduces each score. We retained the original positions.
* [Lithuania](https://github.com/poliitika/elections/blob/main/docs/LT-EP-2019.md) allowed up to five preference marks. The VRK registers give the original positions. List 14 skips position 9. Preference counts determine the final order, which can differ from registration order.
* [Luxembourg](https://github.com/poliitika/elections/blob/main/docs/LU-EP-2019.md) allowed up to six marks across lists, with at most two per candidate. We calculated personal marks from the government XML by removing the votes received from list boxes. The proclamation confirms all six counts.
* [Malta](https://github.com/poliitika/elections/blob/main/docs/MT-EP-2019.md) used the single transferable vote. The six winners received 183,140 first preferences. The positions follow the order within each party in the first count. We have yet to check them against the printed ballot.
* [Netherlands](https://github.com/poliitika/elections/blob/main/docs/NL-EP-2019.md) used a national candidate vote. We checked the original list positions against the register. Twelve of the 26 positions differ from the order in the winner file. The winners received 4,100,473 votes.
* [Poland](https://github.com/poliitika/elections/blob/main/docs/PL-EP-2019.md) numbered candidates within each district list. The 51 initial winners received 8,120,780 votes. The deferred award on list 4 in district 10 is separate.
* [Portugal](https://github.com/poliitika/elections/blob/main/docs/PT-EP-2019.md) used closed lists. We took initial winners in registration order and checked the 21 entries against the official map. It gives a longer spelling for one winner.
* [Romania](https://github.com/poliitika/elections/blob/main/docs/RO-EP-2019.md) used closed lists and independent ballot options 14–16. We verified the first 32 awards on six lists against the register, specimen and signed result. List 1’s ninth seat was deferred. No independent won.
* [Slovakia](https://github.com/poliitika/elections/blob/main/docs/SK-EP-2019.md) allowed up to two preferences. We kept the printed positions after 12 withdrawals. All 13 initial winners reached the 3% preference threshold and received 547,960 marks in total. The second seat on list 14 was deferred.
* [Slovenia](https://github.com/poliitika/elections/blob/main/docs/SI-EP-2019.md) allowed one preference. All eight winners qualified for priority. We used the original positions on the approved lists and retained the spellings in the DVK results.
* [Spain](https://github.com/poliitika/elections/blob/main/docs/ES-EP-2019.md) used closed lists. We checked all 54 winners in order of award, including two on corrected list 24. We kept the nomination spellings and flagged seven differences in the proclamation.
* [Sweden](https://github.com/poliitika/elections/blob/main/docs/SE-EP-2019.md) elected eleven candidates by preference and nine in list order. All 20 appear in the election authority’s decision and received 1,045,085 marks. We retained the gap at position 4 on list 17248.
* [United Kingdom](https://github.com/poliitika/elections/blob/main/docs/GB-EP-2019.md) used closed lists in eleven regions. The first positions on the winning lists account for all 70 seats. In Northern Ireland the ballot numbers run across all eleven candidates. The three winners received 357,870 first preferences. Read the ballot type on each district.

## European Parliament in 2014

We verified [655 initial wins](https://github.com/poliitika/elections#european-parliament-in-2014). The six [Estonian winners](#european-parliament-20042019) and 634 of the other 649 have a [person link](https://github.com/poliitika/people/blob/main/docs/PUBLICATION.md#european-parliament-in-2014).

* [Austria](https://github.com/poliitika/elections/blob/main/docs/AT-EP-2014.md) elected 18 candidates from nine lists. List number 3 was blank. The winners received 338,141 of 452,894 preferences.
* [Belgium](https://github.com/poliitika/elections/blob/main/docs/BE-EP-2014.md) elected 21 principal candidates in three colleges. Their 3,024,363 preference marks exclude substitute positions. Two Dutch college seats depend on transfers.
* [Bulgaria](https://github.com/poliitika/elections/blob/main/docs/BG-EP-2014.md) elected 17 candidates. The winners received 329,050 preference marks. The allocation excludes a higher ranked candidate on list 29.
* [Croatia](https://github.com/poliitika/elections/blob/main/docs/HR-EP-2014.md) allowed one preference. Five of the eleven winners reached the 10% threshold. The winners received 504,266 preference marks.
* [Cyprus](https://github.com/poliitika/elections/blob/main/docs/CY-EP-2014.md) allowed two preferences on one list. The six winners received 176,877 marks. The published returns do not establish original ballot positions.
* [Czechia](https://github.com/poliitika/elections/blob/main/docs/CZ-EP-2014.md) had 849 valid candidates on 38 lists. We kept the original positions after ten exclusions. The 21 winners received 444,059 preferences.
* [Denmark](https://github.com/poliitika/elections/blob/main/docs/DK-EP-2014.md) elected 13 candidates by personal votes after two stages of seat allocation. The winners received 1,381,514 of the 1,716,651 preference votes.
* [Finland](https://github.com/poliitika/elections/blob/main/docs/FI-EP-2014.md) numbered candidates 2–252 nationally. The Ministry of Justice returns give the 13 winners a total of 760,248 personal votes.
* [France](https://github.com/poliitika/elections/blob/main/docs/FR-EP-2014.md) elected 74 candidates on closed lists in eight constituencies. In the overseas constituency the Atlantic seat went to the third candidate on the list.
* [Greece](https://github.com/poliitika/elections/blob/main/docs/GR-EP-2014.md) allowed four preferences. We checked all 1,298 list positions and the 3,448,216 marks for the 21 winners.
* [Hungary](https://github.com/poliitika/elections/blob/main/docs/HU-EP-2014.md) used eight closed lists. We verified all 21 winning positions. The draw number for the final column in the printed allocation table differs from the register and electronic return.
* [Ireland](https://github.com/poliitika/elections/blob/main/docs/IE-EP-2014.md) used the single transferable vote in three constituencies. We verified all 27 counts. The eleven winners received 1,010,346 first preferences.
* [Italy](https://github.com/poliitika/elections/blob/main/docs/IT-EP-2014.md) elected 73 candidates across five districts. We counted proclamation rows within each district list after resolving the choices of candidates elected in several districts.
* [Latvia](https://github.com/poliitika/elections/blob/main/docs/LV-EP-2014.md) numbered candidates within each list. We verified the eight winners against CVK Decision 50 and retained the original positions on the nominations. The individual marks and final ranking scores remain unknown.
* [Lithuania](https://github.com/poliitika/elections/blob/main/docs/LT-EP-2014.md) had 215 positions on ten lists. The eleven winners received 799,154 preferences. We retained their original positions before preference ranking.
* [Luxembourg](https://github.com/poliitika/elections/blob/main/docs/LU-EP-2014.md) used a national ballot with up to six votes. We record personal marks from the final return, separate from list-box votes.
* [Malta](https://github.com/poliitika/elections/blob/main/docs/MT-EP-2014.md) used the single transferable vote. The six winners received 146,076 first preferences. Their positions follow the count order within each group. We have yet to verify the printed ballot.
* [Netherlands](https://github.com/poliitika/elections/blob/main/docs/NL-EP-2014.md) elected 23 candidates by preference and three in list order. We checked all 26 original positions. The winners received 3,791,762 votes.
* [Poland](https://github.com/poliitika/elections/blob/main/docs/PL-EP-2014.md) elected 51 candidates on 130 district lists. The winners received 3,521,516 votes. We preserved gaps in the original numbering.
* [Portugal](https://github.com/poliitika/elections/blob/main/docs/PT-EP-2014.md) used 16 closed lists. We checked all 21 winning positions against the corrected return.
* [Romania](https://github.com/poliitika/elections/blob/main/docs/RO-EP-2014.md) elected 31 list candidates and the independent at number 22 with 379,582 votes. Use the rows in section l of the BEC return for list winners. The original list positions remain open.
* [Slovakia](https://github.com/poliitika/elections/blob/main/docs/SK-EP-2014.md) had 332 candidates after one revocation. We preserved the original positions on list 11. The 13 winners received 351,085 preference marks.
* [Slovenia](https://github.com/poliitika/elections/blob/main/docs/SI-EP-2014.md) elected seven candidates by preference and one by list order. The eight received 174,441 preference marks.
* [Spain](https://github.com/poliitika/elections/blob/main/docs/ES-EP-2014.md) had 2,106 regular positions on 39 closed lists. The order of two quotients in the proclamation did not affect the 54 awards.
* [Sweden](https://github.com/poliitika/elections/blob/main/docs/SE-EP-2014.md) elected 14 candidates by preference and six in list order. All 20 appear on formally submitted lists and received 1,197,144 preferences in total.
* [United Kingdom](https://github.com/poliitika/elections/blob/main/docs/GB-EP-2014.md) returned 70 candidates on closed lists in Great Britain and Gibraltar. The three Northern Ireland winners received 374,414 first preferences between them.

## European Parliament in 2009

We verified [637 initial wins](https://github.com/poliitika/elections#european-parliament-in-2009). All six [Estonian winners](#european-parliament-20042019) and 619 of the 631 below have [person links](https://github.com/poliitika/people/blob/main/docs/PUBLICATION.md#european-parliament-in-2009).

* [Austria](https://github.com/poliitika/elections/blob/main/docs/AT-EP-2009.md) elected 17 candidates. The winners received 323,524 preferences. On list 2 the candidate in second position ranked first. The two additional seats from 2011 are separate.
* [Belgium](https://github.com/poliitika/elections/blob/main/docs/BE-EP-2009.md) elected 22 principals across three colleges. Their 3,528,516 personal marks precede the transfers used in the award. We excluded all 202 substitute positions.
* [Bulgaria](https://github.com/poliitika/elections/blob/main/docs/BG-EP-2009.md) elected 17 candidates. We checked all 11,639 section returns. The 17 winners received 313,458 preferences. Votes credited to lists and the independent exceed the published valid total by eight.
* [Cyprus](https://github.com/poliitika/elections/blob/main/docs/CY-EP-2009.md) elected six candidates from four lists. We checked 1,124 polling centres. The contemporary report gives personal marks for three winners. The other three counts and all ballot positions remain unverified.
* [Czechia](https://github.com/poliitika/elections/blob/main/docs/CZ-EP-2009.md) elected 22 candidates who received 589,310 preferences. We kept the original positions after 32 exclusions. List 17 received 1,501 valid list votes despite having no eligible candidates.
* [Denmark](https://github.com/poliitika/elections/blob/main/docs/DK-EP-2009.md) elected 13 candidates by personal votes. Their 1,420,321 preferences agree with table 18 of the national report. The original ballot positions remain unverified.
* [Finland](https://github.com/poliitika/elections/blob/main/docs/FI-EP-2009.md) elected 13 candidates with 760,481 personal votes. Numbers 182–201 competed as one alliance. One winner still needs independent identity evidence.
* [France](https://github.com/poliitika/elections/blob/main/docs/FR-EP-2009.md) elected 72 candidates from 38 lists across eight constituencies. We verified all three overseas sections and left two original list positions open.
* [Greece](https://github.com/poliitika/elections/blob/main/docs/GR-EP-2009.md) elected 22 candidates on six closed lists. We checked the 132 positions on those lists and all 57 area returns. The other 21 list sizes remain unverified.
* [Hungary](https://github.com/poliitika/elections/blob/main/docs/HU-EP-2009.md) elected 22 members from four closed lists. We checked all 330 nominations and reproduced the 88 published quotients. The turnout figures include 831 more participants than counted ballots.
* [Ireland](https://github.com/poliitika/elections/blob/main/docs/IE-EP-2009.md) returned three winners in each of four constituencies. We reconciled 28 counts. The winners received 1,016,604 first preferences.
* [Italy](https://github.com/poliitika/elections/blob/main/docs/IT-EP-2009.md) proclaimed 72 distinct winners across five districts. We used the order of winners within each district list in the 10 July gazette after district choices.
* [Latvia](https://github.com/poliitika/elections/blob/main/docs/LV-EP-2009.md) elected eight candidates. We verified their original positions from the Gazette and their election from CVK Decision 49. Individual marks remain unavailable. One link is open.
* [Lithuania](https://github.com/poliitika/elections/blob/main/docs/LT-EP-2009.md) elected 12 candidates who received 617,305 preference marks. All 262 original positions agree with the ranking tables. Preserve the three numbering gaps on lists 2 and 5.
* [Luxembourg](https://github.com/poliitika/elections/blob/main/docs/LU-EP-2009.md) elected six candidates. We counted their 327,710 personal marks separately from votes credited through the list box.
* [Malta](https://github.com/poliitika/elections/blob/main/docs/MT-EP-2009.md) elected five candidates with 140,528 first preferences. Two reached quota and the final three won at count 29. The conditional sixth seat is separate.
* [Netherlands](https://github.com/poliitika/elections/blob/main/docs/NL-EP-2009.md) awarded 20 seats by preference and five in list order. The winners received 3,736,413 votes. The totals for all 289 candidates agree across the 19 reporting areas and the national return.
* [Poland](https://github.com/poliitika/elections/blob/main/docs/PL-EP-2009.md) elected 50 candidates in 13 districts. They received 4,026,800 personal votes. We preserved four gaps in the original lists and kept 790 votes at list level.
* [Portugal](https://github.com/poliitika/elections/blob/main/docs/PT-EP-2009.md) elected 22 candidates on closed lists. We excluded the 77 substitutes from the 286 regular nominations.
* [Romania](https://github.com/poliitika/elections/blob/main/docs/RO-EP-2009.md) elected 32 list candidates and one independent. We kept the order of winners within each list in the declaration. The independent at number 8 received 204,280 votes.
* [Slovakia](https://github.com/poliitika/elections/blob/main/docs/SK-EP-2009.md) elected 13 candidates who received 583,685 preference marks. We checked all 77 positions on the six winning lists. The count of 184 registrations includes 21 positions we could verify only in aggregate.
* [Slovenia](https://github.com/poliitika/elections/blob/main/docs/SI-EP-2009.md) elected six candidates by preference and one by list order. The winners received 231,660 preferences. The national declaration and archive differ by 46 marks for two unelected candidates.
* [Spain](https://github.com/poliitika/elections/blob/main/docs/ES-EP-2009.md) elected 50 candidates on six closed lists. The national nominations skip list numbers 16 and 33. All 50 declarations agree with the quotient order.
* [Sweden](https://github.com/poliitika/elections/blob/main/docs/SE-EP-2009.md) elected 13 candidates by personal votes and five in printed order. All 18 winners stood on formally submitted lists and received 1,131,174 personal votes in total.
* [United Kingdom](https://github.com/poliitika/elections/blob/main/docs/GB-EP-2009.md) returned 72 members. The House of Commons Library’s regional tables confirm all 69 closed-list winners in the calculated order. The three Northern Ireland winners received 297,423 first preferences. The official count omits ballot numbers.

## European Parliament in 2004

We verified [633 initial wins](https://github.com/poliitika/elections#european-parliament-in-2004). The six [Estonian winners](#european-parliament-20042019) and 609 of the 627 winners below have [person links](https://github.com/poliitika/people/blob/main/docs/PUBLICATION.md#european-parliament-in-2004).

* [Austria](https://github.com/poliitika/elections/blob/main/docs/AT-EP-2004.md) returned 18 members. The winners received 209,628 preferences. Position 3 took the sole seat of list 3 after clearing the 7% preference threshold.
* [Belgium](https://github.com/poliitika/elections/blob/main/docs/BE-EP-2004.md) awarded 24 seats in three colleges. Transfers changed the winners on five lists. The winners received 3,926,544 preference marks before transfers.
* [Cyprus](https://github.com/poliitika/elections/blob/main/docs/CY-EP-2004.md) elected six members. The 15 June report gives them 202,106 preference marks. The last seat went to a list with 37 more votes than its closest rival.
* [Czechia](https://github.com/poliitika/elections/blob/main/docs/CZ-EP-2004.md) returned 24 members with 995,659 preferences. On list 6 the candidate at position 10 moved up to second, displacing position 9.
* [Denmark](https://github.com/poliitika/elections/blob/main/docs/DK-EP-2004.md) elected 14 members by personal votes after the allocation between and within alliances. The winners received 1,135,212 preferences. We omit unverified ballot positions.
* [Finland](https://github.com/poliitika/elections/blob/main/docs/FI-EP-2004.md) returned 14 members with 903,312 personal votes. Numbers 145–164 formed an electoral alliance. Two winners still need independent identity evidence.
* [France](https://github.com/poliitika/elections/blob/main/docs/FR-EP-2004.md) elected 78 members in eight constituencies. All 40 winning lists returned candidates in the order of the amended register.
* [Greece](https://github.com/poliitika/elections/blob/main/docs/GR-EP-2004.md) returned 24 members on five closed lists. We checked the winning positions against the seat totals for all 23 lists. The full list lengths remain unknown.
* [Hungary](https://github.com/poliitika/elections/blob/main/docs/HU-EP-2004.md) elected 24 members from four closed lists. Decision 89/2004 gives the original positions of the winners. The draw order of the eight lists remains unverified.
* [Ireland](https://github.com/poliitika/elections/blob/main/docs/IE-EP-2004.md) returned 13 members in four constituencies. The winners received 1,040,883 first preferences. Six reached quota and seven won below quota.
* [Italy](https://github.com/poliitika/elections/blob/main/docs/IT-EP-2004.md) returned 78 members in five districts. The 16 July gazette gives the winners after district choices and waivers. We recorded the order within each district list.
* [Latvia](https://github.com/poliitika/elections/blob/main/docs/LV-EP-2004.md) elected nine candidates. CVK Decision 37 gives the awards. The Gazette nominations establish the original list positions. Preference scores remain unknown.
* [Lithuania](https://github.com/poliitika/elections/blob/main/docs/LT-EP-2004.md) elected 13 members who received 1,211,101 preference marks. The ranking tables cover all 241 candidates. We kept both gaps in the original numbering.
* [Luxembourg](https://github.com/poliitika/elections/blob/main/docs/LU-EP-2004.md) returned six members. They received 134,160 personal marks. The 26 June return establishes the winners and supersedes the provisional totals.
* [Malta](https://github.com/poliitika/elections/blob/main/docs/MT-EP-2004.md) elected five members over 18 counts. They received 145,297 first preferences. The group positions follow the count workbook.
* [Netherlands](https://github.com/poliitika/elections/blob/main/docs/NL-EP-2004.md) awarded 21 seats by preference and six in list order. The 27 winners received 3,998,731 votes. The published results for 276 candidates reproduce all 15 official list totals. The original declaration remains unchecked.
* [Poland](https://github.com/poliitika/elections/blob/main/docs/PL-EP-2004.md) returned 54 members with 2,445,801 personal votes. We checked all 1,887 positions against the protocol. District 8 list 3 skips position 3.
* [Portugal](https://github.com/poliitika/elections/blob/main/docs/PT-EP-2004.md) elected 24 members from four closed lists. List 10 shows only 23 regular entries. The first 12 won. We checked all winners against the national declaration.
* [Slovakia](https://github.com/poliitika/elections/blob/main/docs/SK-EP-2004.md) awarded seven seats by preference and seven in list order. The 14 winners received 350,414 marks. Voters could mark one candidate.
* [Slovenia](https://github.com/poliitika/elections/blob/main/docs/SI-EP-2004.md) awarded four of seven seats by preference and three in list order. Position 7 took the only seat of list 12. The winners received 217,495 preferences.
* [Spain](https://github.com/poliitika/elections/blob/main/docs/ES-EP-2004.md) elected 54 members from five closed lists. We excluded substitutes and preserved the gap at list 17. Two winning positions still need independent identity evidence.
* [Sweden](https://github.com/poliitika/elections/blob/main/docs/SE-EP-2004.md) awarded 14 seats by preference and five in printed order. All 19 winners stood on formally submitted lists and received 984,514 personal votes.
* [United Kingdom](https://github.com/poliitika/elections/blob/main/docs/GB-EP-2004.md) elected 75 members on closed lists. The three Northern Ireland winners received 411,466 first preferences. Their original ballot positions remain unverified.

## European Parliament in 1999

We checked [527 initial wins](https://github.com/poliitika/elections#european-parliament-in-1999) in fourteen countries. Of these, 524 have [person links](https://github.com/poliitika/people/blob/main/docs/PUBLICATION.md#european-parliament-in-1999).

* [Austria](https://github.com/poliitika/elections/blob/main/docs/AT-EP-1999.md) elected 21 members. We calculated the initial awards from all 238 preference counts and the nomination order under § 77. The winners received 189,752 preferences. The separate declaration remains unchecked.
* [Belgium](https://github.com/poliitika/elections/blob/main/docs/BE-EP-1999.md) declared 25 winners in three language colleges. We used the 1 July table and excluded the four later replacements. Rows restart at one within each college list.
* [Denmark](https://github.com/poliitika/elections/blob/main/docs/DK-EP-1999.md) elected 16 members with 1,095,900 personal votes. We checked all 205 candidates in the ministry’s return. The original printed positions remain unknown.
* [Finland](https://github.com/poliitika/elections/blob/main/docs/FI-EP-1999.md) elected 16 members with 834,286 personal votes. In the [national workbook](https://stat.fi/tk/he/vaalit/vaalit99euro/vaalit1999eur_aanisuuruusj.xls), column A marks winners, B gives the nomination, C the votes and D the comparison figure. The winning rows are 13–23 and 25–29. The original candidate numbers remain unknown.
* [France](https://github.com/poliitika/elections/blob/main/docs/FR-EP-1999.md) elected 87 members from nine national lists. All winning positions match the register. The commission’s correction of the valid vote count left the seat allocation unchanged.
* [Greece](https://github.com/poliitika/elections/blob/main/docs/GR-EP-1999.md) elected 25 members from five lists. We checked the second table in Ikaria News against the Ministry’s seat totals and the European Parliament decision. Rows follow the report within each list. The original positions remain unknown.
* [Ireland](https://github.com/poliitika/elections/blob/main/docs/IE-EP-1999.md) elected 15 members. We checked 23 counts and recorded 925,596 first preferences for the winners. Positions restart at one in each constituency.
* [Italy](https://github.com/poliitika/elections/blob/main/docs/IT-EP-1999.md) elected 87 members. One winner chose district III. The second notice names the four winners in the other districts. Rows restart at one within each district list.
* [Luxembourg](https://github.com/poliitika/elections/blob/main/docs/LU-EP-1999.md) marks six winners in its provisional return. The registered positions and rankings agree with both calculations of list seats. We flagged the awards and omitted provisional preference counts.
* [Netherlands](https://github.com/poliitika/elections/blob/main/docs/NL-EP-1999.md) returned 31 winners. Two preference winners moved ahead of others in the registered order. We checked the reconstructed names against the European Parliament decision. Personal vote totals remain unverified.
* [Portugal](https://github.com/poliitika/elections/blob/main/docs/PT-EP-1999.md) elected 25 members from four lists. We recorded the order of winners within each list in the national declaration. The original candidate positions remain unknown.
* [Spain](https://github.com/poliitika/elections/blob/main/docs/ES-EP-1999.md) elected 64 members from eight lists. We kept each candidate’s position on the national list. The order across lists in the proclamation differs from quotient order. Both checks give the same winners. The [236-vote difference in Barcelona](https://github.com/poliitika/elections/blob/main/docs/ES-EP-1999.md#votes-and-allocation) falls below the gap of 4,505 between the final winning quotient and the first losing one.
* [Sweden](https://github.com/poliitika/elections/blob/main/docs/SE-EP-1999.md) elected 14 members by preference and eight in list order. We checked their 1,286,170 personal votes against the contemporary return and the election volume.
* [United Kingdom](https://github.com/poliitika/elections/blob/main/docs/GB-EP-1999.md) elected 84 members on closed lists in Great Britain and three by single transferable vote in Northern Ireland. We checked the 84 positions using secondary regional tables. The three Northern Ireland winners received 503,000 first preferences.

## European Parliament in 1996

Of the [37 initial wins](https://github.com/poliitika/elections#european-parliament-in-1996), 32 have [person links](https://github.com/poliitika/people/blob/main/docs/PUBLICATION.md#european-parliament-in-1996).

* [Austria](https://github.com/poliitika/elections/blob/main/docs/AT-EP-1996.md) elected 21 members. We calculated the awards from the official nominations and all 288 preference counts. The winners received 388,800 preferences. The separate proclamation remains unchecked.
* [Finland](https://github.com/poliitika/elections/blob/main/docs/FI-EP-1996.md) elected 16 members with 1,312,942 personal votes. We checked all 207 candidates. The Swedish text of the declaration agrees with Statistics Finland for two counts misprinted in the Finnish web text.

## European Parliament in 1995

All [22 initial winners in Sweden](https://github.com/poliitika/elections/blob/main/docs/SE-EP-1995.md#initial-winners) have [person links](https://github.com/poliitika/people/blob/main/docs/PUBLICATION.md#european-parliament-in-1995). We checked their 841,616 personal votes against SCB’s table 6. Twelve winners have consistent positions across ballots. We omitted ambiguous positions for the other ten and documented all versions in the table.

## European Parliament in 1994

We checked [468 initial wins](https://github.com/poliitika/elections#european-parliament-in-1994) in eleven countries. Of these, 467 have [person links](https://github.com/poliitika/people/blob/main/docs/PUBLICATION.md#european-parliament-in-1994).

* [Belgium](https://github.com/poliitika/elections/blob/main/docs/BE-EP-1994.md) elected 25 members in three colleges. We used the winners named by CRISP. Rows restart at one within each college list. Original positions and personal marks remain unknown.
* [Denmark](https://github.com/poliitika/elections/blob/main/docs/DK-EP-1994.md) elected 16 members with 1,254,231 personal votes. We checked all 183 candidate totals and the elected and substitute ranks. The original printed positions remain unknown.
* [France](https://github.com/poliitika/elections/blob/main/docs/FR-EP-1994.md) elected 87 members. The electronic proclamation names 48 winners. We checked another 28 against the nominations and reconstructed 11 positions from the France Politique results table. The latter 39 records carry flags.
* [Greece](https://github.com/poliitika/elections/blob/main/docs/GR-EP-1994.md) elected 25 members from five lists. Rows follow the winners within each list in the Ikaria News report. We flagged one spelling difference.
* [Ireland](https://github.com/poliitika/elections/blob/main/docs/IE-EP-1994.md) elected 15 members. We checked all 36 counts in four constituencies. The winners received 635,197 first preferences. The two discrepancies concern later transfers.
* [Italy](https://github.com/poliitika/elections/blob/main/docs/IT-EP-1994.md) elected 87 members. One winner chose district IV. We used the second notice to fill the first rows vacated in I and III.
* [Luxembourg](https://github.com/poliitika/elections/blob/main/docs/LU-EP-1994.md) elected six members with 95,942 personal votes. We used the registered positions and the national count. List 4 position 1 retains the ballot name.
* [Netherlands](https://github.com/poliitika/elections/blob/main/docs/NL-EP-1994.md#individual-awards) elected 31 members. We used the winners marked in the secondary candidate tables. The eleven list totals disagree with the official count. We omitted individual votes.
* [Portugal](https://github.com/poliitika/elections/blob/main/docs/PT-EP-1994.md) elected 25 members from four lists. We recorded the order of winners within each list in the national declaration. The original ballot positions and list draw numbers remain unknown.
* [Spain](https://github.com/poliitika/elections/blob/main/docs/ES-EP-1994.md) elected 64 members from five lists. We kept the original nomination positions and flagged six differences between the nominations and the proclamation.
* [United Kingdom](https://github.com/poliitika/elections/blob/main/docs/GB-EP-1994.md) elected 84 members by plurality in Great Britain and three by single transferable vote in Northern Ireland. We recorded the winners’ votes or first preferences. Ballot order remains unknown.

## Finland and Latvia

These files cover all initial parliamentary winners in the fourteen elections below. We matched the results to the seat allocation for every constituency and list. The [identity checks](https://github.com/poliitika/people/blob/main/docs/ROADMAP.md#priority-contests) are separate. A person can win more than once.

| Election | Constituencies | Candidates | Initial wins | Linked wins |
| --- | ---: | ---: | ---: | ---: |
| Eduskunta 1995 | 15 | 2,083 | 200 | 12 |
| Eduskunta 1999 | 15 | 1,993 | 200 | 14 |
| Eduskunta 2003 | 15 | 2,029 | 200 | 129 |
| Eduskunta 2007 | 15 | 2,004 | 200 | 158 |
| Eduskunta 2011 | 15 | 2,315 | 200 | 195 |
| Eduskunta 2015 | 13 | 2,146 | 200 | 196 |
| Eduskunta 2019 | 13 | 2,468 | 200 | 198 |
| Eduskunta 2023 | 13 | 2,424 | 200 | 200 |
| Saeima 2010 | 5 | 1,234 | 100 | 30 |
| Saeima 2011 | 5 | 1,092 | 100 | 20 |
| Saeima 2014 | 5 | 1,156 | 100 | 35 |
| Saeima 2018 | 5 | 1,461 | 100 | 73 |
| Saeima 2022 | 5 | 1,829 | 100 | 100 |
| Saeima 2026 | 5 | 1,428 | 100 | 55 |

The [Statistics Finland workbooks](#checking-constituency-results) give 1,390,291 personal votes for the winners in 1995 and 1,347,001 in 1999. The [StatFin tables](https://github.com/poliitika/people/blob/main/docs/PUBLICATION.md#finland) give 1,374,767 personal votes for the winners in 2003 and 1,353,275 in 2007. The [Finnish inspection files](https://github.com/poliitika/elections/blob/main/docs/FI.md#2011-initial-winners) supply 5,648,109 personal votes for the 800 winners in 2011–2023. In [Latvia](https://github.com/poliitika/people/blob/main/docs/LATVIA.md#the-2014-election) we kept original list positions and omitted ranking scores. In 2014 the results XML gives no usable winner flag. We calculated the winners from the CC0 file and district seat counts. For 2010, 2011 and 2026 we recalculated the order within each constituency list using the list vote minus deletions plus positive marks. Ties go to the earlier original position. We matched all 300 winners from those three elections against the elected returns. The 2010 archive includes one removed entry in addition to the 1,234 registrations. See [how to check each entry](#checking-constituency-results).

## Lithuania

Each [Seimas winner](data/lt.json) has one candidacy. Of the 1,122 initial wins, 948 involved both ballots. The national lists filled 560 seats and the single-member districts filled 562. Four districts missed the turnout threshold in 1996 and two results were annulled in 2012. The 1997 and 2013 repeat elections are separate.

| Election | Winners on a list | Winners in a district contest | On both ballots | Initial wins | Linked wins |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1996 | 132 | 120 | 115 | 137 | 8 |
| 2000 | 138 | 117 | 114 | 141 | 19 |
| 2004 | 136 | 118 | 113 | 141 | 17 |
| 2008 | 137 | 124 | 120 | 141 | 15 |
| 2012 | 133 | 117 | 111 | 139 | 31 |
| 2016 | 139 | 131 | 129 | 141 | 28 |
| 2020 | 134 | 132 | 125 | 141 | 41 |
| 2024 | 138 | 124 | 121 | 141 | 141 |

Use `winning_tier` to count the actual seat. The first three numeric columns count the ballots contested by the eventual winners. For example, 23 list winners also reached a district runoff in 2024.

- For `list_ballot`, look up `list_number` (in 1996, `list_source_order`) in the election’s `mixed_member.list_results`. Read `position` in the original register at `registration_source` and `final_rank` in the results at `source`. Preserve gaps in the original numbers. We record `preference_votes` from 2008 onwards. Earlier ratings use different rules. In [1996](https://github.com/poliitika/people/blob/main/docs/LITHUANIA.md#the-1996-election-and-repeat-elections) list keys are one-based source indices. We derived ranks from the published order and omitted them for the two winners on unranked lists.
- For `single_member_ballot`, look up `district_code` in `mixed_member.single_member_results`. The registered `nomination` can differ from the national list. Check `first_round_votes` against `source` and any `runoff_votes` against `runoff_source`. Omit the runoff pair for first-round winners and candidates who did not advance.
- Use the top-level `source` to locate the entry and `elected_source` for the official initial win. Keep votes from each round and ballot separate. Check the [election totals](https://github.com/poliitika/elections/blob/main/docs/LT.md#definitions-and-ballot-coverage) and [identity checks and discrepancies](https://github.com/poliitika/people/blob/main/docs/LITHUANIA.md#checking-the-winning-entries).

## Estonia

| Evidence | Candidacies | Linked to a person |
| --- | ---: | ---: |
| Riigikogu results, 1992–2023 | 9,434 | 1,833 |
| Municipal candidate lists, 2013, 2021 and 2025 | 21,091 | 21,091 |
| Municipal winning results, 2013, 2017, 2021 and 2025 | 8,081 | 6,346 |
| European Parliament candidate list, 2024 | 7 | 7 |
| European Parliament winning results, 2004–2024 | 31 | 31 |
| Total | 38,644 | 29,308 |

The four candidate lists have partial coverage. Their entries establish candidacy only. The 7,601 unlinked Riigikogu results and 1,735 unlinked council wins retain their ballot names. See [coverage and discrepancies](https://github.com/poliitika/people/blob/main/docs/COVERAGE.md). The [open data terms](https://www.valimised.ee/et/valimiste-arhiiv/valimiste-avaandmed) may differ for historical archives.

## Initial Riigikogu mandates

The nine elections account for **909 mandates**, 101 per election. A person can win more than once. Follow `elected: true` to find the winners, including those without a person ID. The initial result does not establish who took office or later served as a substitute.

| Official allocation | Personal | District | Compensation | Winners linked to a person | Winners awaiting a link |
| --- | ---: | ---: | ---: | ---: | ---: |
| [1992](https://www.vvk.ee/varasemad/r92/vtl_viis.stm) | 17 | 24 | 60 | 91 | 10 |
| [1995](https://www.vvk.ee/varasemad/r95/vtl_viis.stm) | 15 | 34 | 52 | 96 | 5 |
| [1999](https://www.vvk.ee/varasemad/r99/vtl_viis.stm) | 11 | 44 | 46 | 95 | 6 |
| [2003](https://www.vvk.ee/varasemad/r03/tulemus/mandaat_omand.html) | 14 | 60 | 27 | 97 | 4 |
| [2007](https://www.vvk.ee/varasemad/r07/tulemus/mandaat_omand.html) | 10 | 65 | 26 | 98 | 3 |
| [2011](https://www.vvk.ee/varasemad/rk2011/mandate_acquisition.html) | 14 | 68 | 19 | 98 | 3 |
| [2015](https://rk2015.vvk.ee/acquired-mandates.html) | 13 | 66 | 22 | 99 | 2 |
| [2019](https://rk2019.valimised.ee/et/election-result/acquired-mandates.html) | 13 | 68 | 20 | 99 | 2 |
| [2023](https://opendata.valimised.ee/api/RK_2023/RESULTS.xml) | 9 | 66 | 26 | 101 | 0 |
| Total | 116 | 495 | 298 | 874 | 35 |

For 1992–2019 we matched each published mandate to one result in the same election by registration number, ballot name ignoring case, votes and district where shown. Earlier compensation tables omit the district. We used the district of candidacy in the returns. The [2019 result XML](https://www.valimised.ee/sites/default/files/2022-02/RK2019_election_result_data.zip) confirms all 101 winners. The 2023 XML gives an explicit result for all 968 candidates, including 867 who did not win. For earlier years we recorded the winners only.

We reconciled all nine allocations by type, electoral group and district with the [elections snapshot](https://github.com/poliitika/elections/tree/6f42b79c1ecb49054ba5cb837241cad7653b02b6). See the [district discrepancies in 1995 and 1999](https://github.com/poliitika/elections/blob/main/docs/CONTRIBUTING.md#electoral-districts) and the [independent identity checks](https://github.com/poliitika/people/blob/main/docs/COVERAGE.md#cross-election-evidence).

## European Parliament 2004–2019

All **24 initial mandates** have [verified person links](https://github.com/poliitika/people/blob/main/docs/COVERAGE.md#european-parliament-20042019). Each election used one national constituency. We checked the full allocation tables against the official winners and reconciled candidate counts, votes and initial seats by electoral group. The snapshot contains only the initial winners from these four elections. The remaining 326 appearances are outside this batch.

| Allocation | Candidates | Valid votes | Initial seats | Official winners |
| --- | ---: | ---: | ---: | --- |
| [2004](https://www.vvk.ee/varasemad/ep04/tulemus/mandaat_jaotus.html) | 95 | 232,230 | 6 | [VVK](https://www.vvk.ee/varasemad/ep04/tulemus/liikmed.html) |
| [2009](https://www.vvk.ee/varasemad/ep09/index.php?id=11211) | 101 | 396,982 | 6 | [VVK](https://www.vvk.ee/varasemad/ep09/index.php?id=11250) |
| [2014](https://ep2014.vvk.ee/mandates.html) | 88 | 328,493 | 6 | [VVK](https://ep2014.vvk.ee/ep-members.html) |
| [2019](https://ep2019.valimised.ee/et/elected-members/index.html) | 66 | 332,104 | 6 | [State Electoral Office](https://ep2019.valimised.ee/et/elected-members/acquired-mandates.html) |

We checked the d’Hondt quotients for every row. The [2009 law, § 61](https://www.riigiteataja.ee/akt/13117053) awarded party seats in registered list order. Five winners came from closed lists and have no individual ballot number or vote count. The independent winner had a personal number and 102,460 votes. In 2004, 2014 and 2019, personal votes determined the order within a list.

The [2014 XML](https://www.valimised.ee/sites/default/files/2022-02/EP2014_election_result_data.zip) and [2019 XML](https://www.valimised.ee/sites/default/files/2022-02/EP2019_election_result_data.zip) match the allocation tables by candidate number, name, electoral group and votes. In 2019 the file marks seven winners. The [constitutive session](https://results.elections.europa.eu/en/national-results/estonia/2019-2024/constitutive-session/) had six Estonian seats. The seventh quotient belongs to the [additional seat effective 1 February 2020](https://www.europarl.europa.eu/news/en/press-room/20200130IPR71407/redistribution-of-seats-in-the-european-parliament-after-brexit). We count the first six as initial wins. The election record documents the later seat.

## European Parliament 2024

We checked all 78 candidates against Estonia's [final results](https://opendata.valimised.ee/api/EP_2024/RESULTS.xml) and [candidate report](https://opendata.valimised.ee/api/EP_2024/ELECTION_CANDIDATES.xml). Registration numbers, ballot names and groups matched. The individual votes sum to 367,975. The seven initial winners reconcile with the seat counts by list in the nationwide constituency. This election has no Riigikogu mandate types.

The snapshot includes all seven winning results and seven different entries supported by the candidate list alone. The 64 other appearances remain outside the snapshot. See the [identity checks](https://github.com/poliitika/people/blob/main/docs/COVERAGE.md#european-parliament-2024).

## Initial municipal council mandates

We checked 8,081 initial wins in 451 council elections. The official allocations for [2013](https://github.com/poliitika/elections/blob/main/docs/CONTRIBUTING.md#2013-municipal-group-coverage), [2017](https://github.com/poliitika/elections/blob/main/docs/CONTRIBUTING.md#initial-council-mandates-in-2017) and [2021 and 2025](https://github.com/poliitika/elections/blob/main/docs/CONTRIBUTING.md#initial-council-mandates-in-2021-and-2025) agree with the winners by council, nomination group and mandate type. The 2021 results correct a reversal of the seat counts for Narva and Narva-Jõesuu in the archive candidate table.

| Results | Councils | Districts | Initial seats | Linked wins | Awaiting a link |
| --- | ---: | ---: | ---: | ---: | ---: |
| [2013](https://www.valimised.ee/sites/default/files/2022-02/KOV2013_election_result_data.zip) | 215 | 222 | 2,951 | 2,949 | 2 |
| [2017](https://www.valimised.ee/sites/default/files/2022-02/KOV2017_election_result_data.zip) | 79 | 106 | 1,729 | 0 | 1,729 |
| [2021](https://opendata.valimised.ee/api/KOV_2021/RESULTS.xml) | 79 | 89 | 1,717 | 1,716 | 1 |
| [2025](https://opendata.valimised.ee/api/KOV_2025/RESULTS.xml) | 78 | 85 | 1,684 | 1,681 | 3 |

In 2013 we matched all 2,951 winners to the [candidate list](https://www.valimised.ee/sites/default/files/2023-05/KOV_2013_CANDIDATE_LIST.csv) by council, registration number, ballot name and nomination. The 215 council reports supply the district, votes and outcome. We kept the IDs for 1,330 existing list entries and added 1,621 results. The [identity review](https://github.com/poliitika/people/blob/main/docs/COVERAGE.md#municipal-councils-in-2013) also resolved one 2021 win and one 2025 win. The archive accounts for two fewer votes than the statistical volume. We used the published candidate totals without adjusting them.

For 2017 we checked all 11,804 entries in the State Electoral Office’s [council returns](https://www.valimised.ee/sites/default/files/2022-02/KOV2017_election_result_data.zip) against the published totals. For each of the 1,729 initial wins we matched the registration number, ballot spelling, votes and nomination to the council’s elected table. We assigned candidacy IDs, normalized the nomination fields and classified the 41 Tartu list seats as district mandates under § 56. The [source data](https://www.valimised.ee/et/valimiste-arhiiv/valimiste-avaandmed) carry a [CC BY 4.0 licence](https://creativecommons.org/licenses/by/4.0/). The reports identify winners within that election. [Independent evidence](https://github.com/poliitika/people/blob/main/docs/COVERAGE.md#municipal-councils-in-2017) is still needed for person links.

For [2021](https://opendata.valimised.ee/api/KOV_2021/ELECTION_CANDIDATES.xml) and [2025](https://opendata.valimised.ee/api/KOV_2025/ELECTION_CANDIDATES.xml) we matched each winning result to one official ballot entry by council, district, candidate number, both name fields and nomination. We replaced 1,643 list entries with results under their existing IDs and added 1,758 results. See the [identity checks](https://github.com/poliitika/people/blob/main/docs/COVERAGE.md#municipal-councils-in-2021-and-2025). An initial win does not establish a date of taking office.

Use the election ID, council code and ballot number together. The 2,951 winners in 2013 share 248 distinct numbers. The 1,729 winners in 2017 share 305. The 1,717 winners in 2021 share 272 distinct numbers. In 2025 there are 251 numbers for 1,684 winners. District numbers also repeat across councils. The local alliance field describes the type of nomination only. No local alliance names or affiliations are stored.

## Reading the snapshot

Each `data/<country_code>.json` contains `sources`, `retrieved_on`, `country_code` and `candidacies`. Allocate each `<country_code>:candidacy:<uuid4>` once, separately from the person's ID. The current model allows one candidacy per person per election. A national compensation list does not create another candidacy. Check other electoral systems before applying these rules.

**Check for `candidate_list_row` first, then `winning_tier` for [Seimas winners](#lithuania).** All records have an `election_id` and a listed official HTTPS `source`.

- A candidate list entry also has a required `person_id` and `candidate_list_row`. Count CSV data records after the header or XML `candidate` elements in document order, starting at one. Use the [report version and source checks](https://github.com/poliitika/people/blob/main/docs/COVERAGE.md#sources-and-identification). The row locates the entry in that report only. Keep the candidacy ID if a result is later verified and replaces the list entry.
- Other result records use the fields below. A ballot label describes only that contest. Never infer party membership.

| Field | Meaning |
| --- | --- |
| `person_id` | Optional link to the [person index for the same country](https://github.com/poliitika/people#country-files). Omit when unresolved. Reuse the same verified UUID across elections and countries. No country prefix. |
| `ballot_name` | Required only when `person_id` is absent. Otherwise read `people[person_id].name_history[candidacy_id]` if present, then the person's `ballot_name`, falling back to `name`. For display use the person's `name`. Never match identities by name alone. |
| `election_id`, `district_code` | Look up `elections[election_id].districts[district_code]` for national elections. For council results, use the local district under the council below. |
| `council_code` | Required for municipal results. Preserve leading zeros. Check `municipal.councils[council_code].district_candidates[district_code]`. |
| `ballot_number` | Candidate number or original [list position](#european-parliament-list-ballots-in-2024) as a string. Estonia uses election-wide numbering for national contests and requires a number per council for municipal results. In [Finland from 2003 through 2023](https://github.com/poliitika/elections/blob/main/docs/FI.md#2003-initial-winners) each constituency starts at 2. In [Latvia from 2010 through 2026](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-the-1-october-2022-election) use the original position within the list and constituency. Never use a number to match people across elections. |
| `party_id` **or** `other_list_name` **or** `alliance: true` **or** `independent: true` **or** `combined_nominations: true` | Exactly one. Use the last category only for combined constituency associations in the 1995 and 1999 Finnish parliamentary workbooks. Use `results` for national contests or `municipal.results` for local contests. Match the party ID, election-time list name, combined local alliances or combined independents. |
| `result_row` | In Finland in 1995 and 1999, one-based row of the cited results workbook, including headings and blank rows. For European elections count winners in source order within each college list in Belgium (1994 and 1999), each district list in Italy (1994–2024) or each national list in Greece and Portugal (1994 and 1999) and Romania (2009 and 2014). Omit `ballot_number`. |
| `source` | HTTPS evidence of candidacy, also listed in `sources`. The country notes identify results taken from secondary sources. |
| `votes` | Optional individual vote count. Omit unknown values; zero is a known result. For `list` and `list_or_candidates`, only independents can have a `votes` count. |
| `preference_votes` | Marks for this candidate on a [European Parliament list ballot](#european-parliament-list-ballots-in-2024). Omit when unknown or unavailable. |
| `elected`, `elected_source` | Optional pair. Use `true` for an initial win and `false` for an explicit negative result. Omit both when unverified. Cite the official outcome in `sources`, even when the result uses the same URL. |
| `mandate_type` | For winners in elections with `mandates_by_type`, record `personal`, `district` or `compensation`. |
| `flags` | Optional sourced questions about an otherwise verified record. |

### Checking constituency results

The parliamentary [1995](https://stat.fi/tk/he/vaalit/vaalit95/risvaa.xls) and [1999](https://stat.fi/tk/he/vaalit/vaalit99/ehdokas.xls) workbooks each have one sheet. Check `result_row` against the cited file version. Column A gives the surname-first spelling with a leading star for winners, B the votes and C the comparison figure. The reports group constituency associations together. This includes the Åland seat in each election. See the [printed result checks](https://github.com/poliitika/people/blob/main/docs/ROADMAP.md#finland-in-1995-and-1999).

| Workbook | Candidate row range | SHA-256 |
| --- | --- | --- |
| 1995 | 15–2,825 | `d29ec5b6f61c8a7f8ed5363638044abcf8aec95587dd5d6555c07b6c73666991` |
| 1999 | 16–3,086 | `005aa1c175cf105faccfddb9619d074ef5a7c157e5510d6f3595bbccfcfec82f` |

A Finnish ballot number needs its constituency. The [2015 nomination file](https://github.com/poliitika/elections/blob/main/docs/FI.md#2015-initial-winners) uses literal quotation marks in given names. Preserve them when reading the semicolon-delimited fields. Two joint lists shared a name in 2019. Check `district_candidates` to distinguish them. Use `district_seats` as the limit for winning entries from each group in that district.

In Latvia, original positions and final ranks can differ. In [1993](https://github.com/poliitika/elections/blob/main/docs/LV.md#5th-saeima-1993), [1995](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-30-september-and-1-october-1995), [1998](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-the-3-october-1998-election), [2002](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-the-5-october-2002-election) and [2006](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-the-7-october-2006-election), the same person could stand in several constituencies. The current model cannot describe all those placements together. The 2010 and 2011 elected tables number winners separately from the ballot. For [2010](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-the-2-october-2010-election), the detailed returns give original positions under `Numurs sarakstā`. The [original list](https://www.vestnesis.lv/ta/id/217476) has 13 positions on list 13 in Kurzeme. [CVK Decision No. 52](https://www.vestnesis.lv/ta/id/217505) excluded position 9. Validation accepts positions 1–8 and 10–13 for the 12 registrations there. Use the [2011 published lists](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-the-17-september-2011-election) for original positions. In the 2014 XML use `NrSar` from `PamatTabulas/Kandidati`. The same field in the results gives the final rank. The 2022 CVK returns left gaps on list 9 at position 7 in Latgale and 14 in Kurzeme, and on list 17 at position 11 in Rīga. In 2011, 2014, 2018 and 2026 the positions run from one through the full count in each district list. Keep the election, district, exact list label and position together. Omit candidate scores, marks and list votes from `votes`.

## 1919 Constituent Assembly sources

The Constituent Assembly was elected on 5–7 April 1919. The election committee's notice accounts for all ten numbered lists and gives the members as of the opening on 23 April. The Riigikogu's roster covers members who served over the life of the Assembly. [Election overview](https://www.riigikogu.ee/tutvustus-ja-ajalugu/riigikogu-ajalugu/asutav-kogu/) · [Election committee notice, 30 April, pp. 229–230](https://dea.digar.ee/?a=d&d=AKriigiteataja19190430.2.16) · [Member roster](https://www.riigikogu.ee/tutvustus-ja-ajalugu/riigikogu-ajalugu/asutav-kogu/juhatus-ja-liikmed/)

*Waba Maa* and *Rajalane* report the same lengths for lists 1–10, totaling 607 list positions. The identified prints cover **294 of those 607 positions**. Five lists are fully represented at their reported lengths (1, 4, 5, 9 and 10). The other five lists have 313 positions still to locate. [Waba Maa, 11 March, p. 1](https://dea.digar.ee/?a=d&d=wabamaa19190311.1.1) · [Rajalane, 22 March, p. 1](https://dea.digar.ee/?a=d&d=rajalane19190322.1.1)

| List | Reported length | Positions found |
| ---: | ---: | ---: |
| 1 | 3 | 3 |
| 2 | 99 | 30 |
| 3 | 120 | 30 |
| 4 | 31 | 31 |
| 5 | 98 | 98 |
| 6 | 60 | 30 |
| 7 | 120 | 30 |
| 8 | 64 | 30 |
| 9 | 5 | 5 |
| 10 | 7 | 7 |

*Sakala* prints lists 1, 9 and 10 through their reported ends and the first 30 positions of each of lists 2–8. The election committee's notice dated 3 April and published on 5 April identifies position 31 as the last on ballot 4 and corrects the candidate's name in the German translation. The notice confirms that the Estonian text was printed correctly. *Maaliit* prints all 98 positions of list 5 in two blocks on one page. [Sakala, 26 March, p. 3](https://dea.digar.ee/?a=d&d=sakalaew19190326.2.9) · [Riigi Teataja, 5 April, p. 166](https://dea.digar.ee/?a=d&d=AKriigiteataja19190405.2.12) · [Maaliit, 12 March, p. 1, positions 1–42](https://dea.digar.ee/?a=d&d=maaliit19190312.2.4) · [Positions 43–98](https://dea.digar.ee/?a=d&d=maaliit19190312.2.2)

The National Archives catalog records eleven submissions. The submission in ERA.15.1.13 is the one absent from the ten numbered lists. *Maaliit* reported that it failed to meet the election law's requirements, and *Vaba Saaremaa* confirmed that it did not stand. [Nomination files](https://ais.ra.ee/et/description-unit/view?id=110100546601) · [ERA.15.1.13](https://ais.ra.ee/et/description-unit/view?id=110100546701) · [Maaliit, 7 March, p. 4 (PDF p. 3)](https://dea.digar.ee/?a=d&d=maaliit19190307.2.25) · [Vaba Saaremaa, 19 March, p. 1](https://dea.digar.ee/?a=d&d=vabasaaremaa19190319.1.1)

The counts measure numbered position coverage. An authorized review of the final ballots is still needed to verify the printed entries, ordering and ballot spellings, and to locate the missing positions. The specimen with candidate lists (ERA.15.1.4) and the committee's minutes and returns (ERA.15.1.5) require a Saaga login. The catalog also records original ballots in EAA.3742.1.11 without a public scan link. [Specimen ballot](https://ais.ra.ee/et/description-unit/view?id=110100546633) · [Committee minutes](https://ais.ra.ee/et/description-unit/view?id=110100546642) · [Original ballots](https://ais.ra.ee/et/description-unit/view?id=200000322600)

## Private Estonian archive review

`python3 -I -B tools/archive_ee.py YEAR "$review_dir"` checks final district results against the sibling `elections/data/ee.json`. Use an existing owner-only directory outside Git and `umask 077`. The tool reads official result tables in memory, checks totals, and reports counts only. See `--help` for supported elections.

Each `rkYEAR-pending.json` holds one election's `pending` rows keyed by ballot number, not a `candidacies` snapshot. Neither person nor candidacy UUIDs are saved here. An identical rerun leaves the original retrieval date and bytes intact. Review any mismatch or incomplete file privately; never replace the original automatically.

Two archive counts require explicit review against [Valimised Eestis 1992–2015](https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf):

- 1992 (`excluded: 1`): all 25 independents on p. 38 matched the results. The extra district 12 entry is absent there. The importer pins that district page and stops on a change; zero votes alone never justify exclusion.
- 1999 (`shortfall: 1`): the snapshot has 1,884 verified results. See the [1999 count discrepancy](#1999-count-discrepancy).

## 1999 count discrepancy

The commission assigned registration numbers consecutively from 101 and revised district lists when registrations changed. On 27 January, *Virumaa Teataja* reported 1,901 registrations, including 169 for Eesti Maarahva Erakond. [Commission regulation no. 3, points 35–39](https://www.vvk.ee/varasemad/r99/yld_kandkord.stm) · [Virumaa Teataja, 27 January](https://dea.digar.ee/?a=d&d=virumaateataja19990127.2.17)

*Eesti Päevaleht* reported 1,885 candidates on 1 February. On 4 February, *Maaleht* reported 16 withdrawals and counts of 1,885 nationally and 167 for Eesti Maarahva Erakond. On 16 and 17 February, newspapers still put the number of candidates standing at 1,885. *Meie Kodu* used the same count in its 17 March account of the election held on 7 March. The later statistical volume gives 1,885 nationally and 167 for the party after deducting withdrawals before and after registration. [Eesti Päevaleht, 1 February](https://dea.digar.ee/?a=d&d=eestipaevaleht19990201.2.8.1) · [Maaleht, 4 February](https://dea.digar.ee/?a=d&d=maaleht19990204.2.26.1) · [Eesti Päevaleht, 16 February](https://dea.digar.ee/?a=d&d=eestipaevaleht19990216.2.8.6) · [Võrumaa Teataja, 17 February](https://dea.digar.ee/?a=d&d=vorumaateataja19990217.2.12) · [Commission election notice](https://www.vvk.ee/varasemad/r99/yld_kuulut.stm) · [Meie Kodu, 17 March, p. 2](https://dea.digar.ee/?a=d&d=meiekodu19990317.1.2) · [Statistical volume, PDF p. 50](https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf#page=50)

The final returns contain 1,884 unique ballot numbers in the range 101–2,001, with 17 unused positions. The party's 11 district lists contain the same 166 entries as its national list. The returns and snapshot agree on the ballot numbers and vote counts in every district, and all district and list vote totals reconcile. The party's returned numbers have one gap inside its sequence in each of districts 5, 8 and 11. The parliamentary comparison also gives 1,884 candidates. [Archived party lists](https://www.vvk.ee/varasemad/r99/kan_erak_2.stm) · [Returns, district 5](https://www.vvk.ee/varasemad/r99/htl_3000000.stm) · [District 8](https://www.vvk.ee/varasemad/r99/htl_6000000.stm) · [District 11](https://www.vvk.ee/varasemad/r99/htl_9000000.stm) · [Parliamentary table 1.1, PDF p. 9](https://www.riigikogu.ee/wp-content/uploads/2014/11/VII_VIII_IXstatistikakogumik.pdf#page=9)

The press dates establish when the figures were published. The effective date and administrative basis of the one-entry difference remain unverified. The National Archives requires an access request for the commission's minutes, decisions and result protocol. The public review found no correction or additional vote result, so the snapshot retains the 1,884 verified returns. A gap does not establish a zero-vote candidacy. [Minutes, ERA.5101.1.673](https://ais.ra.ee/et/description-unit/view?id=110705366737) · [Decisions, ERA.5101.1.675](https://ais.ra.ee/et/description-unit/view?id=110705366739) · [Result protocol, ERA.5101.1.241](https://ais.ra.ee/et/description-unit/view?id=110704870793)

## Checks

With Python 3.9+ and `jsonschema` 4.18+, run `python3 -B -m unittest discover -s tools`. Tests use synthetic records only. The optional sibling check uses aggregate election data, not candidate records.

For Estonia, see `../people/docs/ESTONIA.md` and `../people/docs/IMPACT.md` in the sibling `people` checkout for the legal and impact assessments. The sibling `people/tools/check_links.py` verifies every supplied `person_id` in both directions. Unlinked wins keep their exact name and the ballot number, verified worksheet row or Seimas ballot details needed to locate the entry. Preserve published candidacy UUIDs on refresh. Compare ballot numbers within the relevant election, council, constituency or district list and review changes before updating.

Check the election snapshots with their own validator first. Then run the checks for each country with the sibling repositories present.

```sh
set -e
for file in data/*.json; do
  python3 -I tools/validate.py "$file" "../elections/$file"
  python3 -I ../people/tools/check_links.py "../people/$file" "$file" "../elections/$file"
done
```

For list entries the check requires a reviewed source for the election and a unique position within its published candidate total. All record types count towards the election total. The check rejects reused person/candidacy UUIDs, repeated people in one election, and candidate counts above known election, district, list or list-within-district totals. A zero in `district_candidates` rules out a candidacy for that group in that district. Missing counts do not. Individual votes must fit the relevant national and district list totals. Partial snapshots are allowed. A passing check cannot prove identity or that a URL establishes candidacy.

## License

[![License: MITNC-1.0](https://img.shields.io/badge/license-MITNC--1.0-blue)](LICENSE)

The [MIT + NO CLAUDE License](LICENSE) covers original contributions to this repository, including the selection and arrangement of data where protected. It does not restrict reuse of public-domain facts or change the terms of third-party material. See `sources` in each country file for the original sources.

We selected and reformatted data from the Estonian State Electoral Office’s [election open data](https://www.valimised.ee/et/valimiste-arhiiv/valimiste-avaandmed) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). The source data remains under CC BY 4.0.

We selected winners from the [Statistics Finland](https://stat.fi/en/about-us/get-to-know-statistics-finland/legislation/terms-of-use) results workbooks for 1995 and 1999 and StatFin tables for 2003 and 2007, removed result marks and expanded list labels. We reordered names where the sources gave separate fields. These tables remain under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Finland’s Ministry of Justice permits free use of its election files. Latvia’s Central Election Commission (CVK) released the 2014, 2018 and 2022 files under [CC0](https://creativecommons.org/publicdomain/zero/1.0/). We independently compiled winning entries from the CVK returns for 2010, 2011 and 2026. We could not verify an open licence for the archive tables. See the [source notices and calculations](https://github.com/poliitika/people/blob/main/docs/PUBLICATION.md).

Lithuanian results cite the Central Electoral Commission (VRK). We checked both ballots and report the initial winners in our own format. This is an independent dataset. See the [Lithuanian source review](https://github.com/poliitika/people/blob/main/docs/PUBLICATION.md#lithuania).

For the 2024 European Parliament results we used the Austrian Federal Electoral Authority, Croatia’s DIP, Český statistický úřad (ČSÚ), Denmark’s Ministry of the Interior and Health, Portugal’s Comissão Nacional de Eleições, Slovakia’s State Commission and Ministry of the Interior, Slovenia’s Državna volilna komisija and Sweden’s Valmyndigheten. We selected and reformatted election facts. See the [country notes and terms](https://github.com/poliitika/elections#european-parliament-in-2024) and [ČSÚ terms](https://csu.gov.cz/podminky_pro_vyuzivani_a_dalsi_zverejnovani_statistickych_udaju_csu) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for the statistical information covered there).

For the 2024 European Parliament election we also used the Bulgarian Central Election Commission, the Finnish Ministry of Justice, the Greek Ministry of the Interior and Supreme Court, Latvia’s CVK, Lithuania’s VRK, the Luxembourg government, the Dutch Kiesraad and Poland’s Państwowa Komisja Wyborcza. We matched initial winners to original nominations and reformatted the electoral facts. The [country notes](https://github.com/poliitika/elections#european-parliament-in-2024) give sources and terms.

For 1996 we checked the [Austrian Interior Ministry’s returns](https://github.com/poliitika/elections/blob/main/docs/AT-EP-1996.md#reuse), [Statistics Finland and the Finnish Ministry of Justice](https://github.com/poliitika/elections/blob/main/docs/FI-EP-1996.md#reuse). Statistics Finland publishes its tables under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). For 1994 we compared the [Dutch candidate tables](https://github.com/poliitika/elections/blob/main/docs/NL-EP-1994.md#individual-awards) by Wikipedia contributors with the Kiesraad totals. Adaptations of those tables remain under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

For 1994 we used [Ikaria News and ParlGov](https://github.com/poliitika/elections/blob/main/docs/GR-EP-1994.md#reuse), the [Italian declarations and district returns](https://github.com/poliitika/elections/blob/main/docs/IT-EP-1994.md#identity-and-reuse) and [British constituency tables and the ARK count](https://github.com/poliitika/elections/blob/main/docs/GB-EP-1994.md#identity-and-reuse). Adaptations of the cited Wikipedia tables remain under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). For 1995 we selected election facts from [Statistics Sweden](https://github.com/poliitika/elections/blob/main/docs/SE-EP-1995.md). Källa: SCB.

For 1994 we checked the [Belgian federal returns and CRISP studies](https://github.com/poliitika/elections/blob/main/docs/BE-EP-1994.md#reuse), the [French Ministry, DILA and France Politique](https://github.com/poliitika/elections/blob/main/docs/FR-EP-1994.md#identity-and-reuse) and [Luxembourg’s government bulletin, election portal and STATEC tables](https://github.com/poliitika/elections/blob/main/docs/LU-EP-1994.md#reuse). The French ministry workbooks and DILA texts use Licence Ouverte 1.0 and 2.0 respectively.

For 1994 we recalculated seat allocations and checked the winners against the returns of [Denmark’s Ministry of the Interior](https://github.com/poliitika/elections/blob/main/docs/DK-EP-1994.md#reuse), [Portugal’s Comissão Nacional de Eleições](https://github.com/poliitika/elections/blob/main/docs/PT-EP-1994.md#sources-and-reuse) and [Spain’s Junta Electoral Central](https://github.com/poliitika/elections/blob/main/docs/ES-EP-1994.md#reuse). Basado en datos de la Agencia Estatal Boletín Oficial del Estado. Checked on 31 December 2026. Seat totals and directory checks © European Union – Source: European Parliament.

For 1999 we checked the [Greek Ministry return and Ikaria News](https://github.com/poliitika/elections/blob/main/docs/GR-EP-1999.md#national-return) and the [Italian declarations in the Gazzetta Ufficiale](https://github.com/poliitika/elections/blob/main/docs/IT-EP-1999.md#allocation-and-declared-winners). We compared [ParlGov and the national and district tables by Italian Wikipedia contributors](https://github.com/poliitika/elections/blob/main/docs/IT-EP-1999.md#district-votes-and-turnout). Adaptations of those tables remain under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

For 1999 we used the [Belgian Chamber and federal election returns](https://github.com/poliitika/elections/blob/main/docs/BE-EP-1999.md#reuse), [France’s Ministry of the Interior and DILA](https://github.com/poliitika/elections/blob/main/docs/FR-EP-1999.md#identity-and-reuse) (Licence Ouverte 1.0 and 2.0 respectively), the [Kiesraad](https://github.com/poliitika/elections/blob/main/docs/NL-EP-1999.md#comparing-elections) (CC0) and [ARK](https://github.com/poliitika/elections/blob/main/docs/GB-EP-1999.md#identity-and-reuse). We checked [Dutch preference changes](https://github.com/poliitika/elections/blob/main/docs/NL-EP-1999.md#individual-awards) and recalculated [British regional results](https://github.com/poliitika/elections/blob/main/docs/GB-EP-1999.md#regional-votes-and-seats) using the cited revisions by Wikipedia contributors. Adaptations of those tables remain under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

For 1999 we also checked the returns of [Austria’s Federal Electoral Authority](https://github.com/poliitika/elections/blob/main/docs/AT-EP-1999.md#reuse), [Denmark’s Ministry of the Interior](https://github.com/poliitika/elections/blob/main/docs/DK-EP-1999.md#reuse), [Luxembourg’s election portal and STATEC](https://github.com/poliitika/elections/blob/main/docs/LU-EP-1999.md#reuse) and [Statistics Sweden](https://github.com/poliitika/elections/blob/main/docs/SE-EP-1999.md#reuse). We selected election facts, compared sources and recalculated the allocations.

For the 1999 European elections we checked and reformatted the results of [Statistics Finland](https://github.com/poliitika/elections/blob/main/docs/FI-EP-1999.md#reuse) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), [Portugal’s Comissão Nacional de Eleições](https://github.com/poliitika/elections/blob/main/docs/PT-EP-1999.md#sources-and-reuse) and [Spain’s Junta Electoral Central](https://github.com/poliitika/elections/blob/main/docs/ES-EP-1999.md#reuse). Basado en datos de la Agencia Estatal Boletín Oficial del Estado. Checked on 31 December 2026. Seat totals and directory checks © European Union – Source: European Parliament.

For the 2004 European elections we recalculated seat allocations and checked the initial awards against [Český statistický úřad (ČSÚ)](https://github.com/poliitika/elections/blob/main/docs/CZ-EP-2004.md#identity-and-reuse) and [Statistics Finland and the Finnish Ministry of Justice](https://github.com/poliitika/elections/blob/main/docs/FI-EP-2004.md#reuse). The ČSÚ statistical publications and StatFin tables are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

For the same election we checked [Denmark’s Ministry of the Interior and Health](https://github.com/poliitika/elections/blob/main/docs/DK-EP-2004.md#reuse), [Hungary’s National Election Committee in Magyar Közlöny](https://github.com/poliitika/elections/blob/main/docs/HU-EP-2004.md#identity-and-reuse) and [Portugal’s National Election Commission and Ministry of Internal Administration](https://github.com/poliitika/elections/blob/main/docs/PT-EP-2004.md#sources-and-reuse). We transcribed the electoral facts and checked the allocation of seats.

We also verified the 2004 awards against [Austria’s Federal Electoral Authority](https://github.com/poliitika/elections/blob/main/docs/AT-EP-2004.md#reuse), [Slovenia’s Državna volilna komisija](https://github.com/poliitika/elections/blob/main/docs/SI-EP-2004.md#identity-and-reuse) and [Spain’s Junta Electoral Central](https://github.com/poliitika/elections/blob/main/docs/ES-EP-2004.md#reuse). We checked the preferences in Austria and Slovenia and the order on the Spanish closed lists.

For 2004 we checked the national decisions and vote tables of [Lithuania’s Central Electoral Commission](https://github.com/poliitika/elections/blob/main/docs/LT-EP-2004.md#identities-and-reuse), [Luxembourg’s electoral bureau](https://github.com/poliitika/elections/blob/main/docs/LU-EP-2004.md#identity-and-reuse) and [Sweden’s Valmyndigheten](https://github.com/poliitika/elections/blob/main/docs/SE-EP-2004.md#repeat-winners-and-reuse). We recalculated the seats and checked the original list positions of the winners.

We used the 2004 returns of [Belgium’s federal election authority](https://github.com/poliitika/elections/blob/main/docs/BE-EP-2004.md#identities-and-reuse), [Poland’s National Electoral Commission](https://github.com/poliitika/elections/blob/main/docs/PL-EP-2004.md#reuse) and the [Statistical Office of the Slovak Republic](https://github.com/poliitika/elections/blob/main/docs/SK-EP-2004.md#reuse). For [France](https://github.com/poliitika/elections/blob/main/docs/FR-EP-2004.md#identity-and-reuse) we checked the Ministère de l’intérieur’s constituency returns under Licence Ouverte 1.0 and DILA’s Journal officiel under Licence Ouverte 2.0.

For [Cyprus in 2004](https://github.com/poliitika/elections/blob/main/docs/CY-EP-2004.md#reuse) we combined polling centre returns from the Ministry of the Interior under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and used the Cyprus Mail’s report of the winners. We checked all 18 counts in the [University of Malta’s Malta Elections project](https://github.com/poliitika/elections/blob/main/docs/MT-EP-2004.md#identity-and-reuse). The university requests credit for research and non-commercial use and permission for commercial use of project material.

For [Greece in 2004](https://github.com/poliitika/elections/blob/main/docs/GR-EP-2004.md#identity-check) we used the Ministry of the Interior’s results preserved by Arquivo.pt and the election report in Ta Nea. For the [United Kingdom](https://github.com/poliitika/elections/blob/main/docs/GB-EP-2004.md#identity-and-reuse) we checked the House of Commons Library’s Research Paper 04/50 and ARK’s Northern Ireland count. [Italy’s declaration](https://github.com/poliitika/elections/blob/main/docs/IT-EP-2004.md#identity-and-reuse) comes from the Gazzetta Ufficiale.

For [Latvia in 2004](https://github.com/poliitika/elections/blob/main/docs/LV-EP-2004.md#sources-and-reuse) we checked the Central Election Commission’s returns, the nominations and Decision 37 published in Latvijas Vēstnesis. For the [Netherlands](https://github.com/poliitika/elections/blob/main/docs/NL-EP-2004.md#individual-awards) we compared the Kiesraad’s CC0 results with the candidate tables by English and Dutch Wikipedia contributors. Adaptations of those tables remain under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

We selected and reformatted election facts from the Department of Housing, Local Government and Heritage’s [1994](https://data.gov.ie/dataset/1994-european-parliament-election-results), [1999](https://data.gov.ie/dataset/1999-european-parliament-election-results), [2004](https://data.gov.ie/dataset/2004-european-parliament-election-results), [2009](https://data.gov.ie/dataset/2009-european-parliament-election-results) and [2024 European Parliament election results](https://data.gov.ie/dataset/2024-european-parliament-election-results). The department publishes the data under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The same licence applies to adaptations of that material.

For Cyprus in 2009 we summed polling centre returns from the [Ministry of the Interior](https://www.data.gov.cy/el/dataset/episima-apotelesmata-eyroeklogon-2009) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The Cyprus Mail reported the winners and three personal vote totals.

For [Sweden in 2009](https://github.com/poliitika/elections/blob/main/docs/SE-EP-2009.md) we used Valmyndigheten’s decision, results and archived ballots and checked the counts against Statistics Sweden. The [Italian declaration](https://github.com/poliitika/elections/blob/main/docs/IT-EP-2009.md) comes from the Gazzetta Ufficiale. The [UK results](https://github.com/poliitika/elections/blob/main/docs/GB-EP-2009.md) credit the House of Commons Library, the Electoral Office for Northern Ireland and the returning officers for East of England, West Midlands, South East and Scotland. The declarations come from the council archives of Southend-on-Sea, Bromsgrove, Dover and Edinburgh. Contains Greater London Authority information © Greater London Authority 2009 under the [Open Government Licence v2.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/2/).

The Italian and UK notes link the specific results tables by Wikipedia contributors. We checked and reformatted vote totals, corrected two UK figures and recalculated seats. Adaptations of the tables remain under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

For France in 2009 we checked the [national proclamation](https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000020735390) in the DILA archive under [Licence Ouverte 2.0](https://www.etalab.gouv.fr/wp-content/uploads/2017/04/ETALAB-Licence-Ouverte-v2.0.pdf). The Ministry of the Interior’s [results](https://www.data.gouv.fr/datasets/elections-europeennes-2009-resultats-571327), updated 19 May 2014, use [Licence Ouverte 1.0](https://www.etalab.gouv.fr/wp-content/uploads/2014/05/Licence_Ouverte.pdf).

For Belgium we used the Service public fédéral Intérieur / Federale Overheidsdienst Binnenlandse Zaken college returns. For Romania we used the Central Electoral Bureau’s returns and declarations. The returns for 2009 and 2014 establish the order of winners within each list. For Malta in 2009 we used the University of Malta’s [Malta Elections project](https://www.um.edu.mt/r/projects/maltaelections/elections/mep/elect2009). For later elections we checked the first counts reported by the Times of Malta, the TVM declaration report and the European Parliament’s [election confirmation](https://valletta.europarl.europa.eu/home/meps.html).

For Italy we transcribed the declared winners from the [Gazzetta Ufficiale of 6 July 2024](https://www.gazzettaufficiale.it/eli/gu/2024/07/06/157/sg/pdf), pp. 100–102, and checked district lists against the published preference tables. In Cyprus we compared the declaration with the [Ministry’s data](https://www.data.gov.cy/el/dataset/episima-apotelesmata-eyroeklogon-2024) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), RIK and the results published by Reporter and SigmaLive. We selected and reformatted the initial results.

For France we used the Ministère de l’intérieur’s [candidate lists](https://www.data.gouv.fr/datasets/elections-europeennes-du-9-juin-2024-candidatures-enregistrees), updated 28 May 2024, and [results](https://www.data.gouv.fr/datasets/resultats-des-elections-europeennes-du-9-juin-2024), updated 13 June 2024, under [Licence Ouverte 2.0](https://www.etalab.gouv.fr/wp-content/uploads/2017/04/ETALAB-Licence-Ouverte-v2.0.pdf). The [Journal officiel archive](https://www.data.gouv.fr/datasets/jorf-les-donnees-de-l-edition-lois-et-decrets-du-journal-officiel) from the Premier ministre and DILA, updated 9 November 2026, provides the [proclamation and corrections](https://github.com/poliitika/elections/blob/main/docs/FR-EP-2024.md#official-notices). Hungary’s [Nemzeti Választási Iroda](https://vtr.valasztas.hu/ep2024/) published the [register and national return](https://github.com/poliitika/elections/blob/main/docs/HU-EP-2024.md). We retained the original electoral facts and checked mandate positions.

Basado en datos de la [Agencia Estatal Boletín Oficial del Estado](https://www.boe.es). We applied the [Spanish corrections](https://github.com/poliitika/elections/blob/main/docs/ES-EP-2024.md) through 24 July 2024 and matched each initial seat to the original nomination.

Državno izborno povjerenstvo Republike Hrvatske (DIP) published the [Croatian results](https://www.izbori.hr/site/UserDocsImages/481). We selected the original winners, reformatted the data and verified the results against the registration lists. Sadrži informacije tijela javne vlasti u skladu s [Otvorenom dozvolom](https://narodne-novine.nn.hr/clanci/sluzbeni/2017_07_67_1577.html). See the [attribution and source files](https://github.com/poliitika/elections/blob/main/docs/HR-EP-2024.md).

These terms do not provide a legal basis for processing personal data.
