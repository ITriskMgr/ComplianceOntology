# AT-02: what was found for one criterion, with the evidence used and any evidence gap, as known on %ASOF%.
# Parameters: %SCOPE% (IRI), %CRIT% (criterion IRI), %ASOF% (date).
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
PREFIX cao: <https://leger.ca/cao/>
PREFIX ex: <https://leger.ca/cao/fixture/>
SELECT ?critLabel ?outcome ?rationale ?gapDescription ?evidenceLabel ?relation ?explanation
WHERE {
  ?asm a cao:Assessment ; cao:hasScope %SCOPE% ; cao:recordedOn ?ar ; cao:hasFinding ?f .
  FILTER(?ar <= "%ASOF%"^^xsd:date)
  FILTER NOT EXISTS { ?n1 cao:supersedes ?asm ; cao:recordedOn ?nr1 . FILTER(?nr1 <= "%ASOF%"^^xsd:date) }
  ?f cao:findingCriterion %CRIT% ; cao:findingOutcome ?o ; cao:rationale ?rationale .
  %CRIT% rdfs:label ?critLabel .
  ?o rdfs:label ?outcome . FILTER(lang(?outcome) = "en")
  OPTIONAL { ?f cao:hasGap ?gap . ?gap cao:gapDescription ?gapDescription }
  OPTIONAL {
    ?f cao:hasEvidenceUse ?u . ?u cao:usesEvidence ?ev ; cao:evidenceRelation ?rel ; cao:explanation ?explanation .
    ?ev rdfs:label ?evidenceLabel . ?rel rdfs:label ?relation . FILTER(lang(?relation) = "en")
  }
}
ORDER BY ?relation
