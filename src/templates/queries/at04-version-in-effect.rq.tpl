# AT-04 (a): which version of a duty is in effect on a date. The chain starts at the first requirement version.
# Parameters: %ROOT% (first requirement version IRI), %ONDATE% (date).
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
PREFIX cao: <https://leger.ca/cao/>
PREFIX ex: <https://leger.ca/cao/fixture/>
SELECT ?reqLabel ?recurrence ?versionLabel ?effectiveFrom ?effectiveTo
WHERE {
  ?req cao:supersedesRequirement* %ROOT% ; cao:effectiveFrom ?effectiveFrom ; cao:hasRecurrence ?r ; cao:derivedFromProvision ?p ; rdfs:label ?reqLabel .
  ?p cao:inVersion ?v . ?v cao:versionLabel ?versionLabel .
  ?r rdfs:label ?recurrence . FILTER(lang(?recurrence) = "en")
  OPTIONAL { ?req cao:effectiveTo ?effectiveTo }
  FILTER(?effectiveFrom <= "%ONDATE%"^^xsd:date && (!BOUND(?effectiveTo) || ?effectiveTo >= "%ONDATE%"^^xsd:date))
}
