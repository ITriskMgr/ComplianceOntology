# Governance and known limitations

## Governance
- All terms are `proposed`. A term becomes `approved` only on explicit sign-off by the owner; the generator never sets that value.
- Each term records `introducedIn`, `requirementRef` (CO-xx or INT), `confidence` and its `dcterms:source`.
- Identifiers are frozen in `src/ids.tsv`. Changes are listed in `CHANGELOG.md`.

## Confidence scale
- **high:** stated verbatim in the requirements handoff (CO-01 to CO-12, decision model, acceptance tests).
- **medium:** a direct modelling consequence of the handoff.
- **low:** an addition beyond the handoff, offered for review.

Current counts: classes 18 high, 58 medium, 3 low; properties 0 high, 127 medium, 9 low; individuals 13 high, 33 medium, 15 low.

## Known limitations
1. No expert review. Treat every definition as a draft.
2. Sources are the handoff and general knowledge of the standards named; no external standard text was reproduced.
3. French labels and definitions are drafted, not reviewed by a translator.
4. HermiT was run on a minimal BFO stub, not the full BFO file, and on an `xsd:dateTime` copy (see modelling decision 13).
5. The base IRI `https://leger.ca/cao/` is provisional and does not dereference.
6. The OSCAL alignment is unverified (the NIST pages could not be opened). Confirm element names before relying on it.
7. The fixture is fictional and covers one duty family (privileged-account review). Other obligation types (for example notification deadlines, data residency) are modelled but not exercised by tests.
8. Not legal advice.
