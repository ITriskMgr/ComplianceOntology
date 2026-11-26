# AT-06 (b): the criteria and evidence behind one scope's assessment, as known on %ASOF%.
# Parameters: %SCOPE% (IRI), %PSTART% (date), %ASOF% (date).
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
PREFIX cao: <https://leger.ca/cao/>
PREFIX ex: <https://leger.ca/cao/fixture/>
SELECT DISTINCT ?crit ?outcome ?ev
WHERE {
  ?asm a cao:Assessment ; cao:hasScope %SCOPE% ; cao:periodStart "%PSTART%"^^xsd:date ; cao:recordedOn ?ar ; cao:hasFinding ?f .
  FILTER(?ar <= "%ASOF%"^^xsd:date)
  FILTER NOT EXISTS { ?n1 cao:supersedes ?asm ; cao:recordedOn ?nr1 . FILTER(?nr1 <= "%ASOF%"^^xsd:date) }
  ?f cao:findingCriterion ?crit ; cao:findingOutcome ?o ; cao:hasEvidenceUse ?u . ?u cao:usesEvidence ?ev .
  ?o rdfs:label ?outcome . FILTER(lang(?outcome) = "en")
}
ORDER BY ?crit ?ev
