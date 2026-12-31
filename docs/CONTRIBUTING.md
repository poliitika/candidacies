# Evidence and corrections

To correct a published candidacy or result, [open an issue](https://github.com/poliitika/candidacies/issues/new) or [submit a pull request](https://github.com/poliitika/candidacies/compare). Give the record ID or the election, district and ballot position. Include the council or list where numbers repeat. Identify the disputed field and cite the official return. For a wrong link to a person, one report in [either repository](https://github.com/poliitika/people/blob/main/docs/CONTRIBUTING.md) is enough.

Issues and pull requests are public. Anyone can report an error without proving their identity. Limit the change to the relevant public record. Leave out identity documents, personal contact details, source dumps and unrelated information. Use invented examples in tests and keep personal details out of logs.

## Before collecting data

Use official candidate lists and results. Voluntary participation in a public election supports public scrutiny of that result. Document the purpose, lawful basis, necessary fields and rules for political information. Check reuse terms for each source and how corrections or removals affect earlier releases and Git history.

- Map the election, districts and seats first. Verify the initial winners against the official allocation and resolve their identities before expanding to other candidates. Record outstanding gaps by election.
- Require an official record of voluntary candidacy for political office chosen directly by voters. Check the rules in force for the specific contest. Exclude appointments, indirect elections, unrelated offices and organizational ties. A nomination, office, party membership or matching name alone cannot establish candidacy. Do not collect non-candidates or fetch party membership lists for filtering.
- Reject sources requiring national personal identifiers. Never request, read, store, hash or use such codes for matching. Check that evidence URLs do not embed them. Do not retain source dumps.
- Assign independent random UUIDv4 values for the person and the candidacy. Never derive them from names or source fields, regenerate them on refresh or reassign a retired ID. A UUID is not anonymization.
- Reuse a person's ID only when independent evidence resolves identity. Different election-time names may refer to one person; identical names may refer to different people. Omit uncertain matches. A flag is not permission to guess.
- Use election-time labels only for the specific contest. Do not collect memberships or organizational histories.

For a candidate list entry, verify the exact row against the dated report and link the person in both directions. Check the file against the official total and register its URL for that election in `tools/validate.py`. Never use a row position to match a person across files. Keep unresolved identities outside the person index.

For a list ballot, omit `votes` for every candidate on the list. Never duplicate list totals or divide them among candidates. A missing `list_vote_target` leaves the ballot rules open. The 2009 Estonian European election used a closed list. The Riigikogu privacy assessment applies to its own election series.

For the [1994 European Parliament results](https://github.com/poliitika/elections#european-parliament-in-1994) check the three Danish alliances before ranking candidates by personal votes within each list. In Ireland restart positions in each constituency and check first preferences against the declarations after transfers. Classify Munster position 4 as non-party.

In Belgium in 1994 count `result_row` from one within each college list in the [CRISP analysis](https://github.com/poliitika/elections/blob/main/docs/BE-EP-1994.md#initial-winners). Exclude substitutes and use the order in which the report names the winners. In France use the Ministry’s vote columns as list numbers. Keep the evidence flags on the 28 winners on list 18 and the 11 reconstructed positions on list 20.

In [Greece in 1994](https://github.com/poliitika/elections/blob/main/docs/GR-EP-1994.md#initial-winners) count winners from one within each list in the second Ikaria News table. Check the quotas against the list results and the names against both versions of the European Parliament decision.

In the [Netherlands in 1994](https://github.com/poliitika/elections/blob/main/docs/NL-EP-1994.md#individual-awards) use the positions explicitly marked elected in the eleven candidate tables. Check the allocation against the Kiesraad. Omit personal votes until the candidate counts reconcile.

In the [United Kingdom in 1994](https://github.com/poliitika/elections/blob/main/docs/GB-EP-1994.md) use personal votes without ballot numbers. Check the single highest vote in each of 84 constituencies and the transfer that elected the third winner in Northern Ireland. Keep first preferences in `votes`.

In Portugal in 1994 count `result_row` from one within each winning list in the CNE declaration. Leave the draw numbers and original positions open. In Spain retain the gaps at lists 19, 21 and 28 and the 58 regular positions on list 10. Check the original nomination spelling and position of each winner against the proclamation.

In [Sweden in 1995](https://github.com/poliitika/elections/blob/main/docs/SE-EP-1995.md#initial-winners) check preference votes and all ballot versions in table 6. Omit the position for C, FP and S. Keep the consistent position for each winner on M, MP and V.

In [Finland in 1996](https://github.com/poliitika/elections/blob/main/docs/FI-EP-1996.md#initial-awards) use national ballot numbers 2–208. Compare the elected entries in both language versions of notice 767/1996 with table 4. Check numbers 61 and 10 against the Swedish text.

For the [1999 European Parliament results](../README.md#european-parliament-in-1999) use the Finnish worksheet rows 13–152. Check personal votes and rank the candidates within each alliance or unallied list. In Ireland restart positions in each constituency and check first preferences against the outcome after transfers. Keep Munster position 3 in the non-party total.

In Austria in [1996](https://github.com/poliitika/elections/blob/main/docs/AT-EP-1996.md#initial-allocation) and 1999 check the 4% list and 7% preference thresholds. In Denmark check personal votes after the alliance and list allocations. In Sweden distinguish the 5% personal threshold from the 4% threshold for parties. Reconcile printed positions with the elected table.

In Belgium in 1999 number the proclaimed winners from one within each college list in the 1 July table. Use `result_row` and exclude substitutes and later replacements. In France check positions against the national register and apply the 5% threshold to the national commission’s valid total.

In [Greece in 1999](https://github.com/poliitika/elections/blob/main/docs/GR-EP-1999.md#initial-winners) count `result_row` from one within each national list in the second Ikaria News table. Check the five seat totals against the Ministry return and all 25 names against the European Parliament decision. Leave ballot positions open.

In the Netherlands in 1999 use the positions in the official register, including the preference winners at list 1 position 10 and list 3 position 21. Leave personal votes open. In Great Britain check winning positions within each regional list. For Northern Ireland record first preferences, omit unverified ballot positions and check all three awards after transfers.

In Luxembourg use the registered order. Voters had six votes, with at most one per candidate in 1994, 1999 and 2004 and two from 2009. In 1999 flag the winners marked in the provisional return. Keep final preference counts open until the electoral bureau’s signed result is available.

In Portugal in 1999 preserve the gap at draw number 2. Count `result_row` from one within each winning list in the official map. Leave the original candidate positions open. In Spain use the 64 regular positions per national list and exclude substitutes and territorial versions. Check the names and within-list order against the declaration.

For the [2004 European Parliament results](../README.md#european-parliament-in-2004), keep Czech list positions after three exclusions. A voter could mark two preferences. In Finland use numbers 2–228 nationwide and combine the two allied lists only when computing the quotients. In Ireland restart numbering in each constituency and check the outcome after transfers. Use `votes` for Finnish personal votes and Irish first preferences.

In 2004 Austrian and Slovenian voters could mark one preference. Use the original list positions. In Austria check the 7% threshold and in Slovenia test whether the preferences exceed the list vote divided by twice the number of candidates. In Spain retain numbers 1–16 and 18–32, use closed list order and exclude substitutes.

In [Latvia in 2004](https://github.com/poliitika/elections/blob/main/docs/LV-EP-2004.md#the-nine-initial-awards) match CVK Decision 37 to the original Gazette nominations. Keep the list positions even when the order in the decision differs. Leave individual scores unset. In the [Netherlands in 2004](https://github.com/poliitika/elections/blob/main/docs/NL-EP-2004.md#individual-awards) record each candidate’s votes in `votes`. Apply the 10% preference threshold to the unrounded national quota and award any remaining seats in list order within each list.

In 2004 Lithuania allowed up to five preference marks. Preserve the gaps at list 3 position 5 and list 12 position 19. Only lists with a whole seat could receive remainder seats. For Luxembourg keep personal marks separate from list credits. Use the final count for the awards and the register for the positions.

In France in 2004 use the amended register for all eight constituencies, including the overseas constituency. Check each declared winner against the closed list order. In Malta use the group positions in the count workbook, record first preferences in `votes` and check all 18 counts.

In Poland in 2004 preserve the gap at district 8 list 3 position 3. Identify the two lists numbered 20 by district. Exclude the 5,553 votes credited only to lists from personal totals. In Slovakia in 2004 voters could mark one candidate. Check the 10% preference threshold within each list before filling the remaining seats in ballot order.

In 2004 Danish voters could mark one candidate. Record these marks in `preference_votes`. For Greece, Hungary and Portugal use the original closed list positions. In Greece and Hungary only the winning positions are verified. Keep the ballot draw order and total candidate count open. In Portugal count regular positions in the published register and exclude substitutes.

For the [2009 European Parliament results](../README.md#european-parliament-in-2009), check Austrian preferences against the 7% threshold and exclude the two later seats. Czech voters could mark two candidates. Keep the original positions after exclusions, even where an entire list lost eligibility. In Luxembourg use the final personal marks from 22 June for ranking and include the list-box votes only in the allocation by list.

In 2009 use national ballot numbers 2–242 in Finland. Keep the two allied lists separate for nominations and combine their votes for seat allocation. In Latvia use the valid envelopes for the threshold and preserve the original list positions. In Portugal and Spain use closed list order and exclude substitutes. In Slovenia include the supplementary count and check personal preferences against the final declaration.

For Denmark in 1994, 1999, 2004 and 2009 omit `ballot_number` because the detailed return does not establish printed order. Record Irish and Maltese first preferences in `votes` and verify the outcome after transfers. Use positions within each Irish constituency and within each Maltese group. Exclude Malta’s later Lisbon seat. For Poland in 2009 preserve positions within district lists, including gaps for the four documented removals. Keep votes credited only to a list out of personal totals.

In Belgium in 2004 and 2009 count principal candidates only. Preserve their personal marks before transfers and check the outcome after transfers within each college. For 2009 use closed list positions in Hungary. In the Netherlands keep the original position on the list and check the preference allocation before filling the remaining seats in list order.

For Greece in 2009 check the closed list order against the six nomination announcements. The national candidate count remains unknown. Preserve the three gaps in Lithuania’s original numbering and use the final ranking for awards. In Slovakia check the preference order against the 10% threshold on list votes and fill other seats in original order.

In Bulgaria in 2009 allow one preference and check the 15% threshold within each list. In France check each closed list within its constituency. The 2009 overseas return confirms sections but leaves two original ballot positions open. Omit `ballot_number` for those two winners.

For Romania in 2009 and 2014 use the initial declaration in section l. Count `result_row` from one within each list. Do not treat it as the original nomination order. For independents use the option number in section g and retain the individual vote count. Exclude substitutes in section m.

For the [2024 European Parliament list results](../README.md#european-parliament-list-ballots-in-2024), retain the original candidate number or list position in `ballot_number`. Finland used national numbers. Poland restarted positions for each district list. Use `votes` for compulsory candidate choices in Finland, the Netherlands and Poland. Leave Latvian preference scores out of both vote fields. In Luxembourg check the two votes per candidate and six per ballot limits across all lists. Verify positions after any withdrawals. Record optional marks in `preference_votes` only when the return verifies the individual count. Check how many marks each voter could make and reconcile each list’s seats separately. For closed lists in France, Hungary, Portugal, Romania and Spain in 2024, verify that each reported outcome agrees with the original position and the final allocation. Check the proclamation separately for withdrawals and corrections.

For the Belgian colleges in 2014, 2019 and 2024, verify list positions and personal marks within each college before the distribution of list votes. Ireland and Malta used the single transferable vote. Record first preferences in `votes` and check the outcome after transfers. Ireland used one order per constituency. In Malta the position restarts by party. Check Romania’s independent options 13–16 separately from the closed lists.

In Sweden in 2004 and 2009 verify the original position on the formally submitted list. A voter could mark one name. Check the 5% threshold within each list before awarding the remaining seats in printed order. For 2009 exclude both additional seats from 2011.

In the United Kingdom in 2004 check the 75 closed-list positions against the [Commons regional results](https://github.com/poliitika/elections/blob/main/docs/GB-EP-2004.md#great-britain-and-gibraltar). Count each winning position within the regional list. Keep the unclassified votes separate. For Northern Ireland check the three winners after transfers, use `votes` for first preferences and omit the unverified ballot positions.

In the United Kingdom in 2009 check the 69 closed-list awards against [Research Paper 09/53](https://github.com/poliitika/elections/blob/main/docs/GB-EP-2009.md#checking-the-69-closed-list-winners), pages 8–18. Count awards within each list to obtain the one-based list position. Use the Greater London Authority’s candidate appendix in London and regional declarations in East of England, West Midlands, South East and Scotland. Check Northern Ireland first preferences in `votes` and omit `ballot_number` because the official count gives no ballot numbers.

In the United Kingdom in 2014 and 2019 check the voting rule in each district. In Great Britain and Gibraltar verify the one-based list position against the regional nomination statement and compare it with that list’s regional seat count. Keep list votes out of individual results. In Northern Ireland use one ballot order across the region, record first preferences in `votes` and check the declaration after transfers.

For Cyprus in 2019 use the Ministry’s candidate numbers within each list. In 2004, 2009, 2014 and 2024 omit ballot positions because the returns do not establish them. Keep individual preference marks separate from votes for independents.

For Italy use the declarations published on 18 and 21 July 1994, 16 July 1999, 16 July 2004, 10 July 2009, 19 June 2014, 25 June 2019 and 6 July 2024 after district choices. Exclude the three deferred seats in 2019. Count `result_row` from one within each district list. In [1994](https://github.com/poliitika/elections/blob/main/docs/IT-EP-1994.md#allocation-and-declared-winners) use the second notice for the first PDS rows in I and III. Count the two linked lists in district II separately in 1994, 1999, 2004, 2009, 2014 and 2024. In [1999](https://github.com/poliitika/elections/blob/main/docs/IT-EP-1999.md#allocation-and-declared-winners) the first of the two winners represents SVP. Combine the notices of 15 and 16 July. Keep the multi-district winner in III and use the four newly declared winners in the vacated first rows in I, II, IV and V. In the 15 July 2004 declaration the fifth of the six winners in that group represents SVP. Verify the list against the district return. Leave original ballot positions and preference totals absent when unverified.

For [initial results](../README.md#initial-riigikogu-mandates), verify the outcome separately from identity. Reconcile winners with seats by election and electoral group, `elected_candidates` by district of candidacy and `mandates_by_type` where available. A list entry, vote rank or later service cannot establish an initial win. Never infer a loss from an omitted field.

In the Finnish parliamentary results for 1995 and 1999, cite the [reviewed workbook](../README.md#checking-constituency-results) and its original worksheet row. Never convert a row number to a ballot number. Use the combined category only where the result supports that category.

For [Lithuanian Seimas winners](../README.md#lithuania), check the candidate in each ballot contested. Preserve the original registration, preference order and district returns by round. Record the initial seat once using the official elected table. A list winner may also appear in the district runoff.

For [municipal results](../README.md#initial-municipal-council-mandates), verify the election, council code, local district, candidate number, ballot name and nomination against the official list. Use the same candidacy ID when a verified result replaces a list entry. Check each council’s seat total and the election totals by group and mandate type. Use `alliance: true` for a local alliance nomination. Do not retain the alliance name or a candidate’s membership details.

## Review

For schema changes, open an issue or a pull request with a synthetic case and run the tests. For a future unresolved factual discrepancy, use `flags` with a nonblank English `comment`, `checked_on`, a public HTTPS `source` in `sources` and optionally an existing `field`. Keep personal details out of comments. Remove only resolved flags. Check [both datasets](https://github.com/poliitika/people#checks) when a correction affects a person link.

## Licensing

By contributing, you agree to license your original work under [MITNC-1.0](../LICENSE). For third-party material, verify redistribution rights, cite the source and preserve its license and required notices.
