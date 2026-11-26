# -*- coding: utf-8 -*-
"""Term tables for CAO (Compliance Assurance Ontology).
Format (pipe-separated, one term per line):
  CLASS : key | en | fr | parent | def_en | def_fr | CO-ids
  PROP  : key | en | fr | kind(O/D) | domain | range | def_en | def_fr | CO-ids
  IND   : key | en | fr | class | def_en | def_fr | CO-ids
parent/domain/range are term keys, BFO shortcuts (GDC, PROC, ROLE, IC, MAT, ENT) or xsd:* names.
"""

CLASSES = """
Instrument|instrument|instrument normatif|GDC|Authoritative or binding document that creates, states or adopts requirements: legislation, regulation, contract, standard, internal policy, certification criteria or guidance.|Document faisant autorité ou contraignant qui crée, énonce ou adopte des exigences : loi, règlement, contrat, norme, politique interne, critères de certification ou guide.|CO-01
Legislation|legislation|loi|Instrument|Instrument enacted by a legislature.|Instrument adopté par un organe législatif.|CO-01
Regulation|regulation|règlement|Instrument|Instrument made under a statute by a competent authority.|Instrument pris en vertu d'une loi par une autorité compétente.|CO-01
Contract|contract|contrat|Instrument|Instrument that binds its contracting parties by agreement, including its schedules and amendments.|Instrument liant les parties contractantes par accord, y compris ses annexes et modifications.|CO-01
Standard|standard|norme|Instrument|Instrument published by a standards body or industry group and binding only when adopted by law, contract or policy.|Instrument publié par un organisme de normalisation ou un regroupement sectoriel, contraignant seulement lorsqu'il est adopté par la loi, un contrat ou une politique.|CO-01
InternalPolicy|internal policy|politique interne|Instrument|Instrument adopted by an organisation to bind itself and its personnel.|Instrument adopté par une organisation pour s'obliger elle-même et son personnel.|CO-01
CertificationCriteria|certification criteria|critères de certification|Instrument|Instrument whose satisfaction a certifying body assesses to grant or keep a certification.|Instrument dont un organisme de certification évalue le respect pour accorder ou maintenir une certification.|CO-01
Guidance|guidance|document d'orientation|Instrument|Instrument that explains or recommends how to meet requirements and is not binding by itself.|Instrument qui explique ou recommande la manière de respecter des exigences et qui n'est pas contraignant en soi.|CO-01
InstrumentVersion|instrument version|version d'un instrument|GDC|Specific version of an instrument, in one language, with its own effective period.|Version précise d'un instrument, dans une langue donnée, avec sa propre période d'effet.|CO-01;CO-05
Provision|provision|disposition|GDC|Identifiable part of one instrument version, such as a clause, section or control statement, that can be cited exactly.|Partie identifiable d'une version d'un instrument, comme une clause, un article ou un énoncé de mesure, qui peut être citée avec précision.|CO-02
Interpretation|interpretation|interprétation|GDC|The organisation's reading of a provision, kept next to the source wording it interprets.|Lecture qu'une organisation fait d'une disposition, conservée avec le texte source qu'elle interprète.|CO-02
BindingBasis|binding basis|fondement d'application|GDC|Record of why an instrument binds an entity, for a period: statute, contractual incorporation, policy adoption or voluntary adoption.|Enregistrement du motif pour lequel un instrument lie une entité, pour une période : loi, incorporation contractuelle, adoption par politique ou adoption volontaire.|CO-01
BindingBasisType|binding basis type|type de fondement d'application|GDC|Value set of the kinds of binding basis.|Ensemble de valeurs des types de fondement d'application.|CO-01
Jurisdiction|jurisdiction|juridiction|IC|Territory or legal order within which an instrument has authority.|Territoire ou ordre juridique dans lequel un instrument fait autorité.|CO-01
Agent|agent|agent|IC|Person or organisation able to hold duties, take decisions or provide evidence.|Personne ou organisation capable de détenir des obligations, de prendre des décisions ou de fournir des preuves.|CO-06
Organization|organization|organisation|Agent|Agent that is a legal entity or an organised group.|Agent qui est une entité juridique ou un groupe organisé.|CO-06
Person|person|personne|Agent|Agent that is a human being.|Agent qui est un être humain.|CO-06
Requirement|requirement|exigence|GDC|Assessable duty derived from a provision in a specific instrument version, with a duty holder, action, object, expected outcome and, where relevant, recipient. One provision can yield several requirements.|Obligation évaluable tirée d'une disposition d'une version précise d'un instrument, avec un débiteur, une action, un objet, un résultat attendu et, au besoin, un destinataire. Une disposition peut donner plusieurs exigences.|CO-02;CO-03
Obligation|obligation|obligation|Requirement|Requirement that something must be done.|Exigence selon laquelle quelque chose doit être fait.|CO-03
Prohibition|prohibition|interdiction|Requirement|Requirement that something must not be done.|Exigence selon laquelle quelque chose ne doit pas être fait.|CO-03
Permission|permission|permission|Requirement|Requirement that something may be done, possibly under conditions.|Exigence selon laquelle quelque chose peut être fait, éventuellement sous conditions.|CO-03
Recommendation|recommendation|recommandation|Requirement|Requirement that something should be done, without being mandatory.|Exigence selon laquelle quelque chose devrait être fait, sans être obligatoire.|CO-03
AssessmentCriterion|assessment criterion|critère d'évaluation|GDC|Independently testable condition drawn from a requirement, used to judge whether it was met.|Condition vérifiable de façon indépendante, tirée d'une exigence, qui sert à juger si elle a été respectée.|CO-02;CO-10
RequirementCondition|requirement condition|condition de l'exigence|GDC|Condition stated in the wording under which a requirement applies.|Condition énoncée dans le texte selon laquelle une exigence s'applique.|CO-03
RequirementCarveOut|requirement carve-out|exclusion prévue par l'exigence|GDC|Exception stated in the wording of a requirement, as distinct from an exception granted later.|Exception énoncée dans le texte d'une exigence, à distinguer d'une exception accordée par la suite.|CO-03
Fact|fact|fait|GDC|Statement about the world that bears on applicability, with the period in which it was true kept apart from the date it became known.|Énoncé sur la réalité qui influe sur l'applicabilité, dont la période de validité est distincte de la date à laquelle il est devenu connu.|CO-04;CO-05
JurisdictionFact|jurisdiction fact|fait de juridiction|Fact|Fact about the place where an entity operates or is established.|Fait relatif au lieu où une entité exerce ses activités ou est établie.|CO-04
ActivityFact|activity fact|fait d'activité|Fact|Fact about an activity an entity carries out.|Fait relatif à une activité exercée par une entité.|CO-04
DataFact|data fact|fait de données|Fact|Fact about the kind or volume of data handled.|Fait relatif au type ou au volume de données traitées.|CO-04
ContractFact|contract fact|fait contractuel|Fact|Fact about a contract and its parties.|Fait relatif à un contrat et à ses parties.|CO-04
ServiceFact|service fact|fait de service|Fact|Fact about a service provided or received.|Fait relatif à un service fourni ou reçu.|CO-04
EventFact|event fact|fait d'événement|Fact|Fact that a triggering event occurred.|Fait indiquant qu'un événement déclencheur s'est produit.|CO-04;CO-05
Scope|scope|périmètre|GDC|Declared set of entities, systems, activities and population within which a decision or assessment is made, for example one customer contract.|Ensemble déclaré d'entités, de systèmes, d'activités et de population à l'intérieur duquel une décision ou une évaluation est faite, par exemple un contrat client.|CO-04;CO-09
PopulationDefinition|population definition|définition de la population|GDC|Definition of the set of items that a requirement covers within a scope, with the members known at the time.|Définition de l'ensemble des éléments visés par une exigence dans un périmètre, avec les membres connus à ce moment.|CO-04
System|system|système|MAT|Information system or hosted environment that can be the subject of a requirement or assessment.|Système d'information ou environnement hébergé pouvant faire l'objet d'une exigence ou d'une évaluation.|CO-04
Activity|activity|activité|PROC|Business or technical activity that an entity carries out and that can trigger or be subject to requirements.|Activité d'affaires ou technique exercée par une entité, pouvant déclencher des exigences ou y être soumise.|CO-04
TriggeringEvent|triggering event|événement déclencheur|PROC|Occurrence that starts a duty or a deadline.|Événement qui fait naître une obligation ou fait courir un délai.|CO-05
Deadline|deadline|échéance|GDC|Date by which a duty must be met, with the rule that fixes it and, where relevant, the event that started it.|Date à laquelle une obligation doit être respectée, avec la règle qui la fixe et, au besoin, l'événement qui l'a déclenchée.|CO-05
Recurrence|recurrence|périodicité|GDC|Value set of recurrence patterns of a duty.|Ensemble de valeurs des périodicités d'une obligation.|CO-05
Decision|decision record|enregistrement de décision|GDC|Identifiable record of a decision linked to a requirement, interpretation, subject, scope, period, recording date and responsible party.|Enregistrement identifiable d'une décision liée à une exigence, une interprétation, un sujet, un périmètre, une période, une date d'enregistrement et une personne responsable.|CO-04;CO-10
ApplicabilityDecision|applicability decision|décision d'applicabilité|Decision|Decision on whether a requirement governs a subject in the stated circumstances: applicable, not applicable or undetermined.|Décision sur la question de savoir si une exigence régit un sujet dans les circonstances indiquées : applicable, non applicable ou indéterminée.|CO-04
ComplianceDetermination|compliance determination|détermination de conformité|Decision|Conclusion, justified by evidence, on whether a requirement was satisfied, breached or inconclusive for a scope and period.|Conclusion, justifiée par des preuves, sur le respect d'une exigence : respectée, enfreinte ou non concluante pour un périmètre et une période.|CO-10
ApplicabilityOutcome|applicability outcome|résultat d'applicabilité|GDC|Value set of applicability outcomes.|Ensemble de valeurs des résultats d'applicabilité.|CO-04
DeterminationOutcome|determination outcome|résultat de détermination|GDC|Value set of compliance determination outcomes.|Ensemble de valeurs des résultats de détermination de conformité.|CO-10
CoverageLevel|coverage level|niveau de couverture|GDC|Value set of control coverage levels. Coverage describes design, not operation.|Ensemble de valeurs des niveaux de couverture par les mesures de sécurité. La couverture décrit la conception, non le fonctionnement.|CO-07
WorkflowState|workflow state|état d'avancement|GDC|Value set of assessment workflow states.|Ensemble de valeurs des états d'avancement d'une évaluation.|CO-10
AccountabilityRole|accountability role|rôle de responsabilité|ROLE|Role an agent holds within the scope of a requirement or control for a period, for example duty holder or assessor.|Rôle qu'un agent occupe dans le périmètre d'une exigence ou d'une mesure pour une période, par exemple débiteur ou évaluateur.|CO-06
RoleType|role type|type de rôle|GDC|Value set of the accountability roles used in assignment records.|Ensemble de valeurs des rôles de responsabilité utilisés dans les enregistrements d'attribution.|CO-06
AccountabilityAssignment|accountability assignment|attribution de responsabilité|GDC|Record that an agent holds a role for a requirement or scope during a period, including delegation, shared responsibility and third-party involvement.|Enregistrement indiquant qu'un agent occupe un rôle pour une exigence ou un périmètre durant une période, y compris délégation, responsabilité partagée et intervention d'un tiers.|CO-06
ControlObjective|control objective|objectif de contrôle|GDC|Statement of what a control must achieve.|Énoncé de ce qu'une mesure de contrôle doit accomplir.|CO-07
ControlImplementation|control implementation|mise en œuvre d'un contrôle|GDC|Record of a control as deployed in a given environment, with its owner and scope. One implementation can serve several scopes.|Enregistrement d'un contrôle tel que déployé dans un environnement donné, avec son responsable et son périmètre. Une mise en œuvre peut servir plusieurs périmètres.|CO-07
ControlCoverage|control coverage|couverture par les contrôles|GDC|Record of how far a control objective or implementation addresses one criterion, with any remaining gap and compensating control.|Enregistrement de la mesure dans laquelle un objectif ou une mise en œuvre de contrôle répond à un critère, avec l'écart restant et le contrôle compensatoire.|CO-07
Gap|gap|écart|GDC|Difference between what is required and what is covered or evidenced.|Différence entre ce qui est exigé et ce qui est couvert ou démontré.|CO-07;CO-10
CoverageGap|coverage gap|écart de couverture|Gap|Gap in how a requirement is addressed by controls.|Écart dans la manière dont une exigence est prise en charge par les contrôles.|CO-07
EvidenceGap|evidence gap|écart de preuve|Gap|Missing or insufficient evidence needed to reach a conclusion.|Preuve manquante ou insuffisante pour parvenir à une conclusion.|CO-10
Mapping|mapping|correspondance|GDC|Directed correspondence between an element of one instrument version and an element of another, with relationship, rationale, reviewer and differences.|Correspondance orientée entre un élément d'une version d'un instrument et un élément d'une autre, avec relation, justification, réviseur et différences.|CO-08
MappingRelation|mapping relation|relation de correspondance|GDC|Value set of coverage relationships between mapped elements.|Ensemble de valeurs des relations de couverture entre éléments mis en correspondance.|CO-08
MappingDirection|mapping direction|sens de la correspondance|GDC|Value set of mapping directions.|Ensemble de valeurs des sens de correspondance.|CO-08
MappingDifference|mapping difference|différence de correspondance|GDC|Recorded difference between mapped elements along one dimension.|Différence consignée entre des éléments mis en correspondance selon une dimension.|CO-08
DifferenceDimension|difference dimension|dimension de différence|GDC|Value set of dimensions along which mapped elements can differ.|Ensemble de valeurs des dimensions selon lesquelles des éléments mis en correspondance peuvent différer.|CO-08
Evidence|evidence|preuve|GDC|Record of material with its origin, collection method and time, period covered, entity or system, population or sample, and access restrictions. May point to sensitive material by controlled reference instead of holding it.|Enregistrement d'éléments probants avec leur origine, leur méthode et leur date de collecte, la période visée, l'entité ou le système, la population ou l'échantillon, et les restrictions d'accès. Peut renvoyer à du matériel sensible par référence contrôlée au lieu de le contenir.|CO-09
EvidenceUse|evidence use|utilisation d'une preuve|GDC|Record that an assessment used an item of evidence for one criterion, saying whether it supports or contradicts and why.|Enregistrement indiquant qu'une évaluation a utilisé une preuve pour un critère, précisant si elle l'appuie ou le contredit et pourquoi.|CO-09;CO-10
EvidenceRelation|evidence relation|relation de preuve|GDC|Value set of how evidence bears on a criterion.|Ensemble de valeurs de la manière dont une preuve se rapporte à un critère.|CO-09
CollectionMethod|collection method|méthode de collecte|GDC|Value set of evidence collection methods.|Ensemble de valeurs des méthodes de collecte de preuves.|CO-09
PopulationBasis|population basis|base de population|GDC|Value set stating whether evidence covers the full population, a sample or an unknown share.|Ensemble de valeurs indiquant si une preuve couvre toute la population, un échantillon ou une part inconnue.|CO-09
AccessRestriction|access restriction|restriction d'accès|GDC|Value set of access restrictions on evidence.|Ensemble de valeurs des restrictions d'accès aux preuves.|CO-09
Assessment|assessment|évaluation|GDC|Record of assessment work against criteria, with procedure, assessor, scope, period, observations, findings and workflow state. A completed assessment can still be inconclusive.|Enregistrement des travaux d'évaluation selon des critères, avec procédure, évaluateur, périmètre, période, observations, constats et état d'avancement. Une évaluation terminée peut rester non concluante.|CO-10
AssessmentProcedure|assessment procedure|procédure d'évaluation|GDC|Described method used to assess a criterion.|Méthode décrite servant à évaluer un critère.|CO-10
Observation|observation|observation|GDC|What an assessor saw, read or measured, before judging it.|Ce qu'un évaluateur a vu, lu ou mesuré, avant de le juger.|CO-10
Finding|finding|constat|GDC|Judgement on one criterion for a scope and period, with rationale and the evidence used.|Jugement sur un critère pour un périmètre et une période, avec justification et preuves utilisées.|CO-10
IssuedReport|issued report|rapport émis|GDC|Report issued on a date with an information cut-off, listing the decisions it reports so that it can be reproduced later.|Rapport émis à une date, avec une date limite d'information, qui énumère les décisions qu'il rapporte afin de pouvoir être reproduit plus tard.|CO-05;CO-10
ComplianceException|compliance exception|exception à la conformité|GDC|Recorded departure from a requirement, with authority, conditions, scope, effective period and approval.|Dérogation consignée à une exigence, avec autorité, conditions, périmètre, période d'effet et approbation.|CO-11
AuthorizedExemption|authorized exemption|dispense autorisée|ComplianceException|Exception that the issuer of an instrument or its competent authority allows.|Exception que l'émetteur d'un instrument ou son autorité compétente permet.|CO-11
ContractualWaiver|contractual waiver|renonciation contractuelle|ComplianceException|Exception agreed by the party that holds the right under a contract.|Exception convenue par la partie qui détient le droit en vertu d'un contrat.|CO-11
InternalException|internal exception|exception interne|ComplianceException|Exception granted inside an organisation, valid only within the limits of the authority of the person who granted it.|Exception accordée à l'intérieur d'une organisation, valide seulement dans les limites de l'autorité de la personne qui l'a accordée.|CO-11
RiskAcceptance|risk acceptance|acceptation du risque|ComplianceException|Decision by an accountable person to accept the residual risk of a known departure, without changing the departure itself.|Décision d'une personne responsable d'accepter le risque résiduel d'un écart connu, sans modifier l'écart lui-même.|CO-11
ApprovalStatus|approval status|statut d'approbation|GDC|Value set of approval states of an exception.|Ensemble de valeurs des états d'approbation d'une exception.|CO-11
CorrectiveAction|corrective action|action corrective|GDC|Planned work to correct a finding, with owner, deadline, completion and verification. Closing it does not erase the finding.|Travaux prévus pour corriger un constat, avec responsable, échéance, achèvement et vérification. Sa fermeture n'efface pas le constat.|CO-11
ActionStatus|action status|statut de l'action|GDC|Value set of corrective action states.|Ensemble de valeurs des états d'une action corrective.|CO-11
""".strip().splitlines()

