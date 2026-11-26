# Reporting rules (handoff section 3): applicable requirements, completed assessments, breaches and undetermined applicability as distinct counts.
# Each requirement is counted once per scope and period window, using the latest record as known on %ASOF%.
# Any rate must name its denominator: completion rate = completed / applicable.
# Parameters: %SCOPE% (IRI), %PSTART%, %PEND% (dates), %ASOF% (date).
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
PREFIX cao: <https://leger.ca/cao/>
PREFIX ex: <https://leger.ca/cao/fixture/>
SELECT ?applicable ?completed ?breached ?undetermined (?applicable AS ?completionRateDenominator)
WHERE {
  { SELECT (COUNT(DISTINCT ?r1) AS ?applicable) WHERE {
      ?d1 a cao:ApplicabilityDecision ; cao:hasScope %SCOPE% ; cao:decidesRequirement ?r1 ; cao:applicabilityOutcome cao:OutcomeApplicable ;
          cao:periodStart ?s1 ; cao:periodEnd ?e1 ; cao:recordedOn ?x1 .
      FILTER(?x1 <= "%ASOF%"^^xsd:date && ?s1 <= "%PEND%"^^xsd:date && ?e1 >= "%PSTART%"^^xsd:date)
      FILTER NOT EXISTS { ?n1 cao:supersedes ?d1 ; cao:recordedOn ?nr1 . FILTER(?nr1 <= "%ASOF%"^^xsd:date) } } }
  { SELECT (COUNT(DISTINCT ?r2) AS ?completed) WHERE {
      ?d2 a cao:Assessment ; cao:hasScope %SCOPE% ; cao:assessesRequirement ?r2 ; cao:workflowState cao:StateCompleted ;
          cao:periodStart ?s2 ; cao:periodEnd ?e2 ; cao:recordedOn ?x2 .
      FILTER(?x2 <= "%ASOF%"^^xsd:date && ?s2 <= "%PEND%"^^xsd:date && ?e2 >= "%PSTART%"^^xsd:date)
      FILTER NOT EXISTS { ?n2 cao:supersedes ?d2 ; cao:recordedOn ?nr2 . FILTER(?nr2 <= "%ASOF%"^^xsd:date) } } }
  { SELECT (COUNT(DISTINCT ?r3) AS ?breached) WHERE {
      ?d3 a cao:ComplianceDetermination ; cao:hasScope %SCOPE% ; cao:decidesRequirement ?r3 ; cao:determinationOutcome cao:DetBreached ;
          cao:periodStart ?s3 ; cao:periodEnd ?e3 ; cao:recordedOn ?x3 .
      FILTER(?x3 <= "%ASOF%"^^xsd:date && ?s3 <= "%PEND%"^^xsd:date && ?e3 >= "%PSTART%"^^xsd:date)
      FILTER NOT EXISTS { ?n3 cao:supersedes ?d3 ; cao:recordedOn ?nr3 . FILTER(?nr3 <= "%ASOF%"^^xsd:date) } } }
  { SELECT (COUNT(DISTINCT ?r4) AS ?undetermined) WHERE {
      ?d4 a cao:ApplicabilityDecision ; cao:hasScope %SCOPE% ; cao:decidesRequirement ?r4 ; cao:applicabilityOutcome cao:OutcomeUndetermined ;
          cao:periodStart ?s4 ; cao:periodEnd ?e4 ; cao:recordedOn ?x4 .
      FILTER(?x4 <= "%ASOF%"^^xsd:date && ?s4 <= "%PEND%"^^xsd:date && ?e4 >= "%PSTART%"^^xsd:date)
      FILTER NOT EXISTS { ?n4 cao:supersedes ?d4 ; cao:recordedOn ?nr4 . FILTER(?nr4 <= "%ASOF%"^^xsd:date) } } }
}
