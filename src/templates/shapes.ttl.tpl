@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix cao: <https://leger.ca/cao/> .
@prefix shp: <https://leger.ca/cao/shapes/> .

# SHACL shapes for CAO. A violation is a data-quality issue. A compliance finding is different:
# it needs a criterion, a scope and a rationale, which the Finding shape enforces.
# Generated from src/templates/shapes.ttl.tpl by src/build.py.

shp:Prefixes a owl:Ontology ;
    sh:declare [ sh:prefix "cao" ; sh:namespace "https://leger.ca/cao/"^^xsd:anyURI ] ,
               [ sh:prefix "rdfs" ; sh:namespace "http://www.w3.org/2000/01/rdf-schema#"^^xsd:anyURI ] ,
               [ sh:prefix "rdf" ; sh:namespace "http://www.w3.org/1999/02/22-rdf-syntax-ns#"^^xsd:anyURI ] ,
               [ sh:prefix "xsd" ; sh:namespace "http://www.w3.org/2001/XMLSchema#"^^xsd:anyURI ] .

shp:InstrumentShape a sh:NodeShape ; sh:targetClass cao:Instrument ;
    sh:property [ sh:path dcterms:title ; sh:minCount 1 ; sh:message "An instrument needs a title." ] ;
    sh:property [ sh:path cao:hasJurisdiction ; sh:minCount 1 ; sh:message "An instrument needs a jurisdiction." ] ;
    sh:or ( [ sh:path cao:issuedBy ; sh:minCount 1 ] [ sh:path cao:hasParty ; sh:minCount 1 ] ) ;
    sh:message "An instrument needs an issuer or contracting parties." .

shp:InstrumentVersionShape a sh:NodeShape ; sh:targetClass cao:InstrumentVersion ;
    sh:property [ sh:path cao:versionOf ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:Instrument ; sh:message "A version belongs to exactly one instrument." ] ;
    sh:property [ sh:path cao:versionLabel ; sh:minCount 1 ; sh:maxCount 1 ] ;
    sh:property [ sh:path dcterms:language ; sh:minCount 1 ; sh:message "A version has a language." ] ;
    sh:property [ sh:path cao:effectiveFrom ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:date ] ;
    sh:property [ sh:path cao:effectiveFrom ; sh:lessThanOrEquals cao:effectiveTo ] .

shp:ProvisionShape a sh:NodeShape ; sh:targetClass cao:Provision ;
    sh:property [ sh:path cao:inVersion ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:InstrumentVersion ; sh:message "A provision is anchored to one specific instrument version." ] ;
    sh:property [ sh:path cao:authoritativeReference ; sh:minCount 1 ] ;
    sh:property [ sh:path cao:sourceWording ; sh:minCount 1 ] .

shp:InterpretationShape a sh:NodeShape ; sh:targetClass cao:Interpretation ;
    sh:property [ sh:path cao:interpretsProvision ; sh:minCount 1 ; sh:class cao:Provision ] ;
    sh:property [ sh:path cao:interpretationText ; sh:minCount 1 ] ;
    sh:property [ sh:path cao:proposedBy ; sh:minCount 1 ; sh:class cao:Agent ] ;
    sh:property [ sh:path cao:approvedBy ; sh:minCount 1 ; sh:severity sh:Warning ; sh:message "Interpretation not yet approved." ] .

shp:BindingBasisShape a sh:NodeShape ; sh:targetClass cao:BindingBasis ;
    sh:property [ sh:path cao:bindsEntity ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:Agent ] ;
    sh:property [ sh:path cao:bindsInstrumentVersion ; sh:minCount 1 ; sh:class cao:InstrumentVersion ] ;
    sh:property [ sh:path cao:hasBasisType ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:BindingBasisType ] ;
    sh:property [ sh:path cao:rationale ; sh:minCount 1 ] ;
    sh:property [ sh:path cao:effectiveFrom ; sh:minCount 1 ; sh:datatype xsd:date ] .

