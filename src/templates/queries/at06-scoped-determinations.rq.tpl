# AT-06 (a): one control, several scopes: each scope's own determination, population, deadline and explanation, as known on %ASOF%.
# Parameters: %CTRL% (control implementation IRI), %PSTART% (date), %ASOF% (date).
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
PREFIX cao: <https://leger.ca/cao/>
PREFIX ex: <https://leger.ca/cao/fixture/>
SELECT ?scopeLabel ?reqLabel ?determination ?popSize ?dueOn ?rationale
WHERE {
  %CTRL% cao:hasScope ?scope . ?scope rdfs:label ?scopeLabel ; cao:hasPopulation ?pop . ?pop cao:populationSize ?popSize .
  ?cd a cao:ComplianceDetermination ; cao:hasScope ?scope ; cao:decidesRequirement ?req ; cao:periodStart "%PSTART%"^^xsd:date ;
      cao:determinationOutcome ?o ; cao:rationale ?rationale ; cao:recordedOn ?cr ; cao:basedOnAssessment ?asm .
  FILTER(?cr <= "%ASOF%"^^xsd:date)
  FILTER NOT EXISTS { ?n1 cao:supersedes ?cd ; cao:recordedOn ?nr1 . FILTER(?nr1 <= "%ASOF%"^^xsd:date) }
  ?asm cao:hasDeadline ?dl . ?dl cao:dueOn ?dueOn .
  ?req rdfs:label ?reqLabel . ?o rdfs:label ?determination . FILTER(lang(?determination) = "en")
}
ORDER BY ?scopeLabel
