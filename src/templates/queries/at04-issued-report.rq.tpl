# AT-04 (b) and AT-07: what an issued report contained, with the requirement version and instrument version behind each decision.
# Parameter: %RPT% (report IRI).
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
PREFIX cao: <https://leger.ca/cao/>
PREFIX ex: <https://leger.ca/cao/fixture/>
SELECT ?reportLabel ?issued ?cutoff ?decision ?reqLabel ?versionLabel ?recorded ?result
WHERE {
  %RPT% rdfs:label ?reportLabel ; cao:issuedOn ?issued ; cao:informationCutoff ?cutoff ; cao:reportsDecision ?decision .
  ?decision cao:decidesRequirement ?req ; cao:recordedOn ?recorded .
  ?req rdfs:label ?reqLabel ; cao:derivedFromProvision ?p . ?p cao:inVersion ?v . ?v cao:versionLabel ?versionLabel .
  OPTIONAL { ?decision cao:determinationOutcome ?o . ?o rdfs:label ?dl . FILTER(lang(?dl) = "en") }
  OPTIONAL { ?decision cao:applicabilityOutcome ?a . ?a rdfs:label ?al . FILTER(lang(?al) = "en") }
  BIND(COALESCE(?dl, ?al) AS ?result)
}
ORDER BY ?recorded ?decision
