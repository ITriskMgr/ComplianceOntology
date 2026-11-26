# AT-05 (b): the contractual population on a date. An account leaves it only through an exception that is effective and, where approval is required, approved.
# Parameters: %SCOPE% (IRI), %ASOF% (date).
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
PREFIX cao: <https://leger.ca/cao/>
PREFIX ex: <https://leger.ca/cao/fixture/>
SELECT ?acct ?label ?excluded
WHERE {
  %SCOPE% cao:hasPopulation ?pop . ?pop cao:hasMember ?acct . ?acct rdfs:label ?label .
  BIND(
    EXISTS { ?x1 cao:affectsMember ?acct ; cao:effectiveFrom ?f1 . OPTIONAL { ?x1 cao:effectiveTo ?t1 }
             FILTER(?f1 <= "%ASOF%"^^xsd:date && (!BOUND(?t1) || ?t1 >= "%ASOF%"^^xsd:date)) ?x1 cao:approvalStatus cao:ApprovalObtained }
    || EXISTS { ?x2 cao:affectsMember ?acct ; cao:effectiveFrom ?f2 . OPTIONAL { ?x2 cao:effectiveTo ?t2 }
             FILTER(?f2 <= "%ASOF%"^^xsd:date && (!BOUND(?t2) || ?t2 >= "%ASOF%"^^xsd:date)) FILTER NOT EXISTS { ?x2 cao:requiresApprovalFrom ?ap } }
    AS ?excluded)
}
ORDER BY ?acct
