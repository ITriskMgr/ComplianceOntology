# AT-01 / reporting: duties that apply to a scope in a period, with assessment state and determination, as known on %ASOF%.
# Parameters: %SCOPE% (IRI), %PSTART%, %PEND% (dates), %ASOF% (date the information was known).
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
PREFIX cao: <https://leger.ca/cao/>
PREFIX ex: <https://leger.ca/cao/fixture/>
SELECT ?reqLabel ?pstart ?pend ?state ?determination
WHERE {
  ?ad a cao:ApplicabilityDecision ; cao:hasScope %SCOPE% ; cao:decidesRequirement ?req ; cao:applicabilityOutcome cao:OutcomeApplicable ;
      cao:periodStart ?pstart ; cao:periodEnd ?pend ; cao:recordedOn ?adr .
  FILTER(?adr <= "%ASOF%"^^xsd:date && ?pstart <= "%PEND%"^^xsd:date && ?pend >= "%PSTART%"^^xsd:date)
  FILTER NOT EXISTS { ?n1 cao:supersedes ?ad ; cao:recordedOn ?nr1 . FILTER(?nr1 <= "%ASOF%"^^xsd:date) }
  ?req rdfs:label ?reqLabel .
  OPTIONAL {
    ?asm a cao:Assessment ; cao:assessesRequirement ?req ; cao:hasScope %SCOPE% ; cao:periodStart ?pstart ; cao:periodEnd ?pend ;
         cao:workflowState ?st ; cao:recordedOn ?ar .
    FILTER(?ar <= "%ASOF%"^^xsd:date)
    FILTER NOT EXISTS { ?n2 cao:supersedes ?asm ; cao:recordedOn ?nr2 . FILTER(?nr2 <= "%ASOF%"^^xsd:date) }
    ?st rdfs:label ?state . FILTER(lang(?state) = "en")
  }
  OPTIONAL {
    ?cd a cao:ComplianceDetermination ; cao:decidesRequirement ?req ; cao:hasScope %SCOPE% ; cao:periodStart ?pstart ; cao:periodEnd ?pend ;
        cao:determinationOutcome ?do ; cao:recordedOn ?cr .
    FILTER(?cr <= "%ASOF%"^^xsd:date)
    FILTER NOT EXISTS { ?n3 cao:supersedes ?cd ; cao:recordedOn ?nr3 . FILTER(?nr3 <= "%ASOF%"^^xsd:date) }
    ?do rdfs:label ?determination . FILTER(lang(?determination) = "en")
  }
}
ORDER BY ?pstart ?reqLabel
