#!/usr/bin/env python3
"""eserler/ klasöründeki eser dosyalarından arama kataloğunu (eserler/index.json) üretir."""
import json, pathlib
d = pathlib.Path(__file__).resolve().parent.parent / "eserler"
alanlar = ["no", "baslik", "yore", "kimden", "derleyen", "notayaAlan", "usul", "makam", "karar"]
kat = []
for f in sorted(d.glob("*.json")):
    if f.name == "index.json":
        continue
    e = json.loads(f.read_text(encoding="utf-8"))
    row = {k: e.get(k, "") for k in alanlar}
    row["onay"] = bool(e.get("onay", False))  # dinlenip onaylandı mı
    kat.append(row)
kat.sort(key=lambda e: e["baslik"].lower())
(d / "index.json").write_text("[\n" + ",\n".join(json.dumps(e, ensure_ascii=False) for e in kat) + "\n]\n", encoding="utf-8")
print(len(kat), "eser")
