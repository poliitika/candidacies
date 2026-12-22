# Evidence and corrections

Only reviewed election results belong in the country snapshot. Keep contributions to tools, documentation and synthetic tests. Do not submit real records, names, personal links or raw files, including in issues, logs, test fixtures or Git history. Use synthetic placeholders and `example.org` URLs in tests.

## Before collecting data

Document the lawful basis, necessity, applicable rules for political information, permitted reuse, retention, correction and removal procedures for the country. Public candidacy is a scope restriction, not a legal basis. Review the consequences of publishing immutable releases and Git history before any import.

- Only an official electoral record of actual candidacy qualifies. A nomination alone, office, party membership or a matching name does not. Do not collect non-candidates or fetch party membership lists for filtering.
- Reject sources requiring national personal identifiers. Never request, read, store, hash or use such codes for matching. Check that evidence URLs do not embed them. Do not retain source dumps.
- Assign independent random UUIDv4 values for the person and the candidacy. Never derive them from names or source fields, regenerate them on refresh or reassign a retired ID. A UUID is not anonymization.
- Reuse a person's ID only when independent evidence resolves identity. Different election-time names may refer to one person; identical names may refer to different people. Omit uncertain matches. A flag is not permission to guess.
- Keep electoral lists separate from membership. An alliance is not a particular member party. Membership would require separate evidence and is outside this schema.

Where votes were cast for a list rather than for a named candidate, omit `votes` for all of that list's candidacies. Never duplicate list totals or divide them among candidates. A missing `list_vote_target` is not evidence that personal votes exist. The 2009 Estonian European election illustrates the distinction; the existing Riigikogu privacy assessment does not cover that election.

## Review

For schema changes, open an issue or a pull request with a synthetic case and run the tests. For a future unresolved factual discrepancy, use `flags` with a nonblank English `comment`, `checked_on`, a public HTTPS `source` in `sources` and optionally an existing `field`. Keep personal details out of comments. Remove only resolved flags. Never post sensitive corrections publicly.

## Licensing

By contributing, you agree to license your original work under [MITNC-1.0](../LICENSE). For third-party material, verify redistribution rights, cite the source and preserve its license and required notices.
