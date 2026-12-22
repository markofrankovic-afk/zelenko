"""Priče za QR kodove (podmetači Goranske priče i Goranska šindra).
  python3 alati/price.py <docs_dir>
Čita izvori/price.json, provjerava da točke postoje i piše <docs_dir>/data/price.json."""
import json, os, sys
docs = sys.argv[1]
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
D = json.load(open(os.path.join(root, "izvori", "price.json"), encoding="utf-8"))
ids = {t["id"] for t in json.load(open(os.path.join(docs, "data", "tocke.json"), encoding="utf-8"))["tocke"]}
qr = {}
for p in D["price"]:
    for r in p["refs"]:
        assert r in ids, f"{p['id']}: nema točke {r}"
    for j in ("hr", "en", "de"):
        assert p["tekst"][j]["prica"], f"{p['id']}: nema teksta {j}"
        assert len(p["pitanje"][j]["o"]) == 3 and 0 <= p["pitanje"]["tocno"] < 3, f"{p['id']}: pitanje {j}"
    for q in dict.fromkeys([p["id"]] + p.get("qr", [])):
        assert q not in qr, f"dvostruka QR oznaka {q}"
        qr[q] = p["id"]
out = {"autor": D["autor"], "qr": qr, "price": [{k: v for k, v in p.items() if k != "qr"} for p in D["price"]]}
json.dump(out, open(os.path.join(docs, "data", "price.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(out["price"]), "priča,", len(qr), "QR oznaka")
