# -*- coding: utf-8 -*-
"""Acceptance fixture: a FICTIONAL hosting contract (handoff section 5). Test conditions only,
not an interpretation of any real law or contract. Returns Turtle text with symbolic tokens
(cao:Key, @YYYY-MM-DD) that build.py renders."""

def L(t, lang="en"): return '"%s"@%s' % (t.replace('"', '\\"'), lang)
def S(t): return '"%s"' % t.replace('"', '\\"')
def D(d): return "@" + d
def I(n): return '"%d"^^xsd:integer' % n
def B(b): return '"%s"^^xsd:boolean' % ("true" if b else "false")

OUT = []
def R(s, types, label=None, **kw):
    """Emit one resource. kw keys are CAO keys (cao:Key) unless they start with dc_/rdfs_."""
    ty = types if isinstance(types, list) else [types]
    tt = ", ".join(["owl:NamedIndividual"] + [t if ":" in t else "cao:" + t for t in ty])
    lines = [f"{s} a {tt}"]
    if label: lines.append(f"    rdfs:label {L(label)}")
    for k, v in kw.items():
        if k.startswith("dc_"): p = "dcterms:" + k[3:]
        elif k.startswith("rdfs_"): p = "rdfs:" + k[5:]
        else: p = "cao:" + k
        vals = v if isinstance(v, list) else [v]
        lines.append(f"    {p} " + ", ".join(vals))
    OUT.append(" ;\n".join(lines) + " .\n")

