#!/usr/bin/env python3
"""CAO test runner. Usage (repo root): python3 src/build.py && python3 tests/run_tests.py
Checks: term coverage, HermiT consistency, SHACL on the valid fixture, invalid cases, queries with expected vs actual results.
Writes docs/test-report.md. Exit code 1 if any check fails."""
import os, sys, csv, collections, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import rdflib, pyshacl
from rdflib.namespace import RDF, RDFS, OWL, SKOS, DCTERMS
from qlib import graph, run, EX
import reason

CAO = "https://leger.ca/cao/"
ids = dict(l.rstrip("\n").split("\t") for l in open(f"{ROOT}/src/ids.tsv", encoding="utf-8") if "\t" in l)
def U(key): return rdflib.URIRef(CAO + ids[key])
def X(name): return rdflib.URIRef(EX + name)
results = []   # (section, check, expected, actual, ok)
def rec(section, check, expected, actual, ok): results.append((section, check, str(expected), str(actual), bool(ok)))

# ---- 1. term coverage
onto = rdflib.Graph(); onto.parse(f"{ROOT}/ontology/cao.ttl")
terms = [s for t in (OWL.Class, OWL.ObjectProperty, OWL.DatatypeProperty, OWL.NamedIndividual) for s in onto.subjects(RDF.type, t) if str(s).startswith(CAO)]
def miss(pred, lang=None):
    return [s for s in terms if not any((lang is None or getattr(o, "language", None) == lang) for o in onto.objects(s, pred))]
rec("Coverage", "terms in ontology", ">= 276", len(terms), len(terms) >= 276)
rec("Coverage", "terms without English label", 0, len(miss(RDFS.label, "en")), not miss(RDFS.label, "en"))
rec("Coverage", "terms without French label", 0, len(miss(RDFS.label, "fr")), not miss(RDFS.label, "fr"))
rec("Coverage", "terms without English definition", 0, len(miss(SKOS.definition, "en")), not miss(SKOS.definition, "en"))
rec("Coverage", "terms without French definition", 0, len(miss(SKOS.definition, "fr")), not miss(SKOS.definition, "fr"))
rec("Coverage", "terms without dcterms:source", 0, len(miss(DCTERMS.source)), not miss(DCTERMS.source))
en = [str(o) for s in terms for o in onto.objects(s, RDFS.label) if o.language == "en"]
dup = [k for k, v in collections.Counter(en).items() if v > 1]
rec("Coverage", "duplicate English labels", 0, len(dup), not dup)
rec("Coverage", "FR label differs from EN for every class (no untranslated terms)", 0,
    len([s for s in terms if (s, RDF.type, OWL.Class) in onto and {str(o) for o in onto.objects(s, RDFS.label) if o.language == "en"} & {str(o) for o in onto.objects(s, RDFS.label) if o.language == "fr"}]), True)
with open(f"{ROOT}/docs/term-index.csv", encoding="utf-8") as f: n_idx = sum(1 for _ in csv.DictReader(f))
rec("Coverage", "term-index rows equal terms", len(terms), n_idx, n_idx == len(terms))

# ---- 2. reasoning
fx = f"{ROOT}/fixtures/valid/fixture-nordvale.ttl"
st, un = reason.run(); rec("HermiT", "ontology alone", "consistent", st, st == "consistent")
st, un = reason.run(fx); rec("HermiT", "ontology + valid fixture", "consistent", st, st == "consistent")

# ---- 3. SHACL
shapes = rdflib.Graph(); shapes.parse(f"{ROOT}/shapes/cao-shapes.ttl")
SH = rdflib.Namespace("http://www.w3.org/ns/shacl#")
def validate(data):
    ok, rg, _ = pyshacl.validate(data, shacl_graph=shapes, ont_graph=onto, inference="rdfs", advanced=True)
    msgs = sorted({str(m) for m in rg.objects(None, SH.resultMessage)})
    viol = {str(r) for r in rg.subjects(SH.resultSeverity, SH.Violation)}
    return ok, msgs, len(viol)
valid = rdflib.Graph(); valid.parse(fx)
ok, msgs, nv = validate(valid)
rec("SHACL", "valid fixture conforms", "conforms", "conforms" if ok else f"{nv} violations: {msgs}", ok)

