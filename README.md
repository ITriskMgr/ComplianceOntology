# Compliance Assurance Ontology (CAO)

An OWL 2 ontology for **compliance assurance**: how an obligation in a contract, law or standard is read, applied to a scope, covered by controls, backed by evidence, assessed and reported, with time, change and accountability kept explicit. Aligned to BFO-2020. English and French labels and definitions. Version 0.1.0, a first draft: every term is `proposed` and none has had expert review.

It is a standalone sibling of [FCGO](https://github.com/ITriskMgr/FinancialCrimeOntology) and is designed to connect to CRGO later (see `docs/integration-crgo.md`). Nothing in CRGO is changed.

## What it answers
- Which provision, in which version of which instrument, creates this requirement, and what interpretation was applied?
- Does the requirement apply to this scope in this period, and why (or what fact is missing)?
- Who is accountable, which control is deployed, how well does it cover each criterion, and what is the gap?
- What evidence was used, how does it relate to each criterion, and what was true when the report was issued?

Four decisions are kept apart so that none is read as another: **applicability** (applicable / not applicable / undetermined), **control coverage** (full / partial / none / unassessed), **assessment state** (planned / in progress / completed) and **compliance determination** (satisfied / breached / inconclusive). Full coverage describes design only; operation needs its own evidence.

## Layout
| Path | Content |
|---|---|
| `ontology/cao.ttl`, `cao.owl` | the ontology (Turtle and RDF/XML) |
| `shapes/cao-shapes.ttl` | SHACL shapes (data quality, not ontology semantics) |
| `fixtures/valid/` | fictional two-contract example (Nordvale, Acme Retail, Brightwater Bank) |
| `fixtures/invalid/` | 11 invalid cases, each a described change to the valid fixture |
| `queries/` | SPARQL for AT-01 to AT-07, counts, mapping review and the release-gate trace |
| `src/` | generator (`terms.py` vocabulary, `fixture_data.py`, `build.py`, `templates/`) |
| `tests/` | `run_tests.py`, `reason.py`, `qlib.py` |
| `docs/` | modelling, governance, traceability, integration, open decisions, alignments, test report, term index |

## Reproduce from a clean checkout
```
pip install -r requirements.txt     # needs Java for HermiT
python3 src/build.py                # regenerates ontology, shapes, fixtures, queries, term index
python3 src/make_docs.py            # regenerates docs/traceability.md
python3 tests/run_tests.py          # 46 checks, writes docs/test-report.md
```
Identifiers (`CAO_nnnnnnn`) are frozen in `src/ids.tsv`; never delete a line, deprecate the term instead.

## Release gate
Run `queries/trace-conclusion.rq` (set the determination in the query) to follow a conclusion as issued back to its provision, instrument version, interpretation, applicability rationale, accountable party, control, evidence, determination and open gaps. `tests/run_tests.py` does this for two determinations.

## Standards and limits
BFO-2020 is imported; PROV-O and OSCAL are alignments by annotation only. The OSCAL alignment is **not verified** against the current NIST release. See `docs/alignments.md` and `docs/open-decisions.md`.

Licence: CC BY-NC 4.0 (same as CRGO). This is a modelling aid, not legal advice. The fixture is fictional.
