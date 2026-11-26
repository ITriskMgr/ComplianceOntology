# Integration with CRGO and operational systems

CAO is standalone. It leaves five **hook properties** with open ranges so that CRGO or another system can be connected without importing it:

| Hook | Use |
|---|---|
| `relatesToRiskScenario` | a finding or decision to a risk scenario in a risk model such as CRGO |
| `relatesToTreatmentDecision` | a finding to a risk treatment decision |
| `relatesToPolicyStatement` | a requirement or control to a policy statement |
| `supportedByRecord` | a fact or evidence to an inventory, configuration, IAM/PAM or log record that establishes it |
| `relatesToSecurityEvent` | an observation, evidence or triggering event to an alert, case or playbook run (SIEM/SOAR) |

## Suggested bridge (not built)
A small bridge file would import CAO and CRGO, state that CAO control implementations are CRGO controls (by `owl:equivalentClass` or `rdfs:subClassOf`, to be decided), and narrow the hook ranges to CRGO classes. This is kept out of CAO so that neither ontology depends on the other. Audit use needs no hook: findings, evidence and assessments are already CAO records.

## Provenance and OSCAL
- PROV-O: alignment by `skos:closeMatch`, `skos:broadMatch` and `skos:relatedMatch`, no OWL axioms (`docs/alignments.md`).
- OSCAL: a documented correspondence only, in `cao:oscalAlignment`, direction CAO to OSCAL. **Unverified** against the current schema release. OSCAL is a set of data models, not an ontology, so a mapping loses information both ways (for example OSCAL has no notion of a superseded requirement version).