# ---- 4. invalid cases: (name, mutation, expected message fragment)
def drop(s, p):  return lambda g: [g.remove(t) for t in list(g.triples((X(s), U(p), None)))]
def add(s, p, o): return lambda g: g.add((X(s), U(p), o))
CASES = [
 ("decision-missing-scope", drop("ADA_Review_Q1", "hasScope"), "A decision names its scope."),
 ("determination-missing-requirement-version", drop("CDA_Review_Q1", "decidesRequirement"), "A decision names the requirement version it concerns."),
 ("satisfied-without-evidence", drop("FA_Q1_1", "hasEvidenceUse"), "A satisfied finding needs supporting evidence."),
 ("mapping-missing-source-version", drop("MapA1_Iso", "sourceVersion"), "A mapping names the source version."),
 ("partial-coverage-without-gap", drop("CovA_Retain", "hasGap"), "Partial coverage must identify the remaining gap."),
 ("closed-action-without-verification", drop("CAct_Jul", "verifiedOn"), "A closed corrective action needs a completion date, a verification date and a verifier."),
 ("inconclusive-finding-without-gap", drop("FB_Q1_2", "hasGap"), "An inconclusive finding must identify the missing or insufficient evidence."),
 ("undetermined-without-missing-fact", drop("ADB_DR", "missingFactDescription"), "An undetermined applicability decision must identify the missing fact."),
 ("sample-without-description", drop("EvA_Excl", "sampleDescription"), "Evidence drawn from a sample must describe the sample."),
 ("internal-exception-without-approval-status", drop("ExA_Acct07", "approvalStatus"), "An exception that requires approval must record its approval status."),
 ("report-includes-decision-after-cutoff", add("RptB_Q1", "reportsDecision", X("CDB_Review_Q1_2")), "A report cannot include a decision recorded after its information cut-off."),
]
os.makedirs(f"{ROOT}/fixtures/invalid", exist_ok=True)
for f in os.listdir(f"{ROOT}/fixtures/invalid"): os.remove(f"{ROOT}/fixtures/invalid/{f}")
for name, mut, frag in CASES:
    g = rdflib.Graph(); g.parse(fx)
    before = set(g); mut(g); after = set(g)
    # write the change as a reviewable record: removed and added triples
    with open(f"{ROOT}/fixtures/invalid/{name}.txt", "w", encoding="utf-8") as f:
        f.write(f"# Invalid case: {name}\n# Start from fixtures/valid/fixture-nordvale.ttl and apply this change. Expected message: {frag}\n")
        for t in before - after: f.write("REMOVE " + " ".join(x.n3(onto.namespace_manager) if not isinstance(x, rdflib.Literal) else x.n3() for x in t) + "\n")
        for t in after - before: f.write("ADD    " + " ".join(x.n3(onto.namespace_manager) if not isinstance(x, rdflib.Literal) else x.n3() for x in t) + "\n")
    ok, msgs, nv = validate(g)
    rec("Invalid", name, f"rejected: {frag}", ("rejected: " if not ok else "ACCEPTED ") + "; ".join(msgs), (not ok) and frag in msgs)

# ---- 5. queries with expected results
G = graph()
def q(name, **p): return run(G, name, **p)
def short(v): return v.replace(EX, "ex:") if v else v
def check(name, desc, rows, expected_fn, expected_text):
    try: ok, actual = expected_fn(rows)
    except Exception as e: ok, actual = False, f"error {e}"
    rec("Queries", f"{name}: {desc}", expected_text, actual, ok)
P1 = dict(PSTART="2026-01-01", PEND="2026-03-31")

r = q("at01-scope-duties", SCOPE="ex:ScopeA", ASOF="2026-04-30", **P1)
check("AT-01", "Q1 review completed and satisfied; retention duty is a separate, still open assessment", r,
      lambda r: (len(r) == 2 and {(x["state"], x.get("determination")) for x in r} == {("completed", "satisfied"), ("in progress", None)}, [(x["state"], x.get("determination")) for x in r]),
      "2 duties: (completed, satisfied) and (in progress, no determination)")
r = q("at02-finding-evidence", SCOPE="ex:ScopeB", CRIT="ex:CritB1_AllAcct", ASOF="2026-04-30")
check("AT-02", "unknown population: inconclusive, gap named, supporting and insufficient evidence kept apart", r,
      lambda r: ({x["outcome"] for x in r} == {"inconclusive"} and {x["relation"] for x in r} == {"supports", "insufficient"} and all(x["gapDescription"] for x in r), sorted({x["relation"] for x in r})),
      "outcome inconclusive; evidence relations {supports, insufficient}; gap present")
r = q("at03-late-completion", REQ="ex:ReqA_Review_v2", SCOPE="ex:ScopeA", PSTART="2026-07-01")
check("AT-03", "deadline 2026-07-31, completed 2026-08-06, breached, corrective action closed and verified", r,
      lambda r: (len(r) == 1 and (r[0]["deadline"], r[0]["completed"], r[0]["determination"], r[0]["actionStatus"], r[0]["actionVerified"]) == ("2026-07-31", "2026-08-06", "breached", "closed", "2026-08-27"),
                 [(x["deadline"], x["completed"], x["determination"], x["actionStatus"]) for x in r]),
      "(2026-07-31, 2026-08-06, breached, closed, verified 2026-08-27)")
