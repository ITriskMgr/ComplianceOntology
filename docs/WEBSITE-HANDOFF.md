# Website handoff: CAO page on leger.ca

**For:** the website management agent for leger.ca (GoDaddy-hosted, bilingual FR/EN).
**Task:** add a page presenting the Compliance Assurance Ontology (CAO), in French and English, next to the CRGO page (leger.ca/crgo) and the FCGO page (leger.ca/fcgo).
**Source of truth:** https://github.com/ITriskMgr/ComplianceOntology (branch `main`, tag `v0.1.0` once the owner has pushed it). Take every figure from this document or the repository, never from memory.

## 1. What CAO is (use this wording as the base)

**EN:** CAO is an open OWL 2 ontology for compliance assurance. It models how an obligation in a contract, law or standard is read, applied to a scope, covered by controls, backed by evidence, assessed and reported, with time, change and accountability kept explicit. It keeps four decisions apart: whether a requirement applies, how well a control covers it, where the assessment stands, and whether the duty was met. It is built on BFO-2020 and labelled in English and French.

**FR :** CAO est une ontologie OWL 2 ouverte pour l'assurance de la conformité. Elle modélise comment une obligation tirée d'un contrat, d'une loi ou d'une norme est interprétée, appliquée à un périmètre, couverte par des contrôles, appuyée par des preuves, évaluée et rapportée, en rendant explicites le temps, le changement et la responsabilité. Elle distingue quatre décisions : l'exigence s'applique-t-elle, dans quelle mesure un contrôle la couvre, où en est l'évaluation, et le devoir a-t-il été respecté. Elle repose sur BFO-2020 et ses termes sont libellés en anglais et en français.

## 2. Key facts (version 0.1.0, 2026-11-26)

| Item | Value |
|---|---|
| Classes | 79 |
| Properties | 136 (object and data) |
| Named individuals | 61 |
| Languages | EN + FR |
| Upper ontology | BFO-2020 |
| Automated checks | 46 of 46 pass (term coverage, SHACL, 11 invalid cases, 7 acceptance scenarios) |
| Reasoner check | HermiT: consistent, against a minimal BFO stub |
| Licence | CC BY-NC 4.0 |
| Status | First draft: all terms `proposed`, no expert approval yet |
| Base IRI | `https://leger.ca/cao/` (provisional, does not resolve) |

## 3. Mandatory messages (do not omit or soften)

1. **Draft status.** Every term is *proposed* and awaits expert review. Never write "approved", "validated", "official" or "compliant".
2. **Not legal advice.** A modelling and teaching resource only.
3. **Fictional example.** The worked example (Nordvale, Acme Retail, Brightwater Bank) is fictional.
4. **French labels** are drafted, not reviewed by a translator.
5. **Standards alignments** to PROV-O and OSCAL are annotations only, and the OSCAL one is not yet verified. Do not claim OSCAL or PROV-O compatibility.
6. **Base IRI is provisional.**

Banner (EN): *Draft 0.1.0. All terms are proposed and await expert review. Not legal advice.*
Bannière (FR) : *Version préliminaire 0.1.0. Tous les termes sont proposés et en attente de revue par des experts. Ne constitue pas un avis juridique.*

## 4. Suggested page structure

1. Title, one-sentence summary, status banner.
2. The questions it answers (which provision and interpretation, why it applies, who is accountable, which control and evidence, what was known when the report was issued).
3. The four decisions (applicability, control coverage, assessment state, compliance determination), shown as a small table or diagram.
4. Key numbers (table above).
5. Design approach: BFO-2020, bilingual labels, versions and "as of" dates, SHACL checks, provenance and confidence on each term.
6. Worked example (fictional): a contract that requires a quarterly review of privileged accounts, an amendment to monthly, a late completion, and a reassessment after late evidence; the issued report can still be reproduced.
7. Downloads and links (section 5).
8. Limitations (section 3 and `docs/governance.md`).
9. Licence and citation.
10. Relation to CRGO: independent ontology with five connection hooks; no integration exists yet. Do not claim otherwise.
11. Contact: GitHub issues.

Reuse the layout and styles of the existing CRGO and FCGO pages. Create both languages with reciprocal links, as the site already does.

## 5. Links (all under https://github.com/ITriskMgr/ComplianceOntology)

| Purpose | Path |
|---|---|
| Repository | `/` |
| Ontology, Turtle | `/blob/main/ontology/cao.ttl` (raw: `https://raw.githubusercontent.com/ITriskMgr/ComplianceOntology/main/ontology/cao.ttl`) |
| Ontology, RDF/XML | `/blob/main/ontology/cao.owl` (raw the same way) |
| SHACL shapes | `/blob/main/shapes/cao-shapes.ttl` |
| Term index (CSV) | `/blob/main/docs/term-index.csv` |
| Modelling decisions | `/blob/main/docs/modelling.md` |
| Governance and limits | `/blob/main/docs/governance.md` |
| Requirement traceability | `/blob/main/docs/traceability.md` |
| Test report | `/blob/main/docs/test-report.md` |
| Integration with CRGO | `/blob/main/docs/integration-crgo.md` |
| Changelog | `/blob/main/CHANGELOG.md` |
| Licence | `/blob/main/LICENSE` |
| Issues | `/issues` |

Link to GitHub rather than copying files onto the site.

## 6. Citation

Léger, M.-A. (2026). *Compliance Assurance Ontology (CAO)*, version 0.1.0. CC BY-NC 4.0. https://github.com/ITriskMgr/ComplianceOntology

## 7. Licence text for the page

EN: "Released under CC BY-NC 4.0 (attribution, non-commercial). Not legal advice."
FR : « Diffusée sous licence CC BY-NC 4.0 (attribution, usage non commercial). Ne constitue pas un avis juridique. »

## 8. SEO and metadata hints

- Titles: "Compliance Assurance Ontology (CAO) | leger.ca" / "Ontologie d'assurance de la conformité (CAO) | leger.ca".
- Keywords: compliance ontology, OWL 2, BFO, requirements, controls, evidence, assurance, SHACL; FR: ontologie, conformité, exigences, contrôles, preuves, assurance.
- `lang` and `hreflang` pairs for FR and EN.
- Optional schema.org `Dataset`: license `https://creativecommons.org/licenses/by-nc/4.0/`, creator Marc-André Léger, `distribution` with the two raw file URLs, `inLanguage` ["en","fr"].

## 9. What the agent should not do

- Do not alter the ontology, the repository, or the CRGO and FCGO pages.
- Do not invent statistics, endorsements, adopters or dates.
- Do not announce on social media; the owner decides.
- Show the owner a preview before the page goes live.

## 10. Acceptance checklist

- [ ] FR and EN pages exist and link to each other.
- [ ] Status banner and "not legal advice" notice visible without scrolling.
- [ ] Every figure matches section 2.
- [ ] All links in section 5 open (tag `v0.1.0` exists).
- [ ] Licence (CC BY-NC 4.0) and citation present.
- [ ] No claim of approval, endorsement, OSCAL or PROV-O compatibility, or CRGO integration.
- [ ] Page added to the menu next to CRGO and FCGO.