# ---------------------------------------------------------------- properties
PROPS = """
versionOf|version of|version de|O|InstrumentVersion|Instrument|Links an instrument version to the instrument it expresses.|Relie une version d'instrument à l'instrument qu'elle exprime.|CO-01
issuedBy|issued by|émis par|O|Instrument|Agent|Links an instrument to its issuer.|Relie un instrument à son émetteur.|CO-01
hasParty|has contracting party|a pour partie contractante|O|Instrument|Agent|Links a contract to a party that it binds.|Relie un contrat à une partie qu'il lie.|CO-01
hasJurisdiction|has jurisdiction|a pour juridiction|O|Instrument|Jurisdiction|Links an instrument to the jurisdiction in which it has authority.|Relie un instrument à la juridiction dans laquelle il fait autorité.|CO-01
incorporatesVersion|incorporates version|incorpore la version|O|InstrumentVersion|InstrumentVersion|Links an instrument version to another version that it incorporates by reference.|Relie une version d'instrument à une autre version qu'elle incorpore par renvoi.|CO-01
bindsInstrumentVersion|binds instrument version|applique la version|O|BindingBasis|InstrumentVersion|Links a binding basis to the instrument version that binds the entity.|Relie un fondement d'application à la version d'instrument qui lie l'entité.|CO-01
bindsEntity|binds entity|lie l'entité|O|BindingBasis|Agent|Links a binding basis to the entity that is bound.|Relie un fondement d'application à l'entité liée.|CO-01
hasBasisType|has basis type|a pour type de fondement|O|BindingBasis|BindingBasisType|Links a binding basis to its type.|Relie un fondement d'application à son type.|CO-01
inVersion|in version|dans la version|O|Provision|InstrumentVersion|Links a provision to the one instrument version it belongs to.|Relie une disposition à l'unique version d'instrument dont elle fait partie.|CO-02
authoritativeReference|authoritative reference|référence officielle|D|Provision|xsd:string|Citation of the provision in the authoritative source.|Citation de la disposition dans la source officielle.|CO-02
sourceWording|source wording|texte source|D|Provision|rdf:langString|Wording of the provision as published, in a given language.|Texte de la disposition tel que publié, dans une langue donnée.|CO-02
interpretsProvision|interprets provision|interprète la disposition|O|Interpretation|Provision|Links an interpretation to the provision it reads.|Relie une interprétation à la disposition qu'elle lit.|CO-02
interpretationText|interpretation text|texte de l'interprétation|D|Interpretation|rdf:langString|The organisation's reading of the provision.|Lecture de la disposition par l'organisation.|CO-02
supersedesVersion|supersedes version|remplace la version|O|InstrumentVersion|InstrumentVersion|Links an instrument version to the earlier version it replaces. The earlier version is kept.|Relie une version d'instrument à la version antérieure qu'elle remplace. La version antérieure est conservée.|CO-05
amendsVersion|amends version|modifie la version|O|InstrumentVersion|InstrumentVersion|Links an amending version to the version it amends.|Relie une version modificatrice à la version qu'elle modifie.|CO-05
derivedFromProvision|derived from provision|tirée de la disposition|O|Requirement|Provision|Links a requirement to the provision it comes from.|Relie une exigence à la disposition dont elle provient.|CO-02
hasInterpretation|has interpretation|a pour interprétation|O|Requirement|Interpretation|Links a requirement to the interpretation on which it rests.|Relie une exigence à l'interprétation sur laquelle elle repose.|CO-02
hasCriterion|has criterion|a pour critère|O|Requirement|AssessmentCriterion|Links a requirement to one of its independently assessed criteria.|Relie une exigence à l'un de ses critères évalués indépendamment.|CO-02
supersedesRequirement|supersedes requirement|remplace l'exigence|O|Requirement|Requirement|Links a requirement to the earlier requirement version it replaces.|Relie une exigence à la version antérieure d'exigence qu'elle remplace.|CO-05
hasDutyHolder|has duty holder|a pour débiteur|O|Requirement|Agent|Links a requirement to the agent that owes the duty.|Relie une exigence à l'agent qui doit s'en acquitter.|CO-03
hasRecipient|has recipient|a pour bénéficiaire|O|Requirement|Agent|Links a requirement to the agent to whom the duty is owed or to whom its outcome is delivered.|Relie une exigence à l'agent envers qui l'obligation est due ou à qui son résultat est livré.|CO-03
hasCondition|has condition|a pour condition|O|Requirement|RequirementCondition|Links a requirement to a condition stated in its wording.|Relie une exigence à une condition énoncée dans son texte.|CO-03
hasCarveOut|has carve-out|a pour exclusion|O|Requirement|RequirementCarveOut|Links a requirement to an exception stated in its wording.|Relie une exigence à une exception énoncée dans son texte.|CO-03
actionText|action|action|D|Requirement|xsd:string|What the duty holder must, must not, may or should do.|Ce que le débiteur doit, ne doit pas, peut ou devrait faire.|CO-03
objectText|object|objet|D|Requirement|xsd:string|What the action is applied to.|Ce sur quoi porte l'action.|CO-03
expectedOutcomeText|expected outcome|résultat attendu|D|Requirement|xsd:string|Result that satisfies the duty.|Résultat qui permet de respecter l'obligation.|CO-03
hasDeadline|has deadline|a pour échéance|O|ENT|Deadline|Links a requirement or an assessment to a deadline.|Relie une exigence ou une évaluation à une échéance.|CO-05
hasRecurrence|has recurrence|a pour périodicité|O|Requirement|Recurrence|Links a requirement to the recurrence pattern of the duty.|Relie une exigence à la périodicité de l'obligation.|CO-05
dueOn|due on|échéant le|D|ENT|xsd:date|Date by which a duty or corrective action must be completed.|Date à laquelle une obligation ou une action corrective doit être achevée.|CO-05;CO-11
deadlineRule|deadline rule|règle d'échéance|D|Deadline|xsd:string|Wording of the rule that fixes the deadline.|Libellé de la règle qui fixe l'échéance.|CO-05
startedByEvent|started by event|déclenchée par l'événement|O|Deadline|TriggeringEvent|Links a deadline to the event that actually started it.|Relie une échéance à l'événement qui l'a réellement déclenchée.|CO-05
triggerSelectionBasis|trigger selection basis|motif du choix du déclencheur|D|Deadline|xsd:string|Reason for choosing that event as the start of the deadline.|Motif du choix de cet événement comme point de départ de l'échéance.|CO-05
candidateTrigger|candidate trigger|déclencheur potentiel|O|Deadline|TriggeringEvent|Links a deadline to an event considered as its trigger, whether or not it was chosen.|Relie une échéance à un événement envisagé comme déclencheur, qu'il ait été retenu ou non.|CO-05
publishedOn|published on|publié le|D|InstrumentVersion|xsd:date|Date on which an instrument version was published or signed.|Date de publication ou de signature d'une version d'instrument.|CO-05
effectiveFrom|effective from|en vigueur à compter du|D|ENT|xsd:date|First date on which a version, requirement, exception or assignment has effect.|Première date à laquelle une version, une exigence, une exception ou une attribution produit effet.|CO-05
effectiveTo|effective to|en vigueur jusqu'au|D|ENT|xsd:date|Last date on which a version, requirement, exception or assignment has effect. Absent while open-ended.|Dernière date à laquelle une version, une exigence, une exception ou une attribution produit effet. Absente tant que la période est ouverte.|CO-05
repealedOn|repealed on|abrogé le|D|InstrumentVersion|xsd:date|Date on which an instrument version was repealed.|Date d'abrogation d'une version d'instrument.|CO-05
versionLabel|version label|étiquette de version|D|InstrumentVersion|xsd:string|Identifier of a version as the issuer states it.|Identifiant d'une version tel que l'émetteur l'indique.|CO-01
occurredOn|occurred on|survenu le|D|ENT|xsd:date|Date on which an event or activity occurred.|Date à laquelle un événement ou une activité est survenu.|CO-05
decidesRequirement|decides requirement|statue sur l'exigence|O|Decision|Requirement|Links a decision to the requirement version it concerns.|Relie une décision à la version d'exigence qu'elle concerne.|CO-04;CO-10
usesInterpretation|uses interpretation|s'appuie sur l'interprétation|O|Decision|Interpretation|Links a decision to the interpretation it applied.|Relie une décision à l'interprétation qu'elle a appliquée.|CO-04
aboutSubject|about subject|porte sur le sujet|O|Decision|ENT|Links a decision to the entity, activity or system it concerns.|Relie une décision à l'entité, l'activité ou le système qu'elle concerne.|CO-04
hasScope|has scope|a pour périmètre|O|ENT|Scope|Links a decision, assessment or implementation to the scope it is made in.|Relie une décision, une évaluation ou une mise en œuvre au périmètre dans lequel elle s'inscrit.|CO-04
applicabilityOutcome|has applicability outcome|a pour résultat d'applicabilité|O|ApplicabilityDecision|ApplicabilityOutcome|States the applicability outcome of a decision.|Indique le résultat d'applicabilité d'une décision.|CO-04
determinationOutcome|has determination outcome|a pour résultat de détermination|O|ComplianceDetermination|DeterminationOutcome|States the outcome of a compliance determination.|Indique le résultat d'une détermination de conformité.|CO-10
relyingOnFact|relying on fact|s'appuie sur le fait|O|ApplicabilityDecision|Fact|Links an applicability decision to a fact it relied on.|Relie une décision d'applicabilité à un fait sur lequel elle s'appuie.|CO-04
missingFactDescription|missing fact description|description du fait manquant|D|ApplicabilityDecision|xsd:string|Fact that was needed but unavailable, which is why the outcome is undetermined.|Fait nécessaire mais indisponible, ce qui explique que le résultat soit indéterminé.|CO-04
rationale|rationale|justification|D|ENT|xsd:string|Reasoning that supports a decision, finding or mapping.|Raisonnement qui appuie une décision, un constat ou une correspondance.|CO-04;CO-08;CO-10
decidedBy|decided by|décidé par|O|Decision|Agent|Links a decision to the agent who took it.|Relie une décision à l'agent qui l'a prise.|CO-04
periodStart|period start|début de la période|D|ENT|xsd:date|First day of the period to which a decision, assessment or criterion applies.|Premier jour de la période visée par une décision, une évaluation ou un critère.|CO-05
periodEnd|period end|fin de la période|D|ENT|xsd:date|Last day of the period to which a decision, assessment or criterion applies.|Dernier jour de la période visée par une décision, une évaluation ou un critère.|CO-05
recordedOn|recorded on|consigné le|D|ENT|xsd:date|Date on which a record became known and was recorded, distinct from the period it describes.|Date à laquelle un enregistrement est devenu connu et a été consigné, distincte de la période qu'il décrit.|CO-05;CO-12
supersedes|supersedes|remplace|O|ENT|ENT|Links a record to the earlier record of the same kind that it replaces. The earlier record is kept.|Relie un enregistrement à l'enregistrement antérieur de même nature qu'il remplace. L'enregistrement antérieur est conservé.|CO-05;CO-12
factAbout|fact about|fait relatif à|O|Fact|ENT|Links a fact to the entity, system or activity it describes.|Relie un fait à l'entité, au système ou à l'activité qu'il décrit.|CO-04
factText|fact statement|énoncé du fait|D|Fact|xsd:string|Statement of the fact.|Énoncé du fait.|CO-04
factValidFrom|fact valid from|fait valide à compter du|D|Fact|xsd:date|First day on which the fact was true.|Premier jour où le fait était vrai.|CO-04;CO-05
factValidTo|fact valid to|fait valide jusqu'au|D|Fact|xsd:date|Last day on which the fact was true. Absent while still true.|Dernier jour où le fait était vrai. Absent tant que le fait demeure vrai.|CO-04;CO-05
scopeSubject|scope subject|sujet du périmètre|O|Scope|ENT|Links a scope to an entity, system or activity it includes.|Relie un périmètre à une entité, un système ou une activité qu'il inclut.|CO-04
hasPopulation|has population|a pour population|O|Scope|PopulationDefinition|Links a scope to its population definition.|Relie un périmètre à sa définition de population.|CO-04
hasMember|has member|a pour membre|O|PopulationDefinition|ENT|Links a population to one of its known members.|Relie une population à l'un de ses membres connus.|CO-04
populationSize|population size|taille de la population|D|PopulationDefinition|xsd:integer|Number of members in the population as known when recorded.|Nombre de membres de la population connus au moment de la consignation.|CO-04
hasAssignment|has assignment|a pour attribution|O|Requirement|AccountabilityAssignment|Links a requirement to an accountability assignment.|Relie une exigence à une attribution de responsabilité.|CO-06
assignedAgent|assigned agent|agent désigné|O|AccountabilityAssignment|Agent|Links an assignment to the agent who holds the role.|Relie une attribution à l'agent qui occupe le rôle.|CO-06
hasRoleType|has role type|a pour type de rôle|O|AccountabilityAssignment|RoleType|Links an assignment to the role held.|Relie une attribution au rôle occupé.|CO-06
delegatedFrom|delegated from|délégué par|O|AccountabilityAssignment|AccountabilityAssignment|Links an assignment to the assignment from which it was delegated.|Relie une attribution à l'attribution dont elle est déléguée.|CO-06
isThirdParty|is third party|est un tiers|D|AccountabilityAssignment|xsd:boolean|True when the agent is outside the organisation that holds the duty.|Vrai lorsque l'agent est extérieur à l'organisation qui détient l'obligation.|CO-06
responsibilityNote|responsibility note|note de responsabilité|D|AccountabilityAssignment|xsd:string|Description of what is shared or delegated.|Description de ce qui est partagé ou délégué.|CO-06
implementsObjective|implements objective|met en œuvre l'objectif|O|ControlImplementation|ControlObjective|Links an implementation to the objective it realises.|Relie une mise en œuvre à l'objectif qu'elle réalise.|CO-07
ownedBy|owned by|sous la responsabilité de|O|ENT|Agent|Links a control implementation or corrective action to its owner.|Relie une mise en œuvre de contrôle ou une action corrective à son responsable.|CO-06;CO-07;CO-11
coversCriterion|covers criterion|couvre le critère|O|ControlCoverage|AssessmentCriterion|Links a coverage record to the specific criterion it covers.|Relie un enregistrement de couverture au critère précis qu'il couvre.|CO-07
coverageByImplementation|coverage by implementation|couverture par la mise en œuvre|O|ControlCoverage|ControlImplementation|Links a coverage record to the implementation that provides it.|Relie un enregistrement de couverture à la mise en œuvre qui l'assure.|CO-07
coverageByObjective|coverage by objective|couverture par l'objectif|O|ControlCoverage|ControlObjective|Links a coverage record to the objective that provides it.|Relie un enregistrement de couverture à l'objectif qui l'assure.|CO-07
compensatingImplementation|compensating implementation|mise en œuvre compensatoire|O|ControlCoverage|ControlImplementation|Links a coverage record to an implementation that compensates for a shortfall.|Relie un enregistrement de couverture à une mise en œuvre qui compense une insuffisance.|CO-07
coverageLevel|has coverage level|a pour niveau de couverture|O|ControlCoverage|CoverageLevel|States the level of coverage.|Indique le niveau de couverture.|CO-07
hasGap|has gap|comporte l'écart|O|ENT|Gap|Links a coverage record or finding to a remaining gap.|Relie un enregistrement de couverture ou un constat à un écart restant.|CO-07;CO-10
gapDescription|gap description|description de l'écart|D|Gap|xsd:string|Description of what remains uncovered or unevidenced.|Description de ce qui reste non couvert ou non démontré.|CO-07;CO-10
mapsFrom|maps from|a pour origine|O|Mapping|ENT|Links a mapping to the source element.|Relie une correspondance à l'élément d'origine.|CO-08
mapsTo|maps to|a pour cible|O|Mapping|ENT|Links a mapping to the target element.|Relie une correspondance à l'élément cible.|CO-08
sourceVersion|source version|version d'origine|O|Mapping|InstrumentVersion|Links a mapping to the version of the source instrument.|Relie une correspondance à la version de l'instrument d'origine.|CO-08
targetVersion|target version|version cible|O|Mapping|InstrumentVersion|Links a mapping to the version of the target instrument.|Relie une correspondance à la version de l'instrument cible.|CO-08
mappingRelation|has mapping relation|a pour relation de correspondance|O|Mapping|MappingRelation|States how far the source is covered by the target.|Indique dans quelle mesure l'origine est couverte par la cible.|CO-08
mappingDirection|has mapping direction|a pour sens de correspondance|O|Mapping|MappingDirection|States the direction in which the mapping holds.|Indique le sens dans lequel la correspondance est valable.|CO-08
hasMappingDifference|has mapping difference|comporte la différence|O|Mapping|MappingDifference|Links a mapping to a recorded difference.|Relie une correspondance à une différence consignée.|CO-08
differenceDimension|has difference dimension|a pour dimension de différence|O|MappingDifference|DifferenceDimension|States the dimension of a difference.|Indique la dimension d'une différence.|CO-08
differenceNote|difference note|note sur la différence|D|MappingDifference|xsd:string|Description of how the elements differ.|Description de la manière dont les éléments diffèrent.|CO-08
evidenceOrigin|evidence origin|origine de la preuve|O|Evidence|ENT|Links evidence to the agent or system it came from.|Relie une preuve à l'agent ou au système dont elle provient.|CO-09
evidenceAbout|evidence about|preuve relative à|O|Evidence|ENT|Links evidence to the entity or system it describes.|Relie une preuve à l'entité ou au système qu'elle décrit.|CO-09
collectionMethod|has collection method|a pour méthode de collecte|O|Evidence|CollectionMethod|States how evidence was collected.|Indique la manière dont la preuve a été collectée.|CO-09
collectedOn|collected on|collectée le|D|Evidence|xsd:date|Date on which evidence was collected.|Date à laquelle la preuve a été collectée.|CO-09
coveredFrom|covered from|couvre à compter du|D|Evidence|xsd:date|First day of the period the evidence covers.|Premier jour de la période couverte par la preuve.|CO-09
coveredTo|covered to|couvre jusqu'au|D|Evidence|xsd:date|Last day of the period the evidence covers.|Dernier jour de la période couverte par la preuve.|CO-09
populationBasis|has population basis|a pour base de population|O|Evidence|PopulationBasis|States whether evidence covers the full population, a sample or an unknown share.|Indique si la preuve couvre toute la population, un échantillon ou une part inconnue.|CO-09
sampleDescription|sample description|description de l'échantillon|D|Evidence|xsd:string|Description of how a sample was drawn.|Description de la manière dont l'échantillon a été constitué.|CO-09
accessRestriction|has access restriction|a pour restriction d'accès|O|Evidence|AccessRestriction|States the access restriction on evidence.|Indique la restriction d'accès à la preuve.|CO-09
controlledReference|controlled reference|référence contrôlée|D|Evidence|xsd:string|Pointer to restricted material held elsewhere under access control. The material itself is not stored here.|Renvoi vers du matériel restreint conservé ailleurs sous contrôle d'accès. Le matériel lui-même n'est pas stocké ici.|CO-09
usesEvidence|uses evidence|utilise la preuve|O|EvidenceUse|Evidence|Links an evidence use to the evidence.|Relie une utilisation de preuve à la preuve.|CO-09
useForCriterion|use for criterion|utilisée pour le critère|O|EvidenceUse|AssessmentCriterion|Links an evidence use to the criterion it supports or contradicts.|Relie une utilisation de preuve au critère qu'elle appuie ou contredit.|CO-09
evidenceRelation|has evidence relation|a pour relation de preuve|O|EvidenceUse|EvidenceRelation|States whether the evidence supports, contradicts or is insufficient for the criterion.|Indique si la preuve appuie le critère, le contredit ou est insuffisante.|CO-09
explanation|explanation|explication|D|EvidenceUse|xsd:string|How the evidence bears on the criterion.|Manière dont la preuve se rapporte au critère.|CO-10
assessesRequirement|assesses requirement|évalue l'exigence|O|Assessment|Requirement|Links an assessment to the requirement it assesses.|Relie une évaluation à l'exigence qu'elle évalue.|CO-10
assessedBy|assessed by|évaluée par|O|Assessment|Agent|Links an assessment to its assessor.|Relie une évaluation à son évaluateur.|CO-10
usesProcedure|uses procedure|utilise la procédure|O|Assessment|AssessmentProcedure|Links an assessment to the procedure followed.|Relie une évaluation à la procédure suivie.|CO-10
workflowState|has workflow state|a pour état d'avancement|O|Assessment|WorkflowState|States the progress of an assessment.|Indique l'avancement d'une évaluation.|CO-10
hasObservation|has observation|comporte l'observation|O|Assessment|Observation|Links an assessment to an observation.|Relie une évaluation à une observation.|CO-10
hasFinding|has finding|comporte le constat|O|Assessment|Finding|Links an assessment to a finding.|Relie une évaluation à un constat.|CO-10
observationText|observation text|texte de l'observation|D|Observation|xsd:string|What was observed.|Ce qui a été observé.|CO-10
findingCriterion|finding criterion|critère du constat|O|Finding|AssessmentCriterion|Links a finding to the criterion it judges.|Relie un constat au critère qu'il juge.|CO-10
findingOutcome|finding outcome|résultat du constat|O|Finding|DeterminationOutcome|States the outcome of a finding.|Indique le résultat d'un constat.|CO-10
hasEvidenceUse|has evidence use|comporte l'utilisation de preuve|O|Finding|EvidenceUse|Links a finding to an evidence use that supports its outcome.|Relie un constat à une utilisation de preuve qui appuie son résultat.|CO-10
basedOnFinding|based on finding|fondée sur le constat|O|ComplianceDetermination|Finding|Links a determination to a finding it rests on.|Relie une détermination à un constat sur lequel elle repose.|CO-10
basedOnAssessment|based on assessment|fondée sur l'évaluation|O|ComplianceDetermination|Assessment|Links a determination to the assessment behind it.|Relie une détermination à l'évaluation qui la sous-tend.|CO-10
issuedOn|issued on|émis le|D|IssuedReport|xsd:date|Date on which a report was issued.|Date d'émission d'un rapport.|CO-10
informationCutoff|information cut-off|date limite d'information|D|IssuedReport|xsd:date|Date after which information was not taken into account in the report.|Date après laquelle l'information n'a pas été prise en compte dans le rapport.|CO-05;CO-10
reportsDecision|reports decision|rapporte la décision|O|IssuedReport|Decision|Links a report to a decision it reports as issued.|Relie un rapport à une décision qu'il rapporte telle qu'émise.|CO-10
exceptionFor|exception for|exception à|O|ComplianceException|Requirement|Links an exception to the requirement it departs from.|Relie une exception à l'exigence à laquelle elle déroge.|CO-11
grantedBy|granted by|accordée par|O|ComplianceException|Agent|Links an exception to the agent who granted it.|Relie une exception à l'agent qui l'a accordée.|CO-11
requiresApprovalFrom|requires approval from|exige l'approbation de|O|ComplianceException|Agent|Links an exception to an agent whose approval it needs to be valid.|Relie une exception à l'agent dont l'approbation est nécessaire à sa validité.|CO-11
approvalStatus|has approval status|a pour statut d'approbation|O|ComplianceException|ApprovalStatus|States whether the required approval was obtained.|Indique si l'approbation exigée a été obtenue.|CO-11
limitsOfAuthority|limits of authority|limites de l'autorité|D|ComplianceException|xsd:string|Statement of what the grantor could and could not authorise.|Énoncé de ce que la personne qui a accordé l'exception pouvait ou non autoriser.|CO-11
exceptionConditions|exception conditions|conditions de l'exception|D|ComplianceException|xsd:string|Conditions attached to an exception.|Conditions attachées à une exception.|CO-11
affectsMember|affects member|vise le membre|O|ComplianceException|ENT|Links an exception to a population member it would exclude or relax.|Relie une exception à un membre de la population qu'elle exclurait ou assouplirait.|CO-11
addressesFinding|addresses finding|corrige le constat|O|CorrectiveAction|Finding|Links a corrective action to the finding it corrects.|Relie une action corrective au constat qu'elle corrige.|CO-11
actionStatus|has action status|a pour statut d'action|O|CorrectiveAction|ActionStatus|States the status of a corrective action.|Indique le statut d'une action corrective.|CO-11
completedOn|completed on|achevée le|D|CorrectiveAction|xsd:date|Date on which corrective work was completed.|Date d'achèvement des travaux correctifs.|CO-11
verifiedOn|verified on|vérifiée le|D|CorrectiveAction|xsd:date|Date on which completion was verified.|Date de vérification de l'achèvement.|CO-11
verifiedBy|verified by|vérifiée par|O|CorrectiveAction|Agent|Links a corrective action to the agent who verified completion.|Relie une action corrective à l'agent qui a vérifié son achèvement.|CO-11
proposedBy|proposed by|proposé par|O|ENT|Agent|Links a material assertion to the agent who proposed it.|Relie une assertion importante à l'agent qui l'a proposée.|CO-12
reviewedBy|reviewed by|révisé par|O|ENT|Agent|Links a material assertion to the agent who reviewed it.|Relie une assertion importante à l'agent qui l'a révisée.|CO-08;CO-12
approvedBy|approved by|approuvé par|O|ENT|Agent|Links a material assertion to the agent who approved it.|Relie une assertion importante à l'agent qui l'a approuvée.|CO-12
revisedBy|revised by|modifié par|O|ENT|Agent|Links a material assertion to the agent who revised it.|Relie une assertion importante à l'agent qui l'a modifiée.|CO-12
approvedOn|approved on|approuvé le|D|ENT|xsd:date|Date on which an assertion was approved.|Date d'approbation d'une assertion.|CO-12
relatesToRiskScenario|relates to risk scenario|se rapporte au scénario de risque|O|ENT|ENT|Integration hook: links a finding or decision to a risk scenario held in a risk model such as CRGO. Range left open.|Point d'intégration : relie un constat ou une décision à un scénario de risque d'un modèle de risque tel que CRGO. Portée laissée ouverte.|INT
relatesToTreatmentDecision|relates to treatment decision|se rapporte à la décision de traitement|O|ENT|ENT|Integration hook: links a finding to a risk treatment decision. Range left open.|Point d'intégration : relie un constat à une décision de traitement du risque. Portée laissée ouverte.|INT
relatesToPolicyStatement|relates to policy statement|se rapporte à l'énoncé de politique|O|ENT|ENT|Integration hook: links a requirement or control to a policy statement. Range left open.|Point d'intégration : relie une exigence ou un contrôle à un énoncé de politique. Portée laissée ouverte.|INT
supportedByRecord|supported by record|appuyé par l'enregistrement|O|ENT|ENT|Integration hook: links a fact or evidence to an inventory, configuration or log record that establishes it. Range left open.|Point d'intégration : relie un fait ou une preuve à un enregistrement d'inventaire, de configuration ou de journal qui l'établit. Portée laissée ouverte.|INT
relatesToSecurityEvent|relates to security event|se rapporte à l'événement de sécurité|O|ENT|ENT|Integration hook: links an observation, evidence or triggering event to an alert, event, case or playbook run. Range left open.|Point d'intégration : relie une observation, une preuve ou un événement déclencheur à une alerte, un événement, un dossier ou une exécution de scénario d'intervention. Portée laissée ouverte.|INT
""".strip().splitlines()

