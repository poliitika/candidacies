# Evidence and corrections

Only reviewed official candidate list entries and election results belong in the country snapshot. Keep contributions to tools, documentation and synthetic tests. Do not submit real records, names, personal links or raw files, including in issues, logs, test fixtures or Git history. Use synthetic placeholders and `example.org` URLs in tests.

## Before collecting data

Document the lawful basis, necessity, applicable rules for political information, permitted reuse, retention, correction and removal procedures for the country. Public candidacy is a scope restriction, not a legal basis. Review the consequences of publishing immutable releases and Git history before any import.

- Map the election, districts and seats first. Verify the initial winners against the official allocation and resolve their identities before expanding to other candidates. Record outstanding gaps by election.
- Require an official record of voluntary candidacy for political office chosen directly by voters. Check the rules in force for the specific contest. Exclude appointments, indirect elections, unrelated offices and organizational ties. A nomination, office, party membership or matching name alone cannot establish candidacy. Do not collect non-candidates or fetch party membership lists for filtering.
- Reject sources requiring national personal identifiers. Never request, read, store, hash or use such codes for matching. Check that evidence URLs do not embed them. Do not retain source dumps.
- Assign independent random UUIDv4 values for the person and the candidacy. Never derive them from names or source fields, regenerate them on refresh or reassign a retired ID. A UUID is not anonymization.
- Reuse a person's ID only when independent evidence resolves identity. Different election-time names may refer to one person; identical names may refer to different people. Omit uncertain matches. A flag is not permission to guess.
- Use election-time labels only for the specific contest. Do not collect memberships or organizational histories.

For a candidate list entry, verify the exact row against the dated report and link the person in both directions. Check the file against the official total and register its URL for that election in `tools/validate.py`. Never use a row position to match a person across files. Keep unresolved identities outside the person index.

Where votes were cast for a list rather than for a named candidate, omit `votes` for all of that list's candidacies. Never duplicate list totals or divide them among candidates. A missing `list_vote_target` is not evidence that personal votes exist. The 2009 Estonian European election illustrates the distinction; the existing Riigikogu privacy assessment does not cover that election.

For [initial results](../README.md#initial-riigikogu-mandates), verify the outcome separately from identity. Reconcile winners with seats by election and electoral group, `elected_candidates` by district of candidacy and `mandates_by_type` where available. A list entry, vote rank or later service cannot establish an initial win. Never infer a loss from an omitted field.

For [municipal results](../README.md#initial-municipal-council-mandates), verify the election, council code, local district, candidate number, ballot name and nomination against the official list. Use the same candidacy ID when a verified result replaces a list entry. Check each council’s seat total and the election totals by group and mandate type. Use `alliance: true` for a local alliance nomination. Do not retain the alliance name or a candidate’s membership details.

## Review

For schema changes, open an issue or a pull request with a synthetic case and run the tests. For a future unresolved factual discrepancy, use `flags` with a nonblank English `comment`, `checked_on`, a public HTTPS `source` in `sources` and optionally an existing `field`. Keep personal details out of comments. Remove only resolved flags. Never post sensitive corrections publicly.

## Licensing

By contributing, you agree to license your original work under [MITNC-1.0](../LICENSE). For third-party material, verify redistribution rights, cite the source and preserve its license and required notices.
