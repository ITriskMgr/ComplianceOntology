# AT-03: deadline, actual completion, determination and corrective action for one duty, scope and period.
# Parameters: %REQ% (requirement IRI), %SCOPE% (IRI), %PSTART% (date).
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
PREFIX cao: <https://leger.ca/cao/>
PREFIX ex: <https://leger.ca/cao/fixture/>
SELECT ?deadline ?completed ?determination ?actionStatus ?actionCompleted ?actionVerified
WHERE {
  ?asm a cao:Assessment ; cao:assessesRequirement %REQ% ; cao:hasScope %SCOPE% ; cao:periodStart "%PSTART%"^^xsd:date ;
       cao:hasDeadline ?dl ; cao:hasFinding ?f .
  ?dl cao:dueOn ?deadline .
  ?f cao:hasEvidenceUse ?u . ?u cao:evidenceRelation cao:EvContradicts ; cao:usesEvidence ?ev .
  ?ev cao:evidenceAbout ?act . ?act cao:occurredOn ?completed .
  ?cd a cao:ComplianceDetermination ; cao:decidesRequirement %REQ% ; cao:hasScope %SCOPE% ; cao:periodStart "%PSTART%"^^xsd:date ; cao:determinationOutcome ?o .
  ?o rdfs:label ?determination . FILTER(lang(?determination) = "en")
  OPTIONAL {
    ?ca a cao:CorrectiveAction ; cao:addressesFinding ?f ; cao:actionStatus ?st ; cao:completedOn ?actionCompleted ; cao:verifiedOn ?actionVerified .
    ?st rdfs:label ?actionStatus . FILTER(lang(?actionStatus) = "en")
  }
}