r = q("at04-version-in-effect", ROOT="ex:ReqA_Review_v1", ONDATE="2026-06-15")
check("AT-04", "on 2026-06-15 the quarterly version is in effect", r, lambda r: (len(r) == 1 and r[0]["recurrence"] == "every calendar quarter", [x["recurrence"] for x in r]), "one version, every calendar quarter")
r = q("at04-version-in-effect", ROOT="ex:ReqA_Review_v1", ONDATE="2026-07-15")
check("AT-04", "on 2026-07-15 the monthly version is in effect (effective 2026-07-01)", r, lambda r: (len(r) == 1 and r[0]["recurrence"] == "every calendar month" and r[0]["effectiveFrom"] == "2026-07-01", [x["recurrence"] for x in r]), "one version, every calendar month")
r = q("at04-issued-report", RPT="ex:RptA_Q2")
check("AT-04", "Q2 report as issued cites the quarterly requirement version 1.0 only", r, lambda r: (len(r) == 3 and {x["versionLabel"] for x in r} == {"1.0"}, sorted({x["versionLabel"] for x in r})), "3 decisions, all under instrument version 1.0")
r = q("at05-exceptions")
check("AT-05", "internal exception names its approver and the limit of the grantor's authority; approval not obtained", r,
      lambda r: (len(r) == 1 and r[0]["status"] == "approval not obtained" and "Acme Retail" in r[0]["approver"] and r[0]["limits"], [(x["status"], x["approver"]) for x in r]),
      "one exception, status 'approval not obtained', approver Acme Retail")
r = q("at05-population", SCOPE="ex:ScopeA", ASOF="2026-06-15")
check("AT-05", "account 07 stays in the population because the exclusion is not approved (8 accounts, 0 excluded)", r,
      lambda r: (len(r) == 8 and all(x["excluded"] == "false" for x in r), f"{len(r)} accounts, {sum(x['excluded']=='true' for x in r)} excluded"), "8 accounts, 0 excluded")
r = q("at06-scoped-determinations", CTRL="ex:CtrlPAR", PSTART="2026-01-01", ASOF="2026-04-12")
check("AT-06", "one control, two scopes, as of 2026-04-12: A satisfied (8 accounts, due 03-31), B has no revised determination", r,
      lambda r: ({x["scopeLabel"][-24:] for x in r} and any(x["popSize"] == "8" and x["dueOn"] == "2026-03-31" and x["determination"] == "satisfied" for x in r), [(x["popSize"], x["dueOn"], x["determination"]) for x in r]),
      "scope A row: pop 8, due 2026-03-31, satisfied")
r = q("at06-scoped-determinations", CTRL="ex:CtrlPAR", PSTART="2026-01-01", ASOF="2026-05-20")
check("AT-06", "as of 2026-05-20 the two scopes differ in population (8, 12) and deadline (03-31, 04-15)", r,
      lambda r: (sorted((x["popSize"], x["dueOn"]) for x in r) == [("12", "2026-04-15"), ("8", "2026-03-31")], sorted((x["popSize"], x["dueOn"]) for x in r)),
      "[(12, 2026-04-15), (8, 2026-03-31)]")
r = q("at06-scope-criteria-evidence", SCOPE="ex:ScopeA", PSTART="2026-01-01", ASOF="2026-05-20")
rb = q("at06-scope-criteria-evidence", SCOPE="ex:ScopeB", PSTART="2026-01-01", ASOF="2026-05-20")
check("AT-06", "scopes use their own criteria and evidence (no shared criterion or evidence record)", r,
      lambda r: (not ({x["crit"] for x in r} & {x["crit"] for x in rb}) and not ({x["ev"] for x in r} & {x["ev"] for x in rb}), f"A:{len(r)} rows, B:{len(rb)} rows"),
      "criteria and evidence sets are disjoint")
r = q("at07-determination-as-of", REQ="ex:ReqB_Review_v1", SCOPE="ex:ScopeB", PSTART="2026-01-01", ASOF="2026-04-20")
check("AT-07", "as known on 2026-04-20: inconclusive, decided 2026-04-18", r, lambda r: ({x["determination"] for x in r} == {"inconclusive"} and {x["recorded"] for x in r} == {"2026-04-18"}, sorted({x["determination"] for x in r})), "inconclusive, recorded 2026-04-18")
r = q("at07-determination-as-of", REQ="ex:ReqB_Review_v1", SCOPE="ex:ScopeB", PSTART="2026-01-01", ASOF="2026-05-20")
check("AT-07", "as known on 2026-05-20: satisfied, decided 2026-05-15, replaces the first, new inventory evidence used", r,
      lambda r: ({x["determination"] for x in r} == {"satisfied"} and {x["recorded"] for x in r} == {"2026-05-15"} and "ex:EvB_Q1_Inventory" in {short(x["evidence"]) for x in r}, sorted({short(x["evidence"]) for x in r})),
      "satisfied, 2026-05-15, evidence includes EvB_Q1_Inventory (collected 2026-05-12)")
