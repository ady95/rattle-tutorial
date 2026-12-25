"""같은 데이터를 OWL 추론기와 SHACL 검사기에 넣어 본다."""
from pathlib import Path

from owlrl import DeductiveClosure, OWLRL_Semantics
from pyshacl import validate
from rdflib import OWL, RDF, Graph, Literal, Namespace

HERE = Path(__file__).parent
S = Namespace("http://example.org/shop#")
PREFIX = "@prefix : <http://example.org/shop#> . @prefix owl: <http://www.w3.org/2002/07/owl#> . "
CASES = {
    "주문자 없음": ":o1 a :Order ; :contains :b1 . :b1 a :PaperBook .",
    "주문자 둘": ":o1 a :Order ; :contains :b1 ; :orderedBy :kim, :lee . :b1 a :PaperBook .",
    "주문자 둘 (서로 다르다고 선언)": ":o1 a :Order ; :contains :b1 ; :orderedBy :kim, :lee . "
    ":b1 a :PaperBook . :kim owl:differentFrom :lee .",
    "종이책이면서 전자책": ":o1 a :Order ; :contains :b1 ; :orderedBy :kim . :b1 a :PaperBook, :Ebook .",
    "고객 자리에 책": ":o1 a :Order ; :contains :b1 ; :orderedBy :b1 . :b1 a :PaperBook .",
}


def name(term):
    return str(term).rsplit("#", 1)[-1]


for title, data in CASES.items():
    facts = Graph().parse(data=PREFIX + data, format="turtle")
    graph = Graph().parse(HERE / "shop.ttl") + facts
    before = set(graph)
    DeductiveClosure(OWLRL_Semantics).expand(graph)
    errors = [str(o) for s, p, o in graph if name(p) == "error" and isinstance(o, Literal)]
    new = [
        f"{name(s)} {name(p)} {name(o)}"
        for s, p, o in set(graph) - before
        if str(s).startswith(str(S)) and s != o
        and (p == OWL.sameAs or p == RDF.type and str(o).startswith(str(S)))
        and name(s) in ("o1", "b1", "kim", "lee")
    ]
    ok, _, text = validate(facts, shacl_graph=str(HERE / "shapes.ttl"))
    found = [line.strip() for line in text.splitlines() if line.strip().startswith("Message:")]
    print(f"[{title}]")
    print("  OWL  :", "모순 " + str(errors) if errors else "모순 없음", "| 새 사실:", ", ".join(sorted(new)) or "없음")
    print("  SHACL:", "통과" if ok else "위반", *found)