# ---------------------------------------------------------------- individuals (value sets)
IND = """
BasisStatute|statute|loi|BindingBasisType|The instrument binds the entity directly by law.|L'instrument lie directement l'entité par l'effet de la loi.|CO-01
BasisContract|contractual incorporation|incorporation contractuelle|BindingBasisType|The instrument binds the entity because a contract incorporates it.|L'instrument lie l'entité parce qu'un contrat l'incorpore.|CO-01
BasisPolicy|adoption by policy|adoption par politique|BindingBasisType|The instrument binds the entity because its own policy adopts it.|L'instrument lie l'entité parce que sa propre politique l'adopte.|CO-01
BasisVoluntary|voluntary adoption|adoption volontaire|BindingBasisType|The entity chose to follow the instrument without legal or contractual compulsion.|L'entité a choisi de suivre l'instrument sans contrainte légale ni contractuelle.|CO-01
OutcomeApplicable|applicable|applicable|ApplicabilityOutcome|The requirement governs the subject in the stated circumstances.|L'exigence régit le sujet dans les circonstances indiquées.|CO-04
OutcomeNotApplicable|not applicable|non applicable|ApplicabilityOutcome|The requirement does not govern the subject in the stated circumstances.|L'exigence ne régit pas le sujet dans les circonstances indiquées.|CO-04
OutcomeUndetermined|undetermined|indéterminée|ApplicabilityOutcome|Applicability cannot be decided because a necessary fact is missing.|L'applicabilité ne peut être tranchée parce qu'un fait nécessaire manque.|CO-04
DetSatisfied|satisfied|respectée|DeterminationOutcome|Evidence justifies the conclusion that the requirement was met for the scope and period.|Les preuves justifient la conclusion que l'exigence a été respectée pour le périmètre et la période.|CO-10
DetBreached|breached|enfreinte|DeterminationOutcome|Evidence justifies the conclusion that the requirement was not met.|Les preuves justifient la conclusion que l'exigence n'a pas été respectée.|CO-10
DetInconclusive|inconclusive|non concluante|DeterminationOutcome|Evidence does not allow either conclusion.|Les preuves ne permettent aucune des deux conclusions.|CO-10
CoverageFull|full|complète|CoverageLevel|The design addresses the whole requirement. It does not show that the control operates.|La conception répond à toute l'exigence. Elle ne démontre pas que le contrôle fonctionne.|CO-07
CoveragePartial|partial|partielle|CoverageLevel|The design addresses part of the requirement. A remaining gap is recorded.|La conception répond à une partie de l'exigence. Un écart restant est consigné.|CO-07
CoverageNone|none|nulle|CoverageLevel|The design does not address the requirement.|La conception ne répond pas à l'exigence.|CO-07
CoverageUnassessed|unassessed|non évaluée|CoverageLevel|Coverage has not been assessed.|La couverture n'a pas été évaluée.|CO-07
StatePlanned|planned|prévue|WorkflowState|Assessment is planned and has not started.|L'évaluation est prévue et n'a pas commencé.|CO-10
StateInProgress|in progress|en cours|WorkflowState|Assessment work has started and is not finished.|Les travaux d'évaluation ont commencé et ne sont pas terminés.|CO-10
StateCompleted|completed|terminée|WorkflowState|Assessment work is finished, whatever the conclusion.|Les travaux d'évaluation sont terminés, quelle que soit la conclusion.|CO-10
RecurQuarter|every calendar quarter|chaque trimestre civil|Recurrence|The duty recurs in each calendar quarter.|L'obligation revient à chaque trimestre civil.|CO-05
RecurMonth|every calendar month|chaque mois civil|Recurrence|The duty recurs in each calendar month.|L'obligation revient à chaque mois civil.|CO-05
RecurYear|every calendar year|chaque année civile|Recurrence|The duty recurs in each calendar year.|L'obligation revient à chaque année civile.|CO-05
RecurEvent|on each triggering event|à chaque événement déclencheur|Recurrence|The duty arises each time a triggering event occurs.|L'obligation naît chaque fois qu'un événement déclencheur se produit.|CO-05
RecurOnce|once|une seule fois|Recurrence|The duty arises once.|L'obligation naît une seule fois.|CO-05
RoleDutyHolder|legal duty holder|débiteur légal|RoleType|Agent that owes the duty in law or contract.|Agent qui doit s'acquitter de l'obligation en droit ou par contrat.|CO-06
RoleOperator|operator|exploitant|RoleType|Agent that runs the activity or system the duty concerns.|Agent qui exploite l'activité ou le système visé par l'obligation.|CO-06
RoleControlOwner|control owner|responsable du contrôle|RoleType|Agent accountable for a control working as designed.|Agent responsable du bon fonctionnement d'un contrôle selon sa conception.|CO-06
RoleEvidenceProvider|evidence provider|fournisseur de preuves|RoleType|Agent that supplies evidence.|Agent qui fournit des preuves.|CO-06
RoleAssessor|assessor|évaluateur|RoleType|Agent that assesses and judges.|Agent qui évalue et juge.|CO-06
RoleApprover|approver|approbateur|RoleType|Agent that approves a record, exception or report.|Agent qui approuve un enregistrement, une exception ou un rapport.|CO-06
RoleThirdParty|third party|tiers|RoleType|Agent outside the duty holder that takes part in meeting the duty.|Agent extérieur au débiteur qui participe au respect de l'obligation.|CO-06
RoleRecipient|recipient|bénéficiaire|RoleType|Agent to whom the duty is owed or the outcome delivered.|Agent envers qui l'obligation est due ou à qui le résultat est livré.|CO-06
MapEquivalent|equivalent|équivalente|MappingRelation|Source and target cover the same ground.|L'origine et la cible couvrent le même terrain.|CO-08
MapSubset|source is subset of target|origine incluse dans la cible|MappingRelation|Meeting the target meets all of the source, and the target asks for more.|Respecter la cible suffit à respecter toute l'origine, et la cible demande davantage.|CO-08
MapSuperset|source is superset of target|origine plus large que la cible|MappingRelation|The source asks for more than the target.|L'origine demande davantage que la cible.|CO-08
MapIntersects|intersects|se recoupent|MappingRelation|Source and target overlap without either containing the other.|L'origine et la cible se recoupent sans que l'une contienne l'autre.|CO-08
MapNone|no relationship|aucune relation|MappingRelation|Source and target were compared and do not correspond.|L'origine et la cible ont été comparées et ne correspondent pas.|CO-08
DirSourceToTarget|source to target|de l'origine vers la cible|MappingDirection|The mapping holds from source to target only.|La correspondance n'est valable que de l'origine vers la cible.|CO-08
DirBidirectional|both directions|dans les deux sens|MappingDirection|The mapping holds in both directions.|La correspondance est valable dans les deux sens.|CO-08
DimActor|actor difference|différence d'acteur|DifferenceDimension|The elements address different actors.|Les éléments visent des acteurs différents.|CO-08
DimPopulation|population difference|différence de population|DifferenceDimension|The elements cover different populations.|Les éléments couvrent des populations différentes.|CO-08
DimScope|scope difference|différence de portée|DifferenceDimension|The elements have different scope.|Les éléments ont une portée différente.|CO-08
DimTiming|timing difference|différence de délai|DifferenceDimension|The elements set different timing or frequency.|Les éléments fixent un délai ou une fréquence différents.|CO-08
DimEvidence|evidence difference|différence de preuve|DifferenceDimension|The elements call for different evidence.|Les éléments exigent des preuves différentes.|CO-08
EvSupports|supports|appuie|EvidenceRelation|Evidence supports the criterion.|La preuve appuie le critère.|CO-09
EvContradicts|contradicts|contredit|EvidenceRelation|Evidence contradicts the criterion.|La preuve contredit le critère.|CO-09
EvInsufficient|insufficient|insuffisante|EvidenceRelation|Evidence bears on the criterion but cannot decide it.|La preuve se rapporte au critère mais ne peut le trancher.|CO-09
MethodExamine|examination of records|examen de documents|CollectionMethod|Evidence collected by examining documents or records.|Preuve collectée par l'examen de documents ou de registres.|CO-09
MethodInterview|interview|entrevue|CollectionMethod|Evidence collected by questioning people.|Preuve collectée en interrogeant des personnes.|CO-09
MethodTest|test or reperformance|essai ou réexécution|CollectionMethod|Evidence collected by testing or repeating the activity.|Preuve collectée par un essai ou la réexécution de l'activité.|CO-09
MethodSystemExport|system export|extraction système|CollectionMethod|Evidence collected as an export from a system.|Preuve collectée sous forme d'extraction d'un système.|CO-09
PopFull|full population|population complète|PopulationBasis|Evidence covers the whole population.|La preuve couvre toute la population.|CO-09
PopSample|sample|échantillon|PopulationBasis|Evidence covers a sample.|La preuve couvre un échantillon.|CO-09
PopUnknown|unknown|inconnue|PopulationBasis|The share of the population covered cannot be established.|La part de la population couverte ne peut être établie.|CO-09
AccessOpen|unrestricted|sans restriction|AccessRestriction|Evidence can be shared with anyone concerned.|La preuve peut être communiquée à toute personne concernée.|CO-09
AccessConfidential|confidential|confidentielle|AccessRestriction|Evidence is limited to the parties to the assessment.|La preuve est réservée aux parties à l'évaluation.|CO-09
AccessRestricted|restricted|à accès restreint|AccessRestriction|Evidence is held under access control and referred to, not copied.|La preuve est conservée sous contrôle d'accès et citée, non copiée.|CO-09
ApprovalObtained|approval obtained|approbation obtenue|ApprovalStatus|The required approval was given.|L'approbation exigée a été donnée.|CO-11
ApprovalNotObtained|approval not obtained|approbation non obtenue|ApprovalStatus|The required approval was not given.|L'approbation exigée n'a pas été donnée.|CO-11
ApprovalPending|approval pending|approbation en attente|ApprovalStatus|The required approval has been requested and not yet decided.|L'approbation exigée a été demandée et n'a pas encore été tranchée.|CO-11
ActionOpen|open|ouverte|ActionStatus|Corrective work has not been completed.|Les travaux correctifs ne sont pas achevés.|CO-11
ActionCompleted|completed, not verified|achevée, non vérifiée|ActionStatus|Corrective work is done and awaits verification.|Les travaux correctifs sont faits et attendent d'être vérifiés.|CO-11
ActionClosed|closed|fermée|ActionStatus|Corrective work is done and verified.|Les travaux correctifs sont faits et vérifiés.|CO-11
""".strip().splitlines()

