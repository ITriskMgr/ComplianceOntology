#!/usr/bin/env python3
"""Build CAO (Compliance Assurance Ontology) from src/terms.py and src/templates/.
Run from the repository root:  python3 src/build.py
Writes ontology/cao.ttl, ontology/cao.owl, shapes/cao-shapes.ttl, fixtures/**, queries/*.rq,
docs/term-index.csv and docs/alignments.md.  src/ids.tsv freezes opaque identifiers: never renumber it."""
import os, re, sys, csv, glob
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import terms as T

VERSION = "0.1.0"
BASE = "https://leger.ca/cao/"          # PROVISIONAL base IRI
OBO = "http://purl.obolibrary.org/obo/"
BFO = {"GDC": "BFO_0000031", "PROC": "BFO_0000015", "ROLE": "BFO_0000023", "IC": "BFO_0000004",
       "MAT": "BFO_0000040", "ENT": "BFO_0000001"}
XSD = {"xsd:string", "xsd:date", "xsd:integer", "xsd:boolean"}
HANDOFF = "CRGO compliance ontology implementation handoff, 2026-11-26"

def split(lines, n): return [[x.strip() for x in l.split("|")] for l in lines if len(l.split("|")) == n]
CLASSES = split(T.CLASSES, 7); PROPS = split(T.PROPS, 9); INDS = split(T.IND, 7)

# ---- frozen identifiers
idf = os.path.join(HERE, "ids.tsv")
ids = {}
if os.path.exists(idf):
    for l in open(idf, encoding="utf-8"):
        if l.strip(): k, v = l.rstrip("\n").split("\t"); ids[k] = v
allkeys = [r[0] for r in CLASSES + PROPS + INDS]
assert len(allkeys) == len(set(allkeys)), "duplicate key"
n = max([int(v.split("_")[1]) for v in ids.values()] + [0])
for k in allkeys:
    if k not in ids: n += 1; ids[k] = "CAO_%07d" % n
with open(idf, "w", encoding="utf-8") as f:
    for k in allkeys: f.write(f"{k}\t{ids[k]}\n")
for k in list(ids):
    if k not in allkeys: raise SystemExit(f"key {k} removed from tables but frozen in ids.tsv: deprecate it instead")

def iri(k):
    if k in BFO: return "obo:" + BFO[k]
    if k in ids: return "cao:" + ids[k]
    raise KeyError(k)
def q(s): return s.replace("\\", "\\\\").replace('"', '\\"')
def conf(k): return "high" if k in T.HIGH else "low" if k in T.LOW else "medium"
kind = {}
for r in CLASSES: kind[r[0]] = "class"
for r in PROPS: kind[r[0]] = "objectProperty" if r[3] == "O" else "dataProperty"
for r in INDS: kind[r[0]] = "individual"

PREFIX = """@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix obo: <http://purl.obolibrary.org/obo/> .
@prefix cao: <https://leger.ca/cao/> .
"""
ANNOT = ["governanceStatus", "confidence", "termProposedBy", "introducedIn", "requirementRef", "oscalAlignment", "alignmentNote"]

def term_block(k, en, fr, den, dfr, cos):
    L = [f'    rdfs:label "{q(en)}"@en, "{q(fr)}"@fr',
         f'    skos:definition "{q(den)}"@en, "{q(dfr)}"@fr']
    srcs = []
    for c in cos.split(";"):
        srcs.append(f'"{q(HANDOFF)}, {c if c != "INT" else "section 4 (integration with CRGO)"}"')
    if k in T.ALIGN_PROV or k in T.ALIGN_OSCAL: pass
    if k in T.ALIGN_PROV: srcs.append("<https://www.w3.org/TR/prov-o/>")
    if k in T.ALIGN_OSCAL: srcs.append("<https://pages.nist.gov/OSCAL/documentation/schema/assessment-results-layer/assessment-results/>")
    L.append("    dcterms:source " + ", ".join(srcs))
    L.append('    cao:governanceStatus "proposed"')
    L.append(f'    cao:confidence "{conf(k)}"')
    L.append('    cao:termProposedBy "Claude (AI-assisted draft)"')
    L.append(f'    cao:introducedIn "{VERSION}"')
    L.append("    cao:requirementRef " + ", ".join(f'"{c}"' for c in cos.split(";")))
    if k in T.ALIGN_PROV:
        rel, loc, note = T.ALIGN_PROV[k]
        L.append(f"    skos:{rel} prov:{loc}")
        if note: L.append(f'    cao:alignmentNote "PROV-O {loc}: {q(note)}"')
    if k in T.ALIGN_OSCAL:
        el, note = T.ALIGN_OSCAL[k]
        L.append(f'    cao:oscalAlignment "{q(el)}. {q(note)} Not verified against the current OSCAL schema release."')
    return " ;\n".join(L) + " .\n"

