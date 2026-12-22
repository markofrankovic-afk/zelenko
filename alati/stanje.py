"""Stanje na terenu kao zasebna datoteka: python3 alati/stanje.py <docs_dir>
Iz data/danas.json izdvaja 'stanje' u data/stanje.json. Android aplikacija je čita s weba (GitHub Pages),
pa novo stanje stiže i bez nove verzije na Playu. Nakon izmjene datoteku treba staviti i na granu main."""
import datetime, json, os, sys
d = json.load(open(os.path.join(sys.argv[1], "data", "danas.json"), encoding="utf-8"))
json.dump({"izdano": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "stanje": d["stanje"]},
          open(os.path.join(sys.argv[1], "data", "stanje.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(d["stanje"]), "stavki")