shp:RequirementShape a sh:NodeShape ; sh:targetClass cao:Requirement ;
    sh:property [ sh:path cao:derivedFromProvision ; sh:minCount 1 ; sh:class cao:Provision ] ;
    sh:property [ sh:path cao:hasInterpretation ; sh:minCount 1 ; sh:class cao:Interpretation ] ;
    sh:property [ sh:path cao:hasDutyHolder ; sh:minCount 1 ; sh:class cao:Agent ] ;
    sh:property [ sh:path cao:actionText ; sh:minCount 1 ] ;
    sh:property [ sh:path cao:objectText ; sh:minCount 1 ] ;
    sh:property [ sh:path cao:expectedOutcomeText ; sh:minCount 1 ] ;
    sh:property [ sh:path cao:hasCriterion ; sh:minCount 1 ; sh:class cao:AssessmentCriterion ] ;
    sh:property [ sh:path cao:effectiveFrom ; sh:minCount 1 ; sh:datatype xsd:date ] ;
    sh:property [ sh:path cao:effectiveFrom ; sh:lessThanOrEquals cao:effectiveTo ] ;
    sh:property [ sh:path cao:proposedBy ; sh:minCount 1 ] .

shp:AssessmentCriterionShape a sh:NodeShape ; sh:targetClass cao:AssessmentCriterion ;
    sh:property [ sh:path rdfs:label ; sh:minCount 1 ] .

shp:FactShape a sh:NodeShape ; sh:targetClass cao:Fact ;
    sh:property [ sh:path cao:factAbout ; sh:minCount 1 ] ;
    sh:property [ sh:path cao:factText ; sh:minCount 1 ; sh:maxCount 1 ] ;
    sh:property [ sh:path cao:factValidFrom ; sh:minCount 1 ; sh:datatype xsd:date ] ;
    sh:property [ sh:path cao:recordedOn ; sh:minCount 1 ; sh:datatype xsd:date ; sh:message "A fact records when it became known, apart from when it was true." ] .

shp:ScopeShape a sh:NodeShape ; sh:targetClass cao:Scope ;
    sh:property [ sh:path cao:scopeSubject ; sh:minCount 1 ] ;
    sh:property [ sh:path rdfs:label ; sh:minCount 1 ] .

shp:PopulationShape a sh:NodeShape ; sh:targetClass cao:PopulationDefinition ;
    sh:property [ sh:path cao:populationSize ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:integer ] ;
    sh:property [ sh:path cao:recordedOn ; sh:minCount 1 ; sh:datatype xsd:date ] .

shp:DeadlineShape a sh:NodeShape ; sh:targetClass cao:Deadline ;
    sh:property [ sh:path cao:deadlineRule ; sh:minCount 1 ] ;
    sh:sparql [ a sh:SPARQLConstraint ; sh:prefixes shp:Prefixes ;
        sh:message "A deadline started by an event must state why that event was chosen." ;
        sh:select "SELECT $this WHERE { $this cao:startedByEvent ?e . FILTER NOT EXISTS { $this cao:triggerSelectionBasis ?b } }" ] .

shp:DecisionShape a sh:NodeShape ; sh:targetClass cao:Decision ;
    sh:property [ sh:path cao:decidesRequirement ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:Requirement ; sh:message "A decision names the requirement version it concerns." ] ;
    sh:property [ sh:path cao:usesInterpretation ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:Interpretation ; sh:message "A decision names the interpretation it applied." ] ;
    sh:property [ sh:path cao:aboutSubject ; sh:minCount 1 ] ;
    sh:property [ sh:path cao:hasScope ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:Scope ; sh:message "A decision names its scope." ] ;
    sh:property [ sh:path cao:rationale ; sh:minCount 1 ; sh:message "A decision states its rationale." ] ;
    sh:property [ sh:path cao:periodStart ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:date ] ;
    sh:property [ sh:path cao:periodEnd ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:date ] ;
    sh:property [ sh:path cao:periodStart ; sh:lessThanOrEquals cao:periodEnd ] ;
    sh:property [ sh:path cao:recordedOn ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:date ; sh:message "A decision records the date it was recorded." ] ;
    sh:property [ sh:path cao:decidedBy ; sh:minCount 1 ; sh:class cao:Agent ; sh:message "A decision names the responsible party." ] ;
    sh:property [ sh:path cao:proposedBy ; sh:minCount 1 ; sh:class cao:Agent ] ;
    sh:property [ sh:path cao:approvedBy ; sh:minCount 1 ; sh:severity sh:Warning ; sh:message "Decision not yet approved." ] .

shp:ApplicabilityDecisionShape a sh:NodeShape ; sh:targetClass cao:ApplicabilityDecision ;
    sh:property [ sh:path cao:applicabilityOutcome ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:ApplicabilityOutcome ] ;
    sh:sparql [ a sh:SPARQLConstraint ; sh:prefixes shp:Prefixes ;
        sh:message "An undetermined applicability decision must identify the missing fact." ;
        sh:select "SELECT $this WHERE { $this cao:applicabilityOutcome cao:OutcomeUndetermined . FILTER NOT EXISTS { $this cao:missingFactDescription ?m } }" ] .