# Confidence: HIGH = the vocabulary is stated word for word in the handoff (section 3 value sets,
# CO-12 language rule, section 5 fixture notions); LOW = additions that go beyond the handoff.
HIGH = set("""ApplicabilityOutcome OutcomeApplicable OutcomeNotApplicable OutcomeUndetermined
DeterminationOutcome DetSatisfied DetBreached DetInconclusive CoverageLevel CoverageFull CoveragePartial CoverageNone CoverageUnassessed
WorkflowState StatePlanned StateInProgress StateCompleted ComplianceException AuthorizedExemption ContractualWaiver InternalException RiskAcceptance
Obligation Prohibition Permission Recommendation ApplicabilityDecision ComplianceDetermination Evidence Finding CorrectiveAction""".split())
LOW = set("""ApprovalStatus ApprovalObtained ApprovalNotObtained ApprovalPending ActionStatus ActionOpen ActionCompleted ActionClosed
IssuedReport informationCutoff reportsDecision relatesToRiskScenario relatesToTreatmentDecision relatesToPolicyStatement supportedByRecord relatesToSecurityEvent
candidateTrigger triggerSelectionBasis MapEquivalent MapSubset MapSuperset MapIntersects MapNone MethodExamine MethodInterview MethodTest MethodSystemExport""".split())

