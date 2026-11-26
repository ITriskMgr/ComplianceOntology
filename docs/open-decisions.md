# Open decisions for the owner

1. **Licence.** Settled: CC BY-NC 4.0, the same as CRGO. FCGO stays CC BY 4.0.
2. **Standalone or CRGO module.** Settled: standalone with five connection hooks.
3. **Base IRI.** `https://leger.ca/cao/` is provisional.
4. **Naming.** Settled: "Compliance Assurance Ontology" and the prefix `cao`.
5. **OSCAL.** Verify the alignment against the current NIST release before publishing it.
6. **Approval.** All terms are `proposed`; only the owner approves.
7. **Roles.** Accountability roles are a value set (`RoleType`). Subclassing BFO roles instead would allow richer reasoning but costs flexibility.
8. **Date datatype.** Keep `xsd:date` (readable, outside the OWL 2 datatype map) or switch to `xsd:dateTime` (reasoner friendly).
9. **GitHub repository.** The CITATION points to `ITriskMgr/ComplianceOntology`; it has not been created or pushed.
