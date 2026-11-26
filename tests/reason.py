#!/usr/bin/env python3
"""HermiT consistency check of ontology + fixture on a minimal BFO stub. Usage: python3 tests/reason.py [fixture.ttl]"""
import rdflib, os, sys, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUB = """
@prefix obo: <http://purl.obolibrary.org/obo/> . @prefix owl: <http://www.w3.org/2002/07/owl#> . @prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
obo:BFO_0000001 a owl:Class . obo:BFO_0000002 a owl:Class ; rdfs:subClassOf obo:BFO_0000001 .
obo:BFO_0000003 a owl:Class ; rdfs:subClassOf obo:BFO_0000001 . obo:BFO_0000015 a owl:Class ; rdfs:subClassOf obo:BFO_0000003 .
obo:BFO_0000004 a owl:Class ; rdfs:subClassOf obo:BFO_0000002 . obo:BFO_0000031 a owl:Class ; rdfs:subClassOf obo:BFO_0000002 .
obo:BFO_0000020 a owl:Class ; rdfs:subClassOf obo:BFO_0000002 . obo:BFO_0000017 a owl:Class ; rdfs:subClassOf obo:BFO_0000020 .
obo:BFO_0000023 a owl:Class ; rdfs:subClassOf obo:BFO_0000017 . obo:BFO_0000040 a owl:Class ; rdfs:subClassOf obo:BFO_0000004 .
obo:BFO_0000027 a owl:Class ; rdfs:subClassOf obo:BFO_0000040 . obo:BFO_0000030 a owl:Class ; rdfs:subClassOf obo:BFO_0000040 .
obo:BFO_0000050 a owl:ObjectProperty .
[] a owl:AllDisjointClasses ; owl:members ( obo:BFO_0000002 obo:BFO_0000003 ) .
[] a owl:AllDisjointClasses ; owl:members ( obo:BFO_0000004 obo:BFO_0000031 obo:BFO_0000020 ) .
"""
def run(fixture=None):
    g = rdflib.Graph(); g.parse(f"{ROOT}/ontology/cao.ttl")
    if fixture: g.parse(fixture)
    g.parse(data=STUB, format="turtle")
    # xsd:date is outside the OWL 2 datatype map, so HermiT rejects it. Reason on an xsd:dateTime copy (dates keep their value).
    XD, XT = rdflib.XSD.date, rdflib.XSD.dateTime
    for s_, p_, o_ in list(g):
        if o_ == XD: g.remove((s_, p_, o_)); g.add((s_, p_, XT))
        elif isinstance(o_, rdflib.Literal) and o_.datatype == XD:
            g.remove((s_, p_, o_)); g.add((s_, p_, rdflib.Literal(str(o_) + "T00:00:00", datatype=XT)))
    for s, p, o in list(g.triples((None, rdflib.OWL.imports, None))): g.remove((s, p, o))
    os.makedirs(f"{ROOT}/build", exist_ok=True)
    g.serialize(f"{ROOT}/build/_reason.owl", format="xml")
    from owlready2 import get_ontology, sync_reasoner_hermit, OwlReadyInconsistentOntologyError, default_world
    o = get_ontology("file://" + f"{ROOT}/build/_reason.owl").load()
    try:
        with o: sync_reasoner_hermit(infer_property_values=False)
    except OwlReadyInconsistentOntologyError: return "inconsistent", []
    unsat = [c.name for c in default_world.inconsistent_classes()]
    return ("consistent" if not unsat else "unsatisfiable classes"), unsat
if __name__ == "__main__":
    print(run(sys.argv[1] if len(sys.argv) > 1 else None))