# Disjointness groups (class keys)
RECORDS = """Instrument InstrumentVersion Provision Interpretation BindingBasis Requirement AssessmentCriterion RequirementCondition
RequirementCarveOut Fact Scope PopulationDefinition Deadline Decision AccountabilityAssignment ControlObjective ControlImplementation
ControlCoverage Gap Mapping MappingDifference Evidence EvidenceUse Assessment AssessmentProcedure Observation Finding IssuedReport
ComplianceException CorrectiveAction""".split()
VALUESETS = """BindingBasisType ApplicabilityOutcome DeterminationOutcome CoverageLevel WorkflowState Recurrence RoleType MappingRelation
MappingDirection DifferenceDimension EvidenceRelation CollectionMethod PopulationBasis AccessRestriction ApprovalStatus ActionStatus""".split()
SIBLINGS = [
 "Legislation Regulation Contract Standard InternalPolicy CertificationCriteria Guidance".split(),
 "Obligation Prohibition Permission Recommendation".split(),
 "ApplicabilityDecision ComplianceDetermination".split(),
 "AuthorizedExemption ContractualWaiver InternalException RiskAcceptance".split(),
 "Organization Person".split(),
 "CoverageGap EvidenceGap".split(),
 "Agent System Jurisdiction".split(),
]