shp:ComplianceDeterminationShape a sh:NodeShape ; sh:targetClass cao:ComplianceDetermination ;
    sh:property [ sh:path cao:determinationOutcome ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:DeterminationOutcome ] ;
    sh:property [ sh:path cao:basedOnAssessment ; sh:minCount 1 ; sh:class cao:Assessment ] ;
    sh:property [ sh:path cao:basedOnFinding ; sh:minCount 1 ; sh:class cao:Finding ] ;
    sh:sparql [ a sh:SPARQLConstraint ; sh:prefixes shp:Prefixes ;
        sh:message "A satisfied determination needs a finding with supporting evidence." ;
        sh:select "SELECT $this WHERE { $this cao:determinationOutcome cao:DetSatisfied . FILTER NOT EXISTS { $this cao:basedOnFinding ?f . ?f cao:hasEvidenceUse ?u . ?u cao:evidenceRelation cao:EvSupports } }" ] ;
    sh:sparql [ a sh:SPARQLConstraint ; sh:prefixes shp:Prefixes ;
        sh:message "A satisfied determination cannot rest on a finding that is not satisfied." ;
        sh:select "SELECT $this WHERE { $this cao:determinationOutcome cao:DetSatisfied ; cao:basedOnFinding ?f . ?f cao:findingOutcome ?o . FILTER(?o != cao:DetSatisfied) }" ] .

shp:AccountabilityShape a sh:NodeShape ; sh:targetClass cao:AccountabilityAssignment ;
    sh:property [ sh:path cao:assignedAgent ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:Agent ] ;
    sh:property [ sh:path cao:hasRoleType ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:RoleType ] ;
    sh:property [ sh:path cao:hasScope ; sh:minCount 1 ; sh:class cao:Scope ] ;
    sh:property [ sh:path cao:effectiveFrom ; sh:minCount 1 ; sh:datatype xsd:date ] ;
    sh:property [ sh:path cao:delegatedFrom ; sh:class cao:AccountabilityAssignment ] .

shp:ControlImplementationShape a sh:NodeShape ; sh:targetClass cao:ControlImplementation ;
    sh:property [ sh:path cao:implementsObjective ; sh:minCount 1 ; sh:class cao:ControlObjective ] ;
    sh:property [ sh:path cao:ownedBy ; sh:minCount 1 ; sh:class cao:Agent ] ;
    sh:property [ sh:path cao:hasScope ; sh:minCount 1 ; sh:class cao:Scope ] .

shp:ControlCoverageShape a sh:NodeShape ; sh:targetClass cao:ControlCoverage ;
    sh:property [ sh:path cao:coversCriterion ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:AssessmentCriterion ; sh:message "A coverage record names the specific criterion covered." ] ;
    sh:property [ sh:path cao:coverageLevel ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:CoverageLevel ] ;
    sh:or ( [ sh:path cao:coverageByImplementation ; sh:minCount 1 ] [ sh:path cao:coverageByObjective ; sh:minCount 1 ] ) ;
    sh:sparql [ a sh:SPARQLConstraint ; sh:prefixes shp:Prefixes ;
        sh:message "Partial coverage must identify the remaining gap." ;
        sh:select "SELECT $this WHERE { $this cao:coverageLevel cao:CoveragePartial . FILTER NOT EXISTS { $this cao:hasGap ?g } }" ] .

shp:GapShape a sh:NodeShape ; sh:targetClass cao:Gap ;
    sh:property [ sh:path cao:gapDescription ; sh:minCount 1 ] .

shp:MappingShape a sh:NodeShape ; sh:targetClass cao:Mapping ;
    sh:property [ sh:path cao:mapsFrom ; sh:minCount 1 ; sh:maxCount 1 ] ;
    sh:property [ sh:path cao:mapsTo ; sh:minCount 1 ; sh:maxCount 1 ] ;
    sh:property [ sh:path cao:sourceVersion ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:InstrumentVersion ; sh:message "A mapping names the source version." ] ;
    sh:property [ sh:path cao:targetVersion ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:InstrumentVersion ; sh:message "A mapping names the target version." ] ;
    sh:property [ sh:path cao:mappingRelation ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:MappingRelation ] ;
    sh:property [ sh:path cao:mappingDirection ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:MappingDirection ] ;
    sh:property [ sh:path cao:rationale ; sh:minCount 1 ] ;
    sh:property [ sh:path cao:reviewedBy ; sh:minCount 1 ; sh:class cao:Agent ] ;
    sh:property [ sh:path cao:recordedOn ; sh:minCount 1 ; sh:datatype xsd:date ] .