out = [PREFIX]
members = {}
for r in INDS: members.setdefault(r[3], []).append(r[0])
out.append(f'''<{BASE.rstrip("/")}/> a owl:Ontology ;
    owl:versionIRI <{BASE}{VERSION}> ;
    owl:versionInfo "{VERSION}" ;
    owl:imports <http://purl.obolibrary.org/obo/bfo/2020/bfo-core.owl> ;
    dcterms:title "Compliance Assurance Ontology (CAO)"@en, "Ontologie d'assurance de la conformité (CAO)"@fr ;
    dcterms:description "OWL 2 ontology for assessing compliance: sources and binding basis, assessable requirements, applicability and compliance decisions with their dates, accountability, control coverage, crosswalks, evidence, assessments, exceptions and remediation. Draft: every term is proposed."@en,
        "Ontologie OWL 2 pour évaluer la conformité : sources et fondement d'application, exigences évaluables, décisions d'applicabilité et de conformité avec leurs dates, responsabilités, couverture par les contrôles, correspondances, preuves, évaluations, exceptions et mesures correctives. Version préliminaire : tous les termes sont proposés."@fr ;
    dcterms:license <https://creativecommons.org/licenses/by-nc/4.0/> ;
    dcterms:creator "Léger, Marc-André" ;
    dcterms:created "2026-11-26"^^xsd:date ;
    cao:governanceStatus "proposed" .
''')
out.append("# ---- annotation properties\n")
for a in ANNOT: out.append(f"cao:{a} a owl:AnnotationProperty .\n")
for a in ["skos:definition", "skos:closeMatch", "skos:broadMatch", "skos:relatedMatch", "dcterms:source"]: out.append(f"{a} a owl:AnnotationProperty .\n")
out.append("\n# ---- classes\n")
for k, en, fr, par, den, dfr, cos in CLASSES:
    out.append(f"cao:{ids[k]} a owl:Class ;\n    rdfs:subClassOf {iri(par)} ;\n" + term_block(k, en, fr, den, dfr, cos))
    if k in members:
        out.append(f"cao:{ids[k]} owl:equivalentClass [ a owl:Class ; owl:oneOf ( " + " ".join("cao:" + ids[m] for m in members[k]) + " ) ] .\n")
out.append("\n# ---- properties\n")
for k, en, fr, kd, dom, rng, den, dfr, cos in PROPS:
    typ = "owl:ObjectProperty" if kd == "O" else "owl:DatatypeProperty"
    ax = []
    if dom != "ENT": ax.append(f"    rdfs:domain {iri(dom)}")
    if rng != "ENT":
        ax.append("    rdfs:range " + ("rdf:PlainLiteral" if rng == "rdf:langString" else rng if rng in XSD else iri(rng)))
    out.append(f"cao:{ids[k]} a {typ} ;\n" + (" ;\n".join(ax) + " ;\n" if ax else "") + term_block(k, en, fr, den, dfr, cos))
out.append("\n# ---- individuals (value sets)\n")
for k, en, fr, cls, den, dfr, cos in INDS:
    out.append(f"cao:{ids[k]} a owl:NamedIndividual, cao:{ids[cls]} ;\n" + term_block(k, en, fr, den, dfr, cos))
out.append("\n# ---- disjointness and distinctness\n")
def alldisj(keys): return "[] a owl:AllDisjointClasses ; owl:members ( " + " ".join("cao:" + ids[x] for x in keys) + " ) .\n"
out.append(alldisj(T.RECORDS)); out.append(alldisj(T.VALUESETS))
for g in T.SIBLINGS: out.append(alldisj(g))
for c, ms in members.items():
    out.append("[] a owl:AllDifferent ; owl:distinctMembers ( " + " ".join("cao:" + ids[m] for m in ms) + " ) .\n")
for k in T.RECORDS + T.VALUESETS:
    assert k in ids and kind[k] == "class", k
ttl = "".join(out)
os.makedirs(f"{ROOT}/ontology", exist_ok=True)
open(f"{ROOT}/ontology/cao.ttl", "w", encoding="utf-8").write(ttl)