def build():
    OUT.clear()
    # ------------------------------------------------------------------ agents, jurisdiction, systems
    for k, lab in [("Nordvale", "Nordvale Hosting Inc. (fictional supplier)"), ("AcmeRetail", "Acme Retail Ltd. (fictional customer A)"),
                   ("BrightwaterBank", "Brightwater Bank Ltd. (fictional customer B)"), ("CorvidMSP", "Corvid Managed Services (fictional managed service provider)")]:
        R("ex:" + k, "Organization", lab)
    for k, lab in [("PatGagnon", "Pat Gagnon, IAM operations lead at Nordvale (fictional)"), ("LucieRoy", "Lucie Roy, internal auditor at Nordvale (fictional)"),
                   ("MarcelTremblay", "Marcel Tremblay, operations manager at Nordvale (fictional)"), ("DanaOkoye", "Dana Okoye, security officer at Acme Retail (fictional)"),
                   ("SamLevesque", "Sam Levesque, compliance manager at Nordvale (fictional)")]:
        R("ex:" + k, "Person", lab)
    R("ex:JurQC", "Jurisdiction", "Québec, Canada")
    R("ex:JurIntl", "Jurisdiction", "International (standards body)")
    R("ex:EnvA", "System", "Hosted environment of Acme Retail (fictional)")
    R("ex:EnvB", "System", "Hosted environment of Brightwater Bank (fictional)")
    R("ex:EnvB_DR", "System", "Disaster-recovery environment requested by Brightwater Bank (fictional)")
    OUT.append("ex:PrivilegedAccount a owl:Class ; rdfs:subClassOf obo:BFO_0000031 ; rdfs:label \"privileged account (fixture class)\"@en .\n")

    # ------------------------------------------------------------------ instruments and versions
    R("ex:ContractA", "Contract", "Hosting services agreement, Nordvale and Acme Retail (fictional)", dc_title=L("Hosting services agreement, Nordvale and Acme Retail"),
      hasParty=["ex:Nordvale", "ex:AcmeRetail"], hasJurisdiction="ex:JurQC")
    R("ex:ContractB", "Contract", "Hosting services agreement, Nordvale and Brightwater Bank (fictional)", dc_title=L("Hosting services agreement, Nordvale and Brightwater Bank"),
      hasParty=["ex:Nordvale", "ex:BrightwaterBank"], hasJurisdiction="ex:JurQC")
    R("ex:Iso27002", "Standard", "ISO/IEC 27002 (external standard, used as mapping target)", dc_title=L("ISO/IEC 27002 Information security controls"),
      issuedBy="ex:IsoBody", hasJurisdiction="ex:JurIntl")
    R("ex:IsoBody", "Organization", "Standards body (stand-in for the issuer of the external standard)")
    R("ex:ContractA_v1", "InstrumentVersion", "Contract A, version 1.0", versionOf="ex:ContractA", versionLabel=S("1.0"), dc_language=S("en"),
      publishedOn=D("2025-12-10"), effectiveFrom=D("2026-01-01"), effectiveTo=D("2026-06-30"))
    R("ex:ContractA_v2", "InstrumentVersion", "Contract A, version 2.0 (Amendment 1)", versionOf="ex:ContractA", versionLabel=S("2.0 (Amendment 1)"), dc_language=S("en"),
      publishedOn=D("2026-05-15"), effectiveFrom=D("2026-07-01"), supersedesVersion="ex:ContractA_v1", amendsVersion="ex:ContractA_v1")
    R("ex:ContractB_v1", "InstrumentVersion", "Contract B, version 1.0", versionOf="ex:ContractB", versionLabel=S("1.0"), dc_language=S("en"),
      publishedOn=D("2025-11-20"), effectiveFrom=D("2026-01-01"))
    R("ex:Iso27002_2022", "InstrumentVersion", "ISO/IEC 27002, 2022 edition", versionOf="ex:Iso27002", versionLabel=S("2022"), dc_language=S("en"),
      publishedOn=D("2022-02-15"), effectiveFrom=D("2022-02-15"))

    # ------------------------------------------------------------------ binding basis
    for k, ver, frm, lab in [("BB_A1", "ex:ContractA_v1", "2026-01-01", "Contract A version 1.0 binds Nordvale"), ("BB_A2", "ex:ContractA_v2", "2026-07-01", "Contract A version 2.0 binds Nordvale"),
                             ("BB_B1", "ex:ContractB_v1", "2026-01-01", "Contract B version 1.0 binds Nordvale")]:
        R("ex:" + k, "BindingBasis", lab, bindsEntity="ex:Nordvale", bindsInstrumentVersion=ver, hasBasisType="cao:BasisContract",
          rationale=S("Nordvale signed the contract as supplier; the duties bind it by agreement."), effectiveFrom=D(frm))

    # ------------------------------------------------------------------ provisions (exact wording in a specific version)
    R("ex:ProvA1_71", "Provision", "Contract A v1.0, clause 7.1", inVersion="ex:ContractA_v1", authoritativeReference=S("Contract A, v1.0, clause 7.1"),
      sourceWording=[L("The Supplier shall review all privileged accounts used to administer the Customer's hosted environment every calendar quarter."),
                     L("Le fournisseur doit examiner tous les comptes privilégiés servant à administrer l'environnement hébergé du client chaque trimestre civil.", "fr")])
    R("ex:ProvA1_72", "Provision", "Contract A v1.0, clause 7.2", inVersion="ex:ContractA_v1", authoritativeReference=S("Contract A, v1.0, clause 7.2"),
      sourceWording=L("The Supplier shall retain the approved review record for one year after approval."))
    R("ex:ProvA1_73", "Provision", "Contract A v1.0, clause 7.3", inVersion="ex:ContractA_v1", authoritativeReference=S("Contract A, v1.0, clause 7.3"),
      sourceWording=L("Any exclusion of an account from the review requires the Customer's approval."))
    R("ex:ProvA2_71", "Provision", "Contract A v2.0, clause 7.1", inVersion="ex:ContractA_v2", authoritativeReference=S("Contract A, v2.0, clause 7.1"),
      sourceWording=L("The Supplier shall review all privileged accounts used to administer the Customer's hosted environment every calendar month."))
    R("ex:ProvB1_71", "Provision", "Contract B v1.0, clause 7.1", inVersion="ex:ContractB_v1", authoritativeReference=S("Contract B, v1.0, clause 7.1"),
      sourceWording=L("The Supplier shall review all privileged accounts used to administer the Customer's hosted environment within fifteen days after the end of each calendar quarter."))
    R("ex:ProvIso_82", "Provision", "ISO/IEC 27002:2022, control 8.2 (privileged access rights)", inVersion="ex:Iso27002_2022", authoritativeReference=S("ISO/IEC 27002:2022, control 8.2"),
      sourceWording=L("[Wording not reproduced; see the standard.]"))

    # ------------------------------------------------------------------ interpretations
    ip = dict(proposedBy="ex:SamLevesque", approvedBy="ex:SamLevesque", recordedOn=D("2026-01-05"))
    R("ex:IntA1_Review", "Interpretation", "Interpretation of Contract A v1.0, 7.1", interpretsProvision="ex:ProvA1_71",
      interpretationText=L("All accounts holding administrative privileges over Acme Retail's hosted environment, service accounts included, are in the population. The review must be completed and approved by the last day of each calendar quarter."), **ip)
    R("ex:IntA1_Retain", "Interpretation", "Interpretation of Contract A v1.0, 7.2", interpretsProvision="ex:ProvA1_72",
      interpretationText=L("The approved review record is kept until the first anniversary of its approval date."), **ip)
    R("ex:IntA1_Excl", "Interpretation", "Interpretation of Contract A v1.0, 7.3", interpretsProvision="ex:ProvA1_73",
      interpretationText=L("An account may leave the population only with the Customer's approval. Nordvale managers cannot approve an exclusion for the Customer."), **ip)
    R("ex:IntA2_Review", "Interpretation", "Interpretation of Contract A v2.0, 7.1", interpretsProvision="ex:ProvA2_71",
      interpretationText=L("Same population as version 1.0. The review must be completed and approved by the last day of each calendar month."), proposedBy="ex:SamLevesque", approvedBy="ex:SamLevesque", recordedOn=D("2026-06-02"))
    R("ex:IntB1_Review", "Interpretation", "Interpretation of Contract B v1.0, 7.1", interpretsProvision="ex:ProvB1_71",
      interpretationText=L("All privileged accounts in Brightwater's environment, including those administered by the managed service provider. The review is due by the fifteenth day after the end of the quarter, that day included."), **ip)

    # ------------------------------------------------------------------ criteria
    crit = {"CritA1_Complete": "A1: review completed by quarter-end", "CritA1_AllAcct": "A1: all privileged accounts reconciled to the inventory and reviewed",
            "CritA1_Approved": "A1: review record approved", "CritA_Retain": "A: approved record retained for one year after approval",
            "CritA_NoExcl": "A: no account excluded without Customer approval", "CritA2_Complete": "A2: review completed by month-end",
            "CritA2_AllAcct": "A2: all privileged accounts reconciled to the inventory and reviewed", "CritA2_Approved": "A2: review record approved",
            "CritB1_Complete": "B1: review completed by the fifteenth day after quarter-end", "CritB1_AllAcct": "B1: all privileged accounts reconciled to the inventory and reviewed",
            "CritB1_Approved": "B1: review record approved"}
    for k, lab in crit.items(): R("ex:" + k, "AssessmentCriterion", lab)

    # ------------------------------------------------------------------ requirements
    def req(k, typ, lab, prov, interp, holder, recipient, action, obj, outcome, crits, frm, to=None, recur=None, sup=None):
        kw = dict(derivedFromProvision=prov, hasInterpretation=interp, hasDutyHolder=holder, hasRecipient=recipient, actionText=S(action), objectText=S(obj),
                  expectedOutcomeText=S(outcome), hasCriterion=["ex:" + c for c in crits], effectiveFrom=D(frm), proposedBy="ex:SamLevesque")
        if to: kw["effectiveTo"] = D(to)
        if recur: kw["hasRecurrence"] = recur
        if sup: kw["supersedesRequirement"] = sup
        R("ex:" + k, typ, lab, **kw)
    objA = "all privileged accounts used to administer the customer's hosted environment"
    req("ReqA_Review_v1", "Obligation", "Review privileged accounts quarterly (Contract A v1.0)", "ex:ProvA1_71", "ex:IntA1_Review", "ex:Nordvale", "ex:AcmeRetail",
        "review", objA, "A completed and approved review record covering every account, each calendar quarter", ["CritA1_Complete", "CritA1_AllAcct", "CritA1_Approved"],
        "2026-01-01", "2026-06-30", "cao:RecurQuarter")
    req("ReqA_Retain_v1", "Obligation", "Retain the approved review record for one year (Contract A v1.0)", "ex:ProvA1_72", "ex:IntA1_Retain", "ex:Nordvale", "ex:AcmeRetail",
        "retain", "the approved review record", "The record is available until one year after its approval", ["CritA_Retain"], "2026-01-01", None, "cao:RecurEvent")
    req("ReqA_Excl_v1", "Prohibition", "Do not exclude accounts without Customer approval (Contract A v1.0)", "ex:ProvA1_73", "ex:IntA1_Excl", "ex:Nordvale", "ex:AcmeRetail",
        "exclude an account from the review", "a privileged account", "Every exclusion has the Customer's approval", ["CritA_NoExcl"], "2026-01-01", None, "cao:RecurEvent")
    req("ReqA_Review_v2", "Obligation", "Review privileged accounts monthly (Contract A v2.0)", "ex:ProvA2_71", "ex:IntA2_Review", "ex:Nordvale", "ex:AcmeRetail",
        "review", objA, "A completed and approved review record covering every account, each calendar month", ["CritA2_Complete", "CritA2_AllAcct", "CritA2_Approved"],
        "2026-07-01", None, "cao:RecurMonth", "ex:ReqA_Review_v1")
    req("ReqB_Review_v1", "Obligation", "Review privileged accounts quarterly within 15 days (Contract B v1.0)", "ex:ProvB1_71", "ex:IntB1_Review", "ex:Nordvale", "ex:BrightwaterBank",
        "review", "all privileged accounts used to administer the customer's hosted environment", "A completed and approved review record covering every account, within fifteen days after each quarter",
        ["CritB1_Complete", "CritB1_AllAcct", "CritB1_Approved"], "2026-01-01", None, "cao:RecurQuarter")

    # ------------------------------------------------------------------ events and deadlines
    R("ex:EvtA_Q1_Completion", "TriggeringEvent", "Completion of the Q1 2026 review for Acme Retail", occurredOn=D("2026-03-19"))
    R("ex:EvtA_Q1_Approval", "TriggeringEvent", "Approval of the Q1 2026 review record for Acme Retail", occurredOn=D("2026-03-20"))
    R("ex:DlA_Q1", "Deadline", "Deadline, Acme Retail review Q1 2026", deadlineRule=S("Last day of the calendar quarter"), dueOn=D("2026-03-31"))
    R("ex:DlA_Q2", "Deadline", "Deadline, Acme Retail review Q2 2026", deadlineRule=S("Last day of the calendar quarter"), dueOn=D("2026-06-30"))
    R("ex:DlA_Jul", "Deadline", "Deadline, Acme Retail review July 2026", deadlineRule=S("Last day of the calendar month"), dueOn=D("2026-07-31"))
    R("ex:DlA_Aug", "Deadline", "Deadline, Acme Retail review August 2026", deadlineRule=S("Last day of the calendar month"), dueOn=D("2026-08-31"))
    R("ex:DlA_Retain", "Deadline", "End of retention, Q1 2026 review record", deadlineRule=S("One year after approval of the review record"), dueOn=D("2027-03-20"),
      startedByEvent="ex:EvtA_Q1_Approval", candidateTrigger=["ex:EvtA_Q1_Completion", "ex:EvtA_Q1_Approval"],
      triggerSelectionBasis=S("Clause 7.2 counts from approval, not from completion of the review."))
    R("ex:DlB_Q1", "Deadline", "Deadline, Brightwater review Q1 2026", deadlineRule=S("Fifteenth day after the end of the calendar quarter"), dueOn=D("2026-04-15"))
    R("ex:ActA_Jul_Review", "Activity", "July 2026 privileged account review for Acme Retail (performed)", occurredOn=D("2026-08-06"))
    R("ex:ActB_Q1_Review", "Activity", "Q1 2026 privileged account review for Brightwater Bank (performed)", occurredOn=D("2026-04-08"))

    # ------------------------------------------------------------------ populations and scopes
    accts = ["ex:AcctA%02d" % i for i in range(1, 9)]
    for i, a in enumerate(accts, 1): R(a, "ex:PrivilegedAccount", "Acme Retail privileged account %02d (fictional)" % i)
    R("ex:PopA", "PopulationDefinition", "Privileged accounts administering Acme Retail's environment", hasMember=accts, populationSize=I(8), recordedOn=D("2026-01-05"))
    R("ex:PopB", "PopulationDefinition", "Privileged accounts administering Brightwater's environment", populationSize=I(12), recordedOn=D("2026-01-05"))
    R("ex:ScopeA", "Scope", "Scope: Contract A, hosted environment of Acme Retail", scopeSubject=["ex:EnvA", "ex:AcmeRetail"], hasPopulation="ex:PopA")
    R("ex:ScopeB", "Scope", "Scope: Contract B, hosted environment of Brightwater Bank", scopeSubject=["ex:EnvB", "ex:BrightwaterBank"], hasPopulation="ex:PopB")
    R("ex:ScopeB_DR", "Scope", "Scope: Contract B, disaster-recovery environment (not yet confirmed)", scopeSubject="ex:EnvB_DR")

    # ------------------------------------------------------------------ facts (valid period kept apart from the date known)
    R("ex:FactA_Contract", "ContractFact", "Contract A in force for Acme Retail", factAbout="ex:ContractA", factText=S("Contract A binds Nordvale for Acme Retail's hosted environment."),
      factValidFrom=D("2026-01-01"), recordedOn=D("2025-12-10"))
    R("ex:FactA_Hosting", "ActivityFact", "Nordvale administers Acme Retail's hosted environment", factAbout="ex:Nordvale", factText=S("Nordvale administers Acme Retail's hosted environment with privileged accounts."),
      factValidFrom=D("2026-01-01"), recordedOn=D("2026-01-05"))
    R("ex:FactB_Contract", "ContractFact", "Contract B in force for Brightwater Bank", factAbout="ex:ContractB", factText=S("Contract B binds Nordvale for Brightwater's hosted environment."),
      factValidFrom=D("2026-01-01"), recordedOn=D("2025-11-20"))
    R("ex:FactB_DR", "ServiceFact", "Brightwater asked for a disaster-recovery environment", factAbout="ex:EnvB_DR", factText=S("Brightwater Bank asked Nordvale to host a disaster-recovery environment."),
      factValidFrom=D("2026-02-01"), recordedOn=D("2026-03-03"))

    # ------------------------------------------------------------------ applicability decisions
    def ad(k, req_, interp, subj, scope, outcome, ps, pe, rec, rationale, facts, **extra):
        kw = dict(decidesRequirement=req_, usesInterpretation=interp, aboutSubject=subj, hasScope=scope, applicabilityOutcome=outcome, relyingOnFact=facts,
                  rationale=S(rationale), periodStart=D(ps), periodEnd=D(pe), recordedOn=D(rec), decidedBy="ex:SamLevesque", proposedBy="ex:SamLevesque", approvedBy="ex:SamLevesque")
        kw.update(extra); R("ex:" + k, "ApplicabilityDecision", None, **kw)
    ad("ADA_Review_Q1", "ex:ReqA_Review_v1", "ex:IntA1_Review", "ex:EnvA", "ex:ScopeA", "cao:OutcomeApplicable", "2026-01-01", "2026-03-31", "2026-01-05",
       "Contract A is in force and Nordvale administers the environment with privileged accounts.", ["ex:FactA_Contract", "ex:FactA_Hosting"])
    ad("ADA_Retain_Q1", "ex:ReqA_Retain_v1", "ex:IntA1_Retain", "ex:EnvA", "ex:ScopeA", "cao:OutcomeApplicable", "2026-03-20", "2027-03-20", "2026-03-21",
       "An approved review record exists (approved 2026-03-20), which starts the retention period.", ["ex:FactA_Contract"])
    ad("ADA_Review_Q2", "ex:ReqA_Review_v1", "ex:IntA1_Review", "ex:EnvA", "ex:ScopeA", "cao:OutcomeApplicable", "2026-04-01", "2026-06-30", "2026-04-02",
       "Version 1.0 of Contract A is in effect for the whole quarter; the amendment takes effect on 2026-07-01.", ["ex:FactA_Contract", "ex:FactA_Hosting"])
    ad("ADA_Excl_Q2", "ex:ReqA_Excl_v1", "ex:IntA1_Excl", "ex:EnvA", "ex:ScopeA", "cao:OutcomeApplicable", "2026-04-01", "2026-06-30", "2026-04-02",
       "Clause 7.3 is in effect and governs any exclusion proposed during the quarter.", ["ex:FactA_Contract"])
    ad("ADA_Review_Jul", "ex:ReqA_Review_v2", "ex:IntA2_Review", "ex:EnvA", "ex:ScopeA", "cao:OutcomeApplicable", "2026-07-01", "2026-07-31", "2026-07-02",
       "Amendment 1 makes the review monthly from 2026-07-01.", ["ex:FactA_Contract", "ex:FactA_Hosting"])
    ad("ADA_Review_Aug", "ex:ReqA_Review_v2", "ex:IntA2_Review", "ex:EnvA", "ex:ScopeA", "cao:OutcomeApplicable", "2026-08-01", "2026-08-31", "2026-08-01",
       "Amendment 1 is in effect.", ["ex:FactA_Contract", "ex:FactA_Hosting"])
    ad("ADB_Review_Q1", "ex:ReqB_Review_v1", "ex:IntB1_Review", "ex:EnvB", "ex:ScopeB", "cao:OutcomeApplicable", "2026-01-01", "2026-03-31", "2026-01-05",
       "Contract B is in force and covers the hosted environment.", ["ex:FactB_Contract"])
    ad("ADB_DR", "ex:ReqB_Review_v1", "ex:IntB1_Review", "ex:EnvB_DR", "ex:ScopeB_DR", "cao:OutcomeUndetermined", "2026-03-01", "2026-03-31", "2026-03-03",
       "Applicability to the disaster-recovery environment cannot be decided yet.", ["ex:FactB_DR"],
       missingFactDescription=S("Whether the disaster-recovery environment is administered with privileged accounts that Contract B covers has not been confirmed."))

    # ------------------------------------------------------------------ control objective, implementations, coverage
    R("ex:ObjPAR", "ControlObjective", "Objective: privileged accounts are reviewed periodically and the review is approved")
    R("ex:CtrlPAR", "ControlImplementation", "Nordvale privileged account review procedure (shared by Contract A and Contract B)", implementsObjective="ex:ObjPAR", ownedBy="ex:PatGagnon",
      hasScope=["ex:ScopeA", "ex:ScopeB"])
    R("ex:CtrlArchive", "ControlImplementation", "Nordvale evidence archive (retention set to 6 months)", implementsObjective="ex:ObjPAR", ownedBy="ex:PatGagnon", hasScope="ex:ScopeA")
    R("ex:CtrlVault", "ControlImplementation", "Quarterly export of review records to a long-term vault (compensating)", implementsObjective="ex:ObjPAR", ownedBy="ex:PatGagnon", hasScope="ex:ScopeA")
    R("ex:GapRetain", "CoverageGap", "Archive keeps records for 6 months, the contract asks for 12", gapDescription=S("The archive deletes records after 6 months; clause 7.2 requires 12 months from approval."))
    for k, c, lvl, impl, extra in [("CovA1_Complete", "CritA1_Complete", "CoverageFull", "CtrlPAR", {}), ("CovA1_AllAcct", "CritA1_AllAcct", "CoverageFull", "CtrlPAR", {}),
                                   ("CovA1_Approved", "CritA1_Approved", "CoverageFull", "CtrlPAR", {}), ("CovB1_AllAcct", "CritB1_AllAcct", "CoverageFull", "CtrlPAR", {}), ("CovB1_Complete", "CritB1_Complete", "CoverageFull", "CtrlPAR", {}), ("CovB1_Approved", "CritB1_Approved", "CoverageFull", "CtrlPAR", {}),
                                   ("CovA_Retain", "CritA_Retain", "CoveragePartial", "CtrlArchive", dict(hasGap="ex:GapRetain", compensatingImplementation="ex:CtrlVault"))]:
        R("ex:" + k, "ControlCoverage", "Coverage of " + crit[c], coversCriterion="ex:" + c, coverageLevel="cao:" + lvl, coverageByImplementation="ex:" + impl,
          hasScope="ex:ScopeB" if k.startswith("CovB") else "ex:ScopeA", **extra)

    # ------------------------------------------------------------------ accountability
    def acc(k, agent, role, scope, frm, lab, **x):
        R("ex:" + k, "AccountabilityAssignment", lab, assignedAgent=agent, hasRoleType="cao:" + role, hasScope=scope, effectiveFrom=D(frm), **x)
    acc("AsgA_Holder", "ex:Nordvale", "RoleDutyHolder", "ex:ScopeA", "2026-01-01", "Nordvale is duty holder for Contract A")
    acc("AsgA_Owner", "ex:PatGagnon", "RoleControlOwner", "ex:ScopeA", "2026-01-01", "Pat Gagnon owns the review control for Contract A")
    acc("AsgA_Assessor", "ex:LucieRoy", "RoleAssessor", "ex:ScopeA", "2026-01-01", "Lucie Roy assesses Contract A duties")
    acc("AsgB_Holder", "ex:Nordvale", "RoleDutyHolder", "ex:ScopeB", "2026-01-01", "Nordvale is duty holder for Contract B")
    acc("AsgB_Owner", "ex:PatGagnon", "RoleControlOwner", "ex:ScopeB", "2026-01-01", "Pat Gagnon owns the review control for Contract B")
    acc("AsgB_Assessor", "ex:LucieRoy", "RoleAssessor", "ex:ScopeB", "2026-01-01", "Lucie Roy assesses Contract B duties")
    acc("AsgB_Provider", "ex:CorvidMSP", "RoleEvidenceProvider", "ex:ScopeB", "2026-01-01", "Corvid supplies the account list for Contract B",
        isThirdParty=B(True), responsibilityNote=S("Corvid extracts the list of privileged accounts from the customer's platform; Nordvale remains accountable for completeness."))
    acc("AsgB_Shared", "ex:CorvidMSP", "RoleOperator", "ex:ScopeB", "2026-01-01", "Corvid shares operation of the Brightwater environment with Nordvale",
        isThirdParty=B(True), delegatedFrom="ex:AsgB_Holder", responsibilityNote=S("Shared operation: Corvid administers the database tier."))
    OUT.append("ex:ReqA_Review_v1 cao:hasAssignment ex:AsgA_Holder, ex:AsgA_Owner, ex:AsgA_Assessor .\nex:ReqB_Review_v1 cao:hasAssignment ex:AsgB_Holder, ex:AsgB_Owner, ex:AsgB_Assessor, ex:AsgB_Provider, ex:AsgB_Shared .\n")

    # ------------------------------------------------------------------ procedures
    R("ex:ProcPAR", "AssessmentProcedure", "Procedure: reconcile the population to the inventory, inspect the signed review record, compare dates with the deadline")

    # ------------------------------------------------------------------ evidence
    def ev(k, lab, origin, about, method, coll, cf, ct, basis, restr, **x):
        R("ex:" + k, "Evidence", lab, evidenceOrigin=origin, evidenceAbout=about, collectionMethod="cao:" + method, collectedOn=D(coll), coveredFrom=D(cf), coveredTo=D(ct),
          populationBasis="cao:" + basis, accessRestriction="cao:" + restr, **x)
    ev("EvA_Q1_Recon", "Q1 reconciliation of the account list to the inventory (Acme Retail)", "ex:PatGagnon", "ex:EnvA", "MethodSystemExport", "2026-03-18", "2026-01-01", "2026-03-31", "PopFull", "AccessConfidential")
    ev("EvA_Q1_Record", "Signed Q1 review record (Acme Retail)", "ex:PatGagnon", "ex:EnvA", "MethodExamine", "2026-03-20", "2026-01-01", "2026-03-31", "PopFull", "AccessConfidential")
    ev("EvA_Q2_Recon", "Q2 reconciliation of the account list to the inventory (Acme Retail)", "ex:PatGagnon", "ex:EnvA", "MethodSystemExport", "2026-06-22", "2026-04-01", "2026-06-30", "PopFull", "AccessConfidential")
    ev("EvA_Q2_Record", "Signed Q2 review record (Acme Retail)", "ex:PatGagnon", "ex:EnvA", "MethodExamine", "2026-06-24", "2026-04-01", "2026-06-30", "PopFull", "AccessConfidential")
    ev("EvA_Jul_Recon", "July reconciliation of the account list to the inventory (Acme Retail)", "ex:PatGagnon", "ex:EnvA", "MethodSystemExport", "2026-08-05", "2026-07-01", "2026-07-31", "PopFull", "AccessConfidential")
    ev("EvA_Jul_Record", "Signed July review record (Acme Retail), dated after month-end", "ex:PatGagnon", "ex:ActA_Jul_Review", "MethodExamine", "2026-08-06", "2026-07-01", "2026-07-31", "PopFull", "AccessConfidential")
    ev("EvA_Excl", "Exception form for account 07 (Acme Retail)", "ex:MarcelTremblay", "ex:AcctA07", "MethodExamine", "2026-05-02", "2026-05-02", "2026-06-30", "PopSample", "AccessConfidential",
       sampleDescription=S("Single account named in the exception."))
    ev("EvB_Q1_Record", "Signed Q1 review record (Brightwater Bank)", "ex:PatGagnon", "ex:ActB_Q1_Review", "MethodExamine", "2026-04-08", "2026-01-01", "2026-03-31", "PopUnknown", "AccessConfidential")
    ev("EvB_Q1_List", "Privileged account list extracted by the managed service provider (Brightwater Bank)", "ex:CorvidMSP", "ex:EnvB", "MethodSystemExport", "2026-04-07", "2026-01-01", "2026-03-31", "PopUnknown", "AccessConfidential")
    ev("EvB_Q1_Inventory", "Platform inventory export reconciling the 12 accounts (Brightwater Bank)", "ex:BrightwaterBank", "ex:EnvB", "MethodSystemExport", "2026-05-12", "2026-01-01", "2026-03-31", "PopFull", "AccessRestricted",
       controlledReference=S("vault://evidence/brightwater/2026-05-12/inventory-export (access by request to the Brightwater security officer)"))
    ev("EvB_Q1_Approval", "Approval of the Q1 review record (Brightwater Bank)", "ex:DanaOkoye", "ex:EnvB", "MethodExamine", "2026-04-09", "2026-01-01", "2026-03-31", "PopFull", "AccessConfidential")

    # ------------------------------------------------------------------ evidence uses, gaps, findings, assessments
    def use(k, evid, crit_, rel, expl): R("ex:" + k, "EvidenceUse", None, usesEvidence="ex:" + evid, useForCriterion="ex:" + crit_, evidenceRelation="cao:" + rel, explanation=S(expl))
    def finding(k, crit_, outcome, rationale, scope, ps, pe, uses, rec, gap=None):
        kw = dict(findingCriterion="ex:" + crit_, findingOutcome="cao:" + outcome, rationale=S(rationale), hasScope="ex:" + scope, periodStart=D(ps), periodEnd=D(pe),
                  hasEvidenceUse=["ex:" + u for u in uses], recordedOn=D(rec), proposedBy="ex:LucieRoy")
        if gap: kw["hasGap"] = "ex:" + gap
        R("ex:" + k, "Finding", None, **kw)
    def asm(k, reqk, scope, ps, pe, state, rec, findings, deadline, **x):
        kw = dict(assessesRequirement="ex:" + reqk, assessedBy="ex:LucieRoy", usesProcedure="ex:ProcPAR", hasScope="ex:" + scope, periodStart=D(ps), periodEnd=D(pe),
                  workflowState="cao:" + state, recordedOn=D(rec), hasFinding=["ex:" + f for f in findings], hasDeadline="ex:" + deadline, proposedBy="ex:LucieRoy")
        kw.update(x)
        if not findings: kw.pop("hasFinding")
        R("ex:" + k, "Assessment", None, **kw)
    def det(k, reqk, interp, subj, scope, outcome, ps, pe, rec, rationale, asmk, findings, **x):
        kw = dict(decidesRequirement="ex:" + reqk, usesInterpretation="ex:" + interp, aboutSubject="ex:" + subj, hasScope="ex:" + scope, determinationOutcome="cao:" + outcome,
                  rationale=S(rationale), periodStart=D(ps), periodEnd=D(pe), recordedOn=D(rec), decidedBy="ex:LucieRoy", proposedBy="ex:LucieRoy", approvedBy="ex:SamLevesque",
                  basedOnAssessment="ex:" + asmk, basedOnFinding=["ex:" + f for f in findings])
        kw.update(x); R("ex:" + k, "ComplianceDetermination", None, **kw)

    # AT-01 Acme Q1: complete review -> satisfied
    use("UA_Q1_1", "EvA_Q1_Record", "CritA1_Complete", "EvSupports", "Signed record dated 2026-03-20, before the deadline of 2026-03-31.")
    use("UA_Q1_2", "EvA_Q1_Recon", "CritA1_AllAcct", "EvSupports", "The account list was reconciled to the inventory and all eight accounts were reviewed.")
    use("UA_Q1_3", "EvA_Q1_Record", "CritA1_Approved", "EvSupports", "The review record carries the approval signature.")
    finding("FA_Q1_1", "CritA1_Complete", "DetSatisfied", "Completed on 2026-03-19, before quarter-end.", "ScopeA", "2026-01-01", "2026-03-31", ["UA_Q1_1"], "2026-04-10")
    finding("FA_Q1_2", "CritA1_AllAcct", "DetSatisfied", "Population reconciled to the inventory; every account reviewed.", "ScopeA", "2026-01-01", "2026-03-31", ["UA_Q1_2"], "2026-04-10")
    finding("FA_Q1_3", "CritA1_Approved", "DetSatisfied", "Record approved on 2026-03-20.", "ScopeA", "2026-01-01", "2026-03-31", ["UA_Q1_3"], "2026-04-10")
    asm("AsmA_Q1", "ReqA_Review_v1", "ScopeA", "2026-01-01", "2026-03-31", "StateCompleted", "2026-04-10", ["FA_Q1_1", "FA_Q1_2", "FA_Q1_3"], "DlA_Q1")
    det("CDA_Review_Q1", "ReqA_Review_v1", "IntA1_Review", "EnvA", "ScopeA", "DetSatisfied", "2026-01-01", "2026-03-31", "2026-04-10",
        "All three criteria are satisfied on dated evidence of operation.", "AsmA_Q1", ["FA_Q1_1", "FA_Q1_2", "FA_Q1_3"])
    # retention duty: independent period, assessment in progress, no determination
    asm("AsmA_Retain", "ReqA_Retain_v1", "ScopeA", "2026-03-20", "2027-03-20", "StateInProgress", "2026-04-15", [], "DlA_Retain")
    # AT-04 Acme Q2 (quarterly version) and AT-05 exception
    use("UA_Q2_1", "EvA_Q2_Record", "CritA1_Complete", "EvSupports", "Signed record dated 2026-06-24, before the deadline of 2026-06-30.")
    use("UA_Q2_2", "EvA_Q2_Recon", "CritA1_AllAcct", "EvSupports", "All eight accounts, including account 07, were reconciled and reviewed. The proposed exclusion of account 07 had no Customer approval and was not applied.")
    use("UA_Q2_3", "EvA_Q2_Record", "CritA1_Approved", "EvSupports", "The review record carries the approval signature.")
    finding("FA_Q2_1", "CritA1_Complete", "DetSatisfied", "Completed before quarter-end.", "ScopeA", "2026-04-01", "2026-06-30", ["UA_Q2_1"], "2026-07-08")
    finding("FA_Q2_2", "CritA1_AllAcct", "DetSatisfied", "Population reconciled; account 07 stayed in the population.", "ScopeA", "2026-04-01", "2026-06-30", ["UA_Q2_2"], "2026-07-08")
    finding("FA_Q2_3", "CritA1_Approved", "DetSatisfied", "Record approved.", "ScopeA", "2026-04-01", "2026-06-30", ["UA_Q2_3"], "2026-07-08")
    asm("AsmA_Q2", "ReqA_Review_v1", "ScopeA", "2026-04-01", "2026-06-30", "StateCompleted", "2026-07-08", ["FA_Q2_1", "FA_Q2_2", "FA_Q2_3"], "DlA_Q2")
    det("CDA_Review_Q2", "ReqA_Review_v1", "IntA1_Review", "EnvA", "ScopeA", "DetSatisfied", "2026-04-01", "2026-06-30", "2026-07-08",
        "All criteria satisfied under version 1.0 (quarterly).", "AsmA_Q2", ["FA_Q2_1", "FA_Q2_2", "FA_Q2_3"])
    R("ex:ExA_Acct07", "InternalException", "Internal exception excluding account 07 from the Q2 review", exceptionFor="ex:ReqA_Excl_v1", grantedBy="ex:MarcelTremblay",
      requiresApprovalFrom="ex:AcmeRetail", approvalStatus="cao:ApprovalNotObtained", affectsMember="ex:AcctA07", hasScope="ex:ScopeA", effectiveFrom=D("2026-05-02"), effectiveTo=D("2026-06-30"),
      limitsOfAuthority=S("A Nordvale operations manager may propose an exclusion. Clause 7.3 reserves approval to the Customer, so the exclusion has no effect without it."),
      exceptionConditions=S("Account 07 is a service account that the manager considered inactive."), proposedBy="ex:MarcelTremblay")
    # AT-03 Acme July (monthly): late completion -> breached, corrective action closed
    use("UA_Jul_1", "EvA_Jul_Record", "CritA2_Complete", "EvContradicts", "The signed record is dated 2026-08-06, six days after the deadline of 2026-07-31.")
    use("UA_Jul_2", "EvA_Jul_Recon", "CritA2_AllAcct", "EvSupports", "The account list was reconciled to the inventory.")
    finding("FA_Jul_1", "CritA2_Complete", "DetBreached", "The review was completed on 2026-08-06, after the deadline of 2026-07-31.", "ScopeA", "2026-07-01", "2026-07-31", ["UA_Jul_1"], "2026-08-07")
    finding("FA_Jul_2", "CritA2_AllAcct", "DetSatisfied", "Population reconciled; every account reviewed.", "ScopeA", "2026-07-01", "2026-07-31", ["UA_Jul_2"], "2026-08-07")
    asm("AsmA_Jul", "ReqA_Review_v2", "ScopeA", "2026-07-01", "2026-07-31", "StateCompleted", "2026-08-07", ["FA_Jul_1", "FA_Jul_2"], "DlA_Jul")
    det("CDA_Review_Jul", "ReqA_Review_v2", "IntA2_Review", "EnvA", "ScopeA", "DetBreached", "2026-07-01", "2026-07-31", "2026-08-07",
        "Deadline missed by six days; the review was later completed.", "AsmA_Jul", ["FA_Jul_1", "FA_Jul_2"])
    R("ex:CAct_Jul", "CorrectiveAction", "Corrective action: schedule monthly reviews earlier in the month", addressesFinding="ex:FA_Jul_1", ownedBy="ex:PatGagnon", dueOn=D("2026-09-15"),
      actionStatus="cao:ActionClosed", completedOn=D("2026-08-20"), verifiedOn=D("2026-08-27"), verifiedBy="ex:LucieRoy", proposedBy="ex:PatGagnon")
    asm("AsmA_Aug", "ReqA_Review_v2", "ScopeA", "2026-08-01", "2026-08-31", "StatePlanned", "2026-08-01", [], "DlA_Aug")
    # AT-02/06/07 Brightwater Q1
    use("UB_Q1_1", "EvB_Q1_Record", "CritB1_Complete", "EvSupports", "Signed record dated 2026-04-08, before the deadline of 2026-04-15.")
    use("UB_Q1_2a", "EvB_Q1_Record", "CritB1_AllAcct", "EvSupports", "A signed review exists, so a review took place.")
    use("UB_Q1_2b", "EvB_Q1_List", "CritB1_AllAcct", "EvInsufficient", "The list comes from the managed service provider and nothing shows that it is complete.")
    use("UB_Q1_3", "EvB_Q1_Approval", "CritB1_Approved", "EvSupports", "Approval recorded by the customer on 2026-04-09.")
    R("ex:GapB_Pop", "EvidenceGap", "Missing evidence that the privileged account list is complete", gapDescription=S("No inventory or platform export reconciles the list of privileged accounts to the environment, so completeness cannot be established."))
    finding("FB_Q1_1", "CritB1_Complete", "DetSatisfied", "Review completed on 2026-04-08, within fifteen days of quarter-end.", "ScopeB", "2026-01-01", "2026-03-31", ["UB_Q1_1"], "2026-04-18")
    finding("FB_Q1_2", "CritB1_AllAcct", "DetInconclusive", "A signed review exists, but completeness of the account list cannot be established.", "ScopeB", "2026-01-01", "2026-03-31", ["UB_Q1_2a", "UB_Q1_2b"], "2026-04-18", gap="GapB_Pop")
    finding("FB_Q1_3", "CritB1_Approved", "DetSatisfied", "Approved by the customer.", "ScopeB", "2026-01-01", "2026-03-31", ["UB_Q1_3"], "2026-04-18")
    asm("AsmB_Q1", "ReqB_Review_v1", "ScopeB", "2026-01-01", "2026-03-31", "StateCompleted", "2026-04-18", ["FB_Q1_1", "FB_Q1_2", "FB_Q1_3"], "DlB_Q1")
    det("CDB_Review_Q1_1", "ReqB_Review_v1", "IntB1_Review", "EnvB", "ScopeB", "DetInconclusive", "2026-01-01", "2026-03-31", "2026-04-18",
        "The all-accounts criterion is inconclusive because completeness of the account list is not evidenced.", "AsmB_Q1", ["FB_Q1_1", "FB_Q1_2", "FB_Q1_3"])
    R("ex:CAct_B", "CorrectiveAction", "Corrective action: obtain an inventory reconciliation for Brightwater", addressesFinding="ex:FB_Q1_2", ownedBy="ex:PatGagnon", dueOn=D("2026-05-15"),
      actionStatus="cao:ActionClosed", completedOn=D("2026-05-12"), verifiedOn=D("2026-05-14"), verifiedBy="ex:LucieRoy", proposedBy="ex:PatGagnon")
    use("UB_R_1", "EvB_Q1_Record", "CritB1_Complete", "EvSupports", "Signed record dated 2026-04-08, before the deadline of 2026-04-15.")
    use("UB_R_2", "EvB_Q1_Inventory", "CritB1_AllAcct", "EvSupports", "The platform inventory export lists 12 accounts and matches the reviewed list.")
    use("UB_R_3", "EvB_Q1_Approval", "CritB1_Approved", "EvSupports", "Approval recorded by the customer on 2026-04-09.")
    finding("FB_R_1", "CritB1_Complete", "DetSatisfied", "Review completed on 2026-04-08.", "ScopeB", "2026-01-01", "2026-03-31", ["UB_R_1"], "2026-05-15")
    finding("FB_R_2", "CritB1_AllAcct", "DetSatisfied", "The inventory export received on 2026-05-12 establishes completeness.", "ScopeB", "2026-01-01", "2026-03-31", ["UB_R_2"], "2026-05-15")
    finding("FB_R_3", "CritB1_Approved", "DetSatisfied", "Approved by the customer.", "ScopeB", "2026-01-01", "2026-03-31", ["UB_R_3"], "2026-05-15")
    asm("AsmB_Q1_R", "ReqB_Review_v1", "ScopeB", "2026-01-01", "2026-03-31", "StateCompleted", "2026-05-15", ["FB_R_1", "FB_R_2", "FB_R_3"], "DlB_Q1", supersedes="ex:AsmB_Q1")
    det("CDB_Review_Q1_2", "ReqB_Review_v1", "IntB1_Review", "EnvB", "ScopeB", "DetSatisfied", "2026-01-01", "2026-03-31", "2026-05-15",
        "Reassessment after the inventory export arrived on 2026-05-12; all criteria satisfied.", "AsmB_Q1_R", ["FB_R_1", "FB_R_2", "FB_R_3"], supersedes="ex:CDB_Review_Q1_1")

    # ------------------------------------------------------------------ issued reports
    R("ex:RptA_Q1", "IssuedReport", "Report, Acme Retail Q1 2026", issuedOn=D("2026-04-12"), informationCutoff=D("2026-04-12"), reportsDecision=["ex:ADA_Review_Q1", "ex:CDA_Review_Q1"], approvedBy="ex:SamLevesque")
    R("ex:RptA_Q2", "IssuedReport", "Report, Acme Retail Q2 2026", issuedOn=D("2026-07-10"), informationCutoff=D("2026-07-10"), reportsDecision=["ex:ADA_Review_Q2", "ex:ADA_Excl_Q2", "ex:CDA_Review_Q2"], approvedBy="ex:SamLevesque")
    R("ex:RptA_Jul", "IssuedReport", "Report, Acme Retail July 2026", issuedOn=D("2026-08-10"), informationCutoff=D("2026-08-10"), reportsDecision=["ex:ADA_Review_Jul", "ex:CDA_Review_Jul"], approvedBy="ex:SamLevesque")
    R("ex:RptB_Q1", "IssuedReport", "Report, Brightwater Bank Q1 2026 (as issued)", issuedOn=D("2026-04-20"), informationCutoff=D("2026-04-20"), reportsDecision=["ex:ADB_Review_Q1", "ex:CDB_Review_Q1_1", "ex:ADB_DR"], approvedBy="ex:SamLevesque")
    R("ex:RptB_Q1_Rev", "IssuedReport", "Report, Brightwater Bank Q1 2026 (reassessment)", issuedOn=D("2026-05-18"), informationCutoff=D("2026-05-18"), reportsDecision=["ex:ADB_Review_Q1", "ex:CDB_Review_Q1_2"], approvedBy="ex:SamLevesque")

    # ------------------------------------------------------------------ crosswalks (CO-08)
    def mp(k, frm, to, sv, tv, rel, lab):
        R("ex:" + k, "Mapping", lab, mapsFrom=frm, mapsTo=to, sourceVersion=sv, targetVersion=tv, mappingRelation="cao:" + rel, mappingDirection="cao:DirSourceToTarget",
          rationale=S("Both ask for periodic review of privileged access."), reviewedBy="ex:SamLevesque", proposedBy="ex:SamLevesque", recordedOn=D("2026-01-10"),
          hasMappingDifference=["ex:" + k + "_D1", "ex:" + k + "_D2"])
        R("ex:" + k + "_D1", "MappingDifference", None, differenceDimension="cao:DimPopulation", differenceNote=S("The contract covers only accounts administering the customer's hosted environment; the standard covers all privileged access rights."))
        R("ex:" + k + "_D2", "MappingDifference", None, differenceDimension="cao:DimTiming", differenceNote=S("The contract fixes a calendar-quarter frequency; the standard leaves frequency to the organisation."))
    mp("MapA1_Iso", "ex:ProvA1_71", "ex:ProvIso_82", "ex:ContractA_v1", "ex:Iso27002_2022", "MapSubset", "Mapping: Contract A v1.0, 7.1, to ISO/IEC 27002:2022, 8.2")
    mp("MapB1_Iso", "ex:ProvB1_71", "ex:ProvIso_82", "ex:ContractB_v1", "ex:Iso27002_2022", "MapSubset", "Mapping: Contract B v1.0, 7.1, to ISO/IEC 27002:2022, 8.2")

    hdr = """@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix obo: <http://purl.obolibrary.org/obo/> .
@prefix cao: <https://leger.ca/cao/> .
@prefix ex: <https://leger.ca/cao/fixture/> .

# Fictional acceptance fixture (handoff section 5). Test conditions only: not an interpretation of any real law or contract.
<https://leger.ca/cao/fixture> a owl:Ontology ; owl:imports <https://leger.ca/cao/> ;
    rdfs:comment "Fictional fixture for AT-01 to AT-07. No real organisation, contract or person."@en .

"""
    return hdr + "\n".join(OUT)