# ----- Alignments (annotation only; direction = from CAO term to external term) -----
PROV = "http://www.w3.org/ns/prov#"
ALIGN_PROV = {  # key: (relation, prov local name, limit note)
 "Agent": ("closeMatch", "Agent", "PROV agents also include software agents; CAO Agent covers persons and organisations only."),
 "Organization": ("closeMatch", "Organization", ""),
 "Person": ("closeMatch", "Person", ""),
 "Instrument": ("broadMatch", "Entity", "Everything recorded in CAO is a PROV entity; the match says nothing more."),
 "InstrumentVersion": ("broadMatch", "Entity", "A new version is a revision (see supersedesVersion)."),
 "Evidence": ("broadMatch", "Entity", ""),
 "Decision": ("broadMatch", "Entity", "The decision as a record. The act of deciding would be a PROV activity, which CAO does not model."),
 "Assessment": ("relatedMatch", "Activity", "CAO keeps the record of the assessment work, not the activity itself."),
 "IssuedReport": ("broadMatch", "Entity", ""),
 "supersedesVersion": ("closeMatch", "wasRevisionOf", "Same direction: newer to older."),
 "supersedes": ("broadMatch", "wasRevisionOf", "CAO also uses it for reassessments that replace a decision; the earlier record stays valid as issued."),
 "derivedFromProvision": ("broadMatch", "wasDerivedFrom", "CAO states which kind of source."),
 "interpretsProvision": ("relatedMatch", "wasDerivedFrom", "An interpretation is derived from a provision but also adds judgement."),
 "assessedBy": ("relatedMatch", "wasAssociatedWith", "PROV links agents to activities; CAO links agents to assessment records."),
 "proposedBy": ("broadMatch", "wasAttributedTo", ""),
 "reviewedBy": ("broadMatch", "wasAttributedTo", ""),
 "approvedBy": ("broadMatch", "wasAttributedTo", ""),
 "revisedBy": ("broadMatch", "wasAttributedTo", ""),
 "evidenceOrigin": ("broadMatch", "wasAttributedTo", "Origin can also be a system, which PROV models as an agent or an activity."),
 "recordedOn": ("relatedMatch", "generatedAtTime", "CAO uses the date the information became known, not necessarily when the file was created."),
 "collectedOn": ("closeMatch", "generatedAtTime", ""),
}
ALIGN_OSCAL = {  # key: (oscal element, direction/limit)
 "Requirement": ("catalog: control, statement part", "CAO to OSCAL. OSCAL has no deontic type, duty holder or applicability."),
 "AssessmentCriterion": ("catalog: assessment objective part", "CAO to OSCAL. Close when the criterion is an OSCAL objective."),
 "ControlObjective": ("catalog: control", "CAO to OSCAL."),
 "ControlImplementation": ("system security plan: implemented-requirement", "CAO to OSCAL. OSCAL implementation is per component; CAO adds scope."),
 "ControlCoverage": ("system security plan: implemented-requirement statements; by-component", "Partial. OSCAL has no coverage level."),
 "AssessmentProcedure": ("assessment plan: task, assessment-activity", "CAO to OSCAL."),
 "Assessment": ("assessment results: result", "CAO to OSCAL. A CAO assessment may carry one result per scope and period."),
 "Observation": ("assessment results: observation", "Close. OSCAL observation methods map to collection method."),
 "Evidence": ("assessment results: observation relevant-evidence; back-matter resource", "Partial. OSCAL references evidence, it has no access restriction."),
 "Finding": ("assessment results: finding", "Close. OSCAL finding targets a control or objective and links observations and risks."),
 "EvidenceUse": ("assessment results: finding related-observations", "Partial."),
 "CorrectiveAction": ("plan of action and milestones: poam-item; risk response", "Partial."),
 "RiskAcceptance": ("assessment results or POA&M: risk with a status", "Partial. OSCAL expresses acceptance as a risk status."),
 "IssuedReport": ("assessment results: document", "CAO to OSCAL. Reproducibility needs CAO's information cut-off."),
 "Mapping": ("OSCAL mapping model", "Partial. Direction and relationship types are similar; CAO adds reviewer and differences. Check against the current schema."),
 "ApplicabilityDecision": ("none", "OSCAL has no applicability decision."),
 "ComplianceDetermination": ("none", "OSCAL has findings but no overall determination record."),
}