import rdflib
g = rdflib.Graph(); g.parse(f"{ROOT}/ontology/cao.ttl", format="turtle")
g.serialize(f"{ROOT}/ontology/cao.owl", format="xml")

# ---- term index
os.makedirs(f"{ROOT}/docs", exist_ok=True)
with open(f"{ROOT}/docs/term-index.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["iri", "local_key", "kind", "label_en", "label_fr", "parent_or_type_or_range", "definition_en", "definition_fr", "confidence", "status", "introduced_in", "requirements"])
    for k, en, fr, par, den, dfr, cos in CLASSES: w.writerow([BASE + ids[k], k, "class", en, fr, par, den, dfr, conf(k), "proposed", VERSION, cos])
    for k, en, fr, kd, dom, rng, den, dfr, cos in PROPS: w.writerow([BASE + ids[k], k, kind[k], en, fr, f"{dom} -> {rng}", den, dfr, conf(k), "proposed", VERSION, cos])
    for k, en, fr, cls, den, dfr, cos in INDS: w.writerow([BASE + ids[k], k, "individual", en, fr, cls, den, dfr, conf(k), "proposed", VERSION, cos])

# ---- alignments doc
label = {r[0]: r[1] for r in CLASSES + PROPS + INDS}
with open(f"{ROOT}/docs/alignments.md", "w", encoding="utf-8") as f:
    f.write("# Standards alignments\n\nAll alignments are annotations (`skos:closeMatch`, `skos:broadMatch`, `skos:relatedMatch`) and carry no logical commitment. Direction is always **from CAO to the external term**.\n\n")
    f.write("## W3C PROV-O\n\nPROV-O object properties are not reused as OWL axioms, so that CAO stays in OWL 2 DL without punning. `skos:*Match` states the correspondence.\n\n| CAO term | Relation | PROV-O term | Limit |\n|---|---|---|---|\n")
    for k, (rel, loc, note) in T.ALIGN_PROV.items(): f.write(f"| {label[k]} (`{k}`) | {rel} | `prov:{loc}` | {note or '-'} |\n")
    f.write("\n## NIST OSCAL\n\nOSCAL is a set of JSON, XML and YAML models, not an ontology, so the alignment is a documented correspondence kept in `cao:oscalAlignment`. **Not verified against the current OSCAL schema release**: the NIST pages could not be opened when this draft was written. Confirm element names before relying on them.\n\n| CAO term | OSCAL element | Direction and limits |\n|---|---|---|\n")
    for k, (el, note) in T.ALIGN_OSCAL.items(): f.write(f"| {label[k]} (`{k}`) | {el} | {note} |\n")

# ---- template rendering
used = {}
def render(text, legend=False):
    used.clear()
    def rep(m):
        k = m.group(1)
        if k in ids: used[k] = ids[k]; return "cao:" + ids[k]
        return m.group(0)
    text = re.sub(r"\bcao:([A-Za-z][A-Za-z0-9]*)\b(?!_)", rep, text)
    text = re.sub(r'(?<![\w"])@(\d{4}-\d{2}-\d{2})\b', r'"\1"^^xsd:date', text)
    return text
def write(path, text, legend=False, comment="#"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    body = render(text)
    if legend and used:
        head = "".join(f"# cao:{ids[k]} = {k} ({label[k]})\n" for k in sorted(used))
        body = head + body
    open(path, "w", encoding="utf-8").write(body)
TPL = f"{HERE}/templates"
for p in glob.glob(f"{TPL}/*.ttl.tpl"):
    name = os.path.basename(p)[:-4]
    dest = {"shapes.ttl": "shapes/cao-shapes.ttl"}.get(name)
    if dest: write(f"{ROOT}/{dest}", open(p, encoding="utf-8").read())
import fixture_data
write(f"{ROOT}/fixtures/valid/fixture-nordvale.ttl", fixture_data.build())
for p in glob.glob(f"{TPL}/invalid/*.ttl.tpl"):
    write(f"{ROOT}/fixtures/invalid/{os.path.basename(p)[:-4]}", open(p, encoding="utf-8").read())
for p in glob.glob(f"{TPL}/queries/*.rq.tpl"):
    write(f"{ROOT}/queries/{os.path.basename(p)[:-4]}", open(p, encoding="utf-8").read(), legend=True)
print(f"CAO {VERSION}: {len(CLASSES)} classes, {len(PROPS)} properties, {len(INDS)} individuals, {len(g)} triples")
