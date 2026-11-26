# AT-05 (a): exceptions, who granted them, the approval they need, and the limits of the grantor's authority.
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
PREFIX cao: <https://leger.ca/cao/>
PREFIX ex: <https://leger.ca/cao/fixture/>
SELECT ?exLabel ?kind ?grantedBy ?approver ?status ?limits ?member
WHERE {
  ?ex a ?k ; rdfs:label ?exLabel ; cao:grantedBy ?g ; cao:limitsOfAuthority ?limits .
  ?k rdfs:subClassOf cao:ComplianceException ; rdfs:label ?kind . FILTER(lang(?kind) = "en")
  ?g rdfs:label ?grantedBy .
  OPTIONAL { ?ex cao:requiresApprovalFrom ?a . ?a rdfs:label ?approver }
  OPTIONAL { ?ex cao:approvalStatus ?s . ?s rdfs:label ?status . FILTER(lang(?status) = "en") }
  OPTIONAL { ?ex cao:affectsMember ?member }
}
