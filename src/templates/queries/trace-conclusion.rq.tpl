# Release gate: trace a conclusion to its governing provision, interpretation, applicability rationale, accountable party,
# deployed control, evidence, determination and unresolved gaps. Parameter: %DET% (determination IRI).
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
PREFIX cao: <https://leger.ca/cao/>
PREFIX ex: <https://leger.ca/cao/fixture/>
SELECT DISTINCT ?determination ?recorded ?decidedBy ?provisionRef ?instrumentVersion ?versionEffectiveFrom ?wording ?interpretation
                ?applicabilityRationale ?applicabilityRecorded ?dutyHolder ?control ?coverage ?criterion ?evidence ?gap
WHERE {
  %DET% cao:determinationOutcome ?o ; cao:recordedOn ?recorded ; cao:decidedBy ?by ; cao:decidesRequirement ?req ;
        cao:usesInterpretation ?i ; cao:hasScope ?scope ; cao:periodStart ?ps ; cao:basedOnFinding ?f .
  ?o rdfs:label ?determination . FILTER(lang(?determination) = "en")
  ?by rdfs:label ?decidedBy .
  ?req cao:derivedFromProvision ?p ; cao:hasCriterion ?crit . ?crit rdfs:label ?criterion .
  ?p cao:authoritativeReference ?provisionRef ; cao:sourceWording ?wording ; cao:inVersion ?v . FILTER(lang(?wording) = "en")
  ?v rdfs:label ?instrumentVersion ; cao:effectiveFrom ?versionEffectiveFrom .
  ?i cao:interpretationText ?interpretation . FILTER(lang(?interpretation) = "en")
  ?ad a cao:ApplicabilityDecision ; cao:decidesRequirement ?req ; cao:hasScope ?scope ; cao:periodStart ?ps ; cao:rationale ?applicabilityRationale ; cao:recordedOn ?applicabilityRecorded .
  ?asg a cao:AccountabilityAssignment ; cao:hasScope ?scope ; cao:hasRoleType cao:RoleDutyHolder ; cao:assignedAgent ?dh . ?dh rdfs:label ?dutyHolder .
  ?f cao:findingCriterion ?crit ; cao:hasEvidenceUse ?u . ?u cao:usesEvidence ?ev . ?ev rdfs:label ?evidence .
  OPTIONAL { ?cov a cao:ControlCoverage ; cao:coversCriterion ?crit ; cao:coverageLevel ?cl ; cao:coverageByImplementation ?ci . ?ci rdfs:label ?control . ?cl rdfs:label ?coverage . FILTER(lang(?coverage) = "en")
             OPTIONAL { ?cov cao:hasGap ?g . ?g cao:gapDescription ?gap } }
}
