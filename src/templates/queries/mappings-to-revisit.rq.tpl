# CO-08: mappings whose source or target instrument version has since been superseded and which have not been replaced.
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
PREFIX cao: <https://leger.ca/cao/>
PREFIX ex: <https://leger.ca/cao/fixture/>
SELECT ?label ?side ?oldVersion ?newVersion
WHERE {
  ?m a cao:Mapping ; rdfs:label ?label .
  { ?m cao:sourceVersion ?old . BIND("source" AS ?side) } UNION { ?m cao:targetVersion ?old . BIND("target" AS ?side) }
  ?new cao:supersedesVersion ?old . ?old rdfs:label ?oldVersion . ?new rdfs:label ?newVersion .
  FILTER NOT EXISTS { ?m2 cao:supersedes ?m }
}