shp:MappingDifferenceShape a sh:NodeShape ; sh:targetClass cao:MappingDifference ;
    sh:property [ sh:path cao:differenceDimension ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:DifferenceDimension ] ;
    sh:property [ sh:path cao:differenceNote ; sh:minCount 1 ] .

shp:EvidenceShape a sh:NodeShape ; sh:targetClass cao:Evidence ;
    sh:property [ sh:path cao:evidenceOrigin ; sh:minCount 1 ; sh:message "Evidence names its origin." ] ;
    sh:property [ sh:path cao:evidenceAbout ; sh:minCount 1 ] ;
    sh:property [ sh:path cao:collectionMethod ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:CollectionMethod ] ;
    sh:property [ sh:path cao:collectedOn ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:date ] ;
    sh:property [ sh:path cao:coveredFrom ; sh:minCount 1 ; sh:datatype xsd:date ] ;
    sh:property [ sh:path cao:coveredTo ; sh:minCount 1 ; sh:datatype xsd:date ] ;
    sh:property [ sh:path cao:coveredFrom ; sh:lessThanOrEquals cao:coveredTo ] ;
    sh:property [ sh:path cao:populationBasis ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:PopulationBasis ] ;
    sh:property [ sh:path cao:accessRestriction ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:AccessRestriction ] ;
    sh:sparql [ a sh:SPARQLConstraint ; sh:prefixes shp:Prefixes ;
        sh:message "Evidence drawn from a sample must describe the sample." ;
        sh:select "SELECT $this WHERE { $this cao:populationBasis cao:PopSample . FILTER NOT EXISTS { $this cao:sampleDescription ?d } }" ] ;
    sh:sparql [ a sh:SPARQLConstraint ; sh:prefixes shp:Prefixes ;
        sh:message "Restricted evidence must give a controlled reference instead of the material." ;
        sh:select "SELECT $this WHERE { $this cao:accessRestriction cao:AccessRestricted . FILTER NOT EXISTS { $this cao:controlledReference ?r } }" ] .

shp:EvidenceUseShape a sh:NodeShape ; sh:targetClass cao:EvidenceUse ;
    sh:property [ sh:path cao:usesEvidence ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:Evidence ] ;
    sh:property [ sh:path cao:useForCriterion ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:AssessmentCriterion ] ;
    sh:property [ sh:path cao:evidenceRelation ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:EvidenceRelation ] ;
    sh:property [ sh:path cao:explanation ; sh:minCount 1 ; sh:message "State how the evidence supports or contradicts the criterion." ] .

shp:AssessmentShape a sh:NodeShape ; sh:targetClass cao:Assessment ;
    sh:property [ sh:path cao:assessesRequirement ; sh:minCount 1 ; sh:class cao:Requirement ] ;
    sh:property [ sh:path cao:assessedBy ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:Agent ] ;
    sh:property [ sh:path cao:usesProcedure ; sh:minCount 1 ; sh:class cao:AssessmentProcedure ] ;
    sh:property [ sh:path cao:hasScope ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:Scope ] ;
    sh:property [ sh:path cao:periodStart ; sh:minCount 1 ; sh:datatype xsd:date ] ;
    sh:property [ sh:path cao:periodEnd ; sh:minCount 1 ; sh:datatype xsd:date ] ;
    sh:property [ sh:path cao:periodStart ; sh:lessThanOrEquals cao:periodEnd ] ;
    sh:property [ sh:path cao:workflowState ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:WorkflowState ] ;
    sh:property [ sh:path cao:recordedOn ; sh:minCount 1 ; sh:datatype xsd:date ] ;
    sh:sparql [ a sh:SPARQLConstraint ; sh:prefixes shp:Prefixes ;
        sh:message "A completed assessment must have at least one finding." ;
        sh:select "SELECT $this WHERE { $this cao:workflowState cao:StateCompleted . FILTER NOT EXISTS { $this cao:hasFinding ?f } }" ] ;
    sh:sparql [ a sh:SPARQLConstraint ; sh:prefixes shp:Prefixes ;
        sh:message "A planned assessment cannot have findings yet." ;
        sh:select "SELECT $this WHERE { $this cao:workflowState cao:StatePlanned ; cao:hasFinding ?f }" ] .

