import rdflib, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EX = "https://leger.ca/cao/fixture/"
def graph():
    g = rdflib.Graph(); g.parse(f"{ROOT}/ontology/cao.ttl"); g.parse(f"{ROOT}/fixtures/valid/fixture-nordvale.ttl"); return g
def run(g, name, **params):
    q = open(f"{ROOT}/queries/{name}.rq", encoding="utf-8").read()
    for k, v in params.items():
        q = q.replace(f"%{k}%", f"<{EX}{v[3:]}>" if str(v).startswith("ex:") else str(v))
    rows = []
    for r in g.query(q):
        rows.append({str(k): (str(v) if v is not None else None) for k, v in r.asdict().items()})
    return rows
