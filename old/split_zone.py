"""Split the zone columns of vie.tsv into zone.tsv. The old vie.tsv is only read."""
import csv, re, sys, unicodedata
from pathlib import Path

SRC, OUT = Path(sys.argv[1]), Path(sys.argv[2])
ZONE = ["Monti", "Gruppo", "Sottogruppo", "Parete", "Settore"]
FIX_SOTTOGRUPPO = {("Sella", "Torri del Sella"): "Mésules", ("Sella", "Piz Ciavazes"): "Mésules"}  # 2 rows without Sottogruppo

def slug(*parts):
    s = unicodedata.normalize("NFKD", "-".join(p for p in parts if p)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

with SRC.open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f, delimiter="\t"))
head = list(rows[0])

zone = {}
for r in rows:
    r["Sottogruppo"] = FIX_SOTTOGRUPPO.get((r["Gruppo"], r["Parete"]), r["Sottogruppo"])
    path = tuple(r[c] for c in ZONE)
    zid = slug(r["Gruppo"] or r["Monti"], r["Parete"], r["Settore"])
    assert zone.setdefault(zid, path) == path, f"id {zid}: {zone[zid]} != {path}"
    r["Zona"] = zid

OUT.mkdir(exist_ok=True)
def write(name, cols, data):
    with (OUT / name).open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(cols); w.writerows(data)

write("zone.tsv", ["Zona", *ZONE], sorted((k, *v) for k, v in zone.items()))
vcols = [c if c != "Monti" else "Zona" for c in head if c not in ZONE[1:]]  # Zona takes the place of Monti
write("vie.tsv", vcols, ([r[c] for c in vcols] for r in rows))

# self-check: join again and compare with the source (only the fixed Sottogruppo may differ)
with SRC.open(newline="", encoding="utf-8") as f:
    orig = list(csv.DictReader(f, delimiter="\t"))
with (OUT / "zone.tsv").open(encoding="utf-8") as f:
    zt = {z["Zona"]: z for z in csv.DictReader(f, delimiter="\t")}
with (OUT / "vie.tsv").open(encoding="utf-8") as f:
    new = [{**v, **zt[v["Zona"]]} for v in csv.DictReader(f, delimiter="\t")]
diff = [(o["Via"], c) for o, n in zip(orig, new) for c in head if o[c] != n[c]]
assert len(new) == len(orig) and all(c == "Sottogruppo" for _, c in diff), diff
print(f"{len(rows)} vie, {len(zone)} zone, fixed: {diff}")