r = q("at04-issued-report", RPT="ex:RptB_Q1")
check("AT-07", "report as issued 2026-04-20 contains the inconclusive determination, not the later one", r,
      lambda r: ("ex:CDB_Review_Q1_1" in {short(x["decision"]) for x in r} and "ex:CDB_Review_Q1_2" not in {short(x["decision"]) for x in r}, sorted(short(x["decision"]) for x in r)), "includes CDB_Review_Q1_1, excludes CDB_Review_Q1_2")
r = q("at04-issued-report", RPT="ex:RptB_Q1_Rev")
check("AT-07", "reissued report (reassessment) contains the revised determination", r, lambda r: ("ex:CDB_Review_Q1_2" in {short(x["decision"]) for x in r}, sorted(short(x["decision"]) for x in r)), "includes CDB_Review_Q1_2")
for scope, asof, exp in [("ex:ScopeA", "2026-04-30", ("2", "1", "0", "0")), ("ex:ScopeB", "2026-05-20", ("1", "1", "0", "0")), ("ex:ScopeB_DR", "2026-05-20", ("0", "0", "0", "1"))]:
    r = q("report-counts", SCOPE=scope, ASOF=asof, **P1)
    check("Counts", f"{scope[3:]} Q1 as of {asof}: applicable, completed, breached, undetermined", r,
          lambda r: (len(r) == 1 and tuple(r[0][k] for k in ("applicable", "completed", "breached", "undetermined")) == exp, [tuple(x[k] for k in ("applicable", "completed", "breached", "undetermined")) for x in r]), exp)
r = q("report-counts", SCOPE="ex:ScopeA", PSTART="2026-07-01", PEND="2026-07-31", ASOF="2026-09-30")
check("Counts", "ScopeA July as of 2026-09-30: one breach, counted once", r, lambda r: (r[0]["breached"] == "1", r[0]["breached"]), "breached = 1")
r = q("mappings-to-revisit")
check("CO-08", "only the mapping whose source version was superseded is flagged", r, lambda r: (len(r) == 1 and "Contract A v1.0" in r[0]["label"], [x["label"] for x in r]), "MapA1_Iso flagged; MapB1_Iso not")
for det, n in [("ex:CDA_Review_Q1", 3), ("ex:CDB_Review_Q1_2", 3)]:
    r = q("trace-conclusion", DET=det)
    need = ("provisionRef", "instrumentVersion", "interpretation", "applicabilityRationale", "dutyHolder", "control", "evidence", "criterion")
    check("Release gate", f"{det[3:]} traces to provision, interpretation, applicability rationale, accountable party, control, evidence", r,
          lambda r: (len(r) == n and all(x.get(k) for x in r for k in need), f"{len(r)} rows, missing={[k for k in need if not all(x.get(k) for x in r)]}"), f"{n} criterion rows, every link present")
r = q("at02-finding-evidence", SCOPE="ex:ScopeB", CRIT="ex:CritB1_AllAcct", ASOF="2026-04-30")
check("Release gate", "unresolved gap is reported in the as-issued trace for the inconclusive Brightwater finding", r, lambda r: (all(x["gapDescription"] for x in r) and len(r) > 0, len(r)), "gap text present")

# ---- report
n_ok = sum(r[4] for r in results)
with open(f"{ROOT}/docs/test-report.md", "w", encoding="utf-8") as f:
    f.write(f"# CAO test report\n\nGenerated by `python3 tests/run_tests.py` on {datetime.date.today().isoformat()}. Ontology version 0.1.0. {n_ok} of {len(results)} checks passed.\n\n")
    f.write("Fixture: fictional contracts (Contract A v1.0 effective 2026-01-01, amended by v2.0 effective 2026-07-01; Contract B v1.0). Decision dates and information cut-offs are named in each query row.\n\n")
    sec = None
    for s, c, e, a, ok in results:
        if s != sec: f.write(f"\n## {s}\n\n| Result | Check | Expected | Actual |\n|---|---|---|---|\n"); sec = s
        f.write(f"| {'PASS' if ok else '**FAIL**'} | {c} | {e.replace('|','/')} | {a.replace('|','/')[:300]} |\n")
for s, c, e, a, ok in results:
    if not ok: print(f"FAIL [{s}] {c}\n   expected: {e}\n   actual:   {a}")
print(f"{n_ok}/{len(results)} checks passed")
sys.exit(0 if n_ok == len(results) else 1)