shp:FindingShape a sh:NodeShape ; sh:targetClass cao:Finding ;
    sh:property [ sh:path cao:findingCriterion ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:AssessmentCriterion ; sh:message "A finding names its criterion." ] ;
    sh:property [ sh:path cao:findingOutcome ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:DeterminationOutcome ] ;
    sh:property [ sh:path cao:rationale ; sh:minCount 1 ; sh:message "A finding states its assessment rationale." ] ;
    sh:property [ sh:path cao:hasScope ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:Scope ; sh:message "A finding names its scope." ] ;
    sh:property [ sh:path cao:periodStart ; sh:minCount 1 ; sh:datatype xsd:date ] ;
    sh:property [ sh:path cao:periodEnd ; sh:minCount 1 ; sh:datatype xsd:date ] ;
    sh:property [ sh:path cao:hasEvidenceUse ; sh:minCount 1 ; sh:class cao:EvidenceUse ; sh:message "A finding identifies the evidence used." ] ;
    sh:sparql [ a sh:SPARQLConstraint ; sh:prefixes shp:Prefixes ;
        sh:message "A satisfied finding needs supporting evidence." ;
        sh:select "SELECT $this WHERE { $this cao:findingOutcome cao:DetSatisfied . FILTER NOT EXISTS { $this cao:hasEvidenceUse ?u . ?u cao:evidenceRelation cao:EvSupports } }" ] ;
    sh:sparql [ a sh:SPARQLConstraint ; sh:prefixes shp:Prefixes ;
        sh:message "An inconclusive finding must identify the missing or insufficient evidence." ;
        sh:select "SELECT $this WHERE { $this cao:findingOutcome cao:DetInconclusive . FILTER NOT EXISTS { $this cao:hasGap ?g } }" ] .

shp:IssuedReportShape a sh:NodeShape ; sh:targetClass cao:IssuedReport ;
    sh:property [ sh:path cao:issuedOn ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:date ] ;
    sh:property [ sh:path cao:informationCutoff ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:date ] ;
    sh:property [ sh:path cao:reportsDecision ; sh:minCount 1 ; sh:class cao:Decision ] ;
    sh:sparql [ a sh:SPARQLConstraint ; sh:prefixes shp:Prefixes ;
        sh:message "A report cannot include a decision recorded after its information cut-off." ;
        sh:select "SELECT $this WHERE { $this cao:informationCutoff ?c ; cao:reportsDecision ?d . ?d cao:recordedOn ?r . FILTER(?r > ?c) }" ] .

shp:ComplianceExceptionShape a sh:NodeShape ; sh:targetClass cao:ComplianceException ;
    sh:property [ sh:path cao:exceptionFor ; sh:minCount 1 ; sh:class cao:Requirement ] ;
    sh:property [ sh:path cao:grantedBy ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:Agent ] ;
    sh:property [ sh:path cao:hasScope ; sh:minCount 1 ; sh:class cao:Scope ] ;
    sh:property [ sh:path cao:effectiveFrom ; sh:minCount 1 ; sh:datatype xsd:date ] ;
    sh:property [ sh:path cao:effectiveFrom ; sh:lessThanOrEquals cao:effectiveTo ] ;
    sh:property [ sh:path cao:limitsOfAuthority ; sh:minCount 1 ; sh:message "An exception states the limits of the authority of its grantor." ] ;
    sh:sparql [ a sh:SPARQLConstraint ; sh:prefixes shp:Prefixes ;
        sh:message "An exception that requires approval must record its approval status." ;
        sh:select "SELECT $this WHERE { $this cao:requiresApprovalFrom ?a . FILTER NOT EXISTS { $this cao:approvalStatus ?s } }" ] .

shp:CorrectiveActionShape a sh:NodeShape ; sh:targetClass cao:CorrectiveAction ;
    sh:property [ sh:path cao:addressesFinding ; sh:minCount 1 ; sh:class cao:Finding ] ;
    sh:property [ sh:path cao:ownedBy ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:Agent ] ;
    sh:property [ sh:path cao:dueOn ; sh:minCount 1 ; sh:datatype xsd:date ] ;
    sh:property [ sh:path cao:actionStatus ; sh:minCount 1 ; sh:maxCount 1 ; sh:class cao:ActionStatus ] ;
    sh:sparql [ a sh:SPARQLConstraint ; sh:prefixes shp:Prefixes ;
        sh:message "A closed corrective action needs a completion date, a verification date and a verifier." ;
        sh:select "SELECT $this WHERE { $this cao:actionStatus cao:ActionClosed . FILTER ( NOT EXISTS { $this cao:completedOn ?a } || NOT EXISTS { $this cao:verifiedOn ?b } || NOT EXISTS { $this cao:verifiedBy ?c } ) }" ] .
