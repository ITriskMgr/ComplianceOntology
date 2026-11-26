# AT-07: the determination for a duty, scope and period as known on a date, with the decision date and the evidence behind it.
# Parameters: %REQ% (requirement IRI), %SCOPE% (IRI), %PSTART% (date), %ASOF% (date).
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
PREFIX cao: <https://leger.ca/cao/>
PREFIX ex: <https://leger.ca/cao/fixture/>
SELECT DISTINCT ?determination ?decision ?recorded ?supersedes ?evidence ?evidenceCollected
WHERE {
  ?decision a cao:ComplianceDetermination ; cao:decidesRequirement %REQ% ; cao:hasScope %SCOPE% ; cao:periodStart "%PSTART%"^^xsd:date ;
            cao:determinationOutcome ?o ; cao:recordedOn ?recorded .
  FILTER(?recorded <= "%ASOF%"^^xsd:date)
  FILTER NOT EXISTS { ?n1 cao:supersedes ?decision ; cao:recordedOn ?nr1 . FILTER(?nr1 <= "%ASOF%"^^xsd:date) }
  ?o rdfs:label ?determination . FILTER(lang(?determination) = "en")
  OPTIONAL { ?decision cao:supersedes ?supersedes }
  OPTIONAL { ?decision cao:basedOnFinding ?f . ?f cao:hasEvidenceUse ?u . ?u cao:usesEvidence ?evidence . ?evidence cao:collectedOn ?evidenceCollected }
}
ORDER BY ?evidence
