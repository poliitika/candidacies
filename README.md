# Election candidacies

**No identifiable snapshots or releases in this repository.** The sibling `people/docs/RK2023.md` reports aggregate checks from the private 2023 Riigikogu import. The [schema](candidacies.schema.json) describes a candidate's participation in a public election, not party membership. [Evidence, privacy and corrections](docs/CONTRIBUTING.md).

A future `data/<country_code>.json` contains `sources`, `retrieved_on`, `country_code` and `candidacies`. Each key is `<country_code>:candidacy:<uuid4>`. Allocate it once, separately from the person's ID. The current model covers one candidacy per person per election, in one electoral district. A national compensation list is not a second candidacy. Do not apply this constraint to other election systems without checking their rules.

| Field | Meaning |
| --- | --- |
| `person_id` | Random UUIDv4 assigned once to an eligible person. Reuse across elections and countries. No country prefix. |
| `ballot_name` | Official election-time name, not a matching key or a permanent preferred name. |
| `election_id`, `district_code` | Look up `elections[election_id].districts[district_code]` in the same country's election snapshot. |
| `ballot_number` | Optional public candidate number as a string, only when unique within an election. Never match people across elections on this value. |
| `party_id` **or** `other_list_name` **or** `independent: true` | Exactly one. Match `results.parties` by ID, `results.other_lists` by election-time name, or the combined independent group. |
| `source` | Official HTTPS evidence of candidacy, also listed in `sources`. |
| `votes` | Optional individual vote count. Omit unknown values; zero is a known result. For `list_vote_target: "list"`, only independents can have individual votes. |
| `flags` | Optional sourced questions about an otherwise verified record. |

## Private Estonian archive review

`python3 -I -B tools/archive_ee.py YEAR "$review_dir"` checks final district results against the sibling `elections/data/ee.json`. Use an existing owner-only directory outside Git and `umask 077`. The tool reads official result tables in memory, checks totals, and reports counts only. See `--help` for supported elections.

Each `rkYEAR-pending.json` holds one election's `pending` rows keyed by ballot number, not a `candidacies` snapshot. Neither person nor candidacy UUIDs are saved here. An identical rerun leaves the original retrieval date and bytes intact. Review any mismatch or incomplete file privately; never replace the original automatically.

Two archive counts require explicit review against [Valimised Eestis 1992–2015](https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf):

- 1992 (`excluded: 1`): all 25 independents on p. 38 matched the results. The extra district 12 entry is absent there. The importer pins that district page and stops on a change; zero votes alone never justify exclusion.
- 1999 (`shortfall: 1`): 1,884 results, not the 1,885 on p. 50. Eesti Maarahva Erakond has 166 results versus 167 in the table. Do not invent a missing row or a zero vote. Both elections reconcile to every district and list vote total.

## Checks

With Python 3.9+ and `jsonschema` 4.18+, run `python3 -B -m unittest discover -s tools`. Tests use synthetic records only. The optional sibling check uses aggregate election data, not candidate records.

For Estonia, see `../people/docs/ESTONIA.md` and `../people/docs/IMPACT.md` in the sibling `people` checkout for the legal and impact assessments. `data/` is ignored to reduce accidental commits, not to authorise real-data intake. Its `tools/check_links.py` verifies that every candidacy is indexed by the right global UUID and every person has at least one candidacy.

After a country is approved, run `python3 -I tools/validate.py data/ee.json ../elections/data/ee.json` on reviewed inputs. Check the election snapshot with its own validator first. The check rejects reused person/candidacy UUIDs, repeated people in one election, and candidate counts above known election, district, list or list-within-district totals. A zero in `district_candidates` rules out a candidacy for that group in that district. Missing counts do not. Individual votes must fit the relevant national and district list totals. Partial snapshots are allowed. A passing check cannot prove identity or that a URL establishes candidacy.
