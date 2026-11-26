# Standards alignments

All alignments are annotations (`skos:closeMatch`, `skos:broadMatch`, `skos:relatedMatch`) and carry no logical commitment. Direction is always **from CAO to the external term**.

## W3C PROV-O

PROV-O object properties are not reused as OWL axioms, so that CAO stays in OWL 2 DL without punning. `skos:*Match` states the correspondence.

| CAO term | Relation | PROV-O term | Limit |
|---|---|---|---|
| agent (`Agent`) | closeMatch | `prov:Agent` | PROV agents also include software agents; CAO Agent covers persons and organisations only. |
| organization (`Organization`) | closeMatch | `prov:Organization` | - |
| person (`Person`) | closeMatch | `prov:Person` | - |
| instrument (`Instrument`) | broadMatch | `prov:Entity` | Everything recorded in CAO is a PROV entity; the match says nothing more. |
| instrument version (`InstrumentVersion`) | broadMatch | `prov:Entity` | A new version is a revision (see supersedesVersion). |
| evidence (`Evidence`) | broadMatch | `prov:Entity` | - |
| decision record (`Decision`) | broadMatch | `prov:Entity` | The decision as a record. The act of deciding would be a PROV activity, which CAO does not model. |
| assessment (`Assessment`) | relatedMatch | `prov:Activity` | CAO keeps the record of the assessment work, not the activity itself. |
| issued report (`IssuedReport`) | broadMatch | `prov:Entity` | - |
| supersedes version (`supersedesVersion`) | closeMatch | `prov:wasRevisionOf` | Same direction: newer to older. |
| supersedes (`supersedes`) | broadMatch | `prov:wasRevisionOf` | CAO also uses it for reassessments that replace a decision; the earlier record stays valid as issued. |
| derived from provision (`derivedFromProvision`) | broadMatch | `prov:wasDerivedFrom` | CAO states which kind of source. |
| interprets provision (`interpretsProvision`) | relatedMatch | `prov:wasDerivedFrom` | An interpretation is derived from a provision but also adds judgement. |
| assessed by (`assessedBy`) | relatedMatch | `prov:wasAssociatedWith` | PROV links agents to activities; CAO links agents to assessment records. |
| proposed by (`proposedBy`) | broadMatch | `prov:wasAttributedTo` | - |
| reviewed by (`reviewedBy`) | broadMatch | `prov:wasAttributedTo` | - |
| approved by (`approvedBy`) | broadMatch | `prov:wasAttributedTo` | - |
| revised by (`revisedBy`) | broadMatch | `prov:wasAttributedTo` | - |
| evidence origin (`evidenceOrigin`) | broadMatch | `prov:wasAttributedTo` | Origin can also be a system, which PROV models as an agent or an activity. |
| recorded on (`recordedOn`) | relatedMatch | `prov:generatedAtTime` | CAO uses the date the information became known, not necessarily when the file was created. |
| collected on (`collectedOn`) | closeMatch | `prov:generatedAtTime` | - |

## NIST OSCAL

OSCAL is a set of JSON, XML and YAML models, not an ontology, so the alignment is a documented correspondence kept in `cao:oscalAlignment`. **Not verified against the current OSCAL schema release**: the NIST pages could not be opened when this draft was written. Confirm element names before relying on them.

| CAO term | OSCAL element | Direction and limits |
|---|---|---|
| requirement (`Requirement`) | catalog: control, statement part | CAO to OSCAL. OSCAL has no deontic type, duty holder or applicability. |
| assessment criterion (`AssessmentCriterion`) | catalog: assessment objective part | CAO to OSCAL. Close when the criterion is an OSCAL objective. |
| control objective (`ControlObjective`) | catalog: control | CAO to OSCAL. |
| control implementation (`ControlImplementation`) | system security plan: implemented-requirement | CAO to OSCAL. OSCAL implementation is per component; CAO adds scope. |
| control coverage (`ControlCoverage`) | system security plan: implemented-requirement statements; by-component | Partial. OSCAL has no coverage level. |
| assessment procedure (`AssessmentProcedure`) | assessment plan: task, assessment-activity | CAO to OSCAL. |
| assessment (`Assessment`) | assessment results: result | CAO to OSCAL. A CAO assessment may carry one result per scope and period. |
| observation (`Observation`) | assessment results: observation | Close. OSCAL observation methods map to collection method. |
| evidence (`Evidence`) | assessment results: observation relevant-evidence; back-matter resource | Partial. OSCAL references evidence, it has no access restriction. |
| finding (`Finding`) | assessment results: finding | Close. OSCAL finding targets a control or objective and links observations and risks. |
| evidence use (`EvidenceUse`) | assessment results: finding related-observations | Partial. |
| corrective action (`CorrectiveAction`) | plan of action and milestones: poam-item; risk response | Partial. |
| risk acceptance (`RiskAcceptance`) | assessment results or POA&M: risk with a status | Partial. OSCAL expresses acceptance as a risk status. |
| issued report (`IssuedReport`) | assessment results: document | CAO to OSCAL. Reproducibility needs CAO's information cut-off. |
| mapping (`Mapping`) | OSCAL mapping model | Partial. Direction and relationship types are similar; CAO adds reviewer and differences. Check against the current schema. |
| applicability decision (`ApplicabilityDecision`) | none | OSCAL has no applicability decision. |
| compliance determination (`ComplianceDetermination`) | none | OSCAL has findings but no overall determination record. |
