"""Download every public AQA A-level Physics (7408) question paper, mark scheme, examiners' report and insert,
the specimen papers, the data and formulae booklet and the specification from aqa.org.uk into official-papers/.

AQA's assessment-resources page embeds a JSON list of its files (originalFilename + CDN url); we keep the
standard-format 7408 documents (not the modified/enlarged MQP papers) and save them under clean names:

    AQA-7408-{1|2|3A|3BA|3BB|3BC|3BD|3BE}-{QP|MS|ER|INS}-{JUN17..|NOV20|SPEC}.pdf
    AQA-7408-DATA.pdf, AQA-7408-SPEC.pdf

Paper 3: 3A = Section A (practical skills and data analysis, 45 marks); 3B = Section B, one option (35 marks):
BA Astrophysics, BB Medical physics, BC Engineering physics, BD Turning points in physics, BE Electronics.

Usage: python tools/fetch_aqa.py    (re-runnable: skips files already present)
"""
import os, re, json, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = "https://www.aqa.org.uk/subjects/physics/a-level/physics-7408/assessment-resources"
SPEC = "https://filestore.aqa.org.uk/resources/physics/specifications/AQA-7407-7408-SP-2015.PDF"
OUT = os.path.join(ROOT, "official-papers")
UA = {"User-Agent": "Mozilla/5.0"}


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read()


def clean_name(orig):
    o = orig.upper()
    if "MQP" in o or "-DB" in o or "-CM-" in o:          # modified papers, their data booklets and colour maps
        return None
    if o == "AQA-7408-SDB.PDF":
        return "AQA-7408-DATA.pdf"
    m = re.match(r"AQA-7408(1|2|3A|3BA|3BB|3BC|3BD|3BE)-(SQP|SMS)\.PDF$", o)
    if m:
        return f"AQA-7408-{m.group(1)}-{'QP' if m.group(2) == 'SQP' else 'MS'}-SPEC.pdf"
    m = re.match(r"AQA-7408(1|2|3|3A|3BA|3BB|3BC|3BD|3BE)-(QP|MS|W-MS|WRE|INS)-((?:JUN|NOV)\d\d)\.PDF$", o)
    if m:
        p = m.group(1)
        kind = {"QP": "QP", "MS": "MS", "W-MS": "MS", "WRE": "ER", "INS": "INS"}[m.group(2)]
        if kind == "INS" and p in ("1", "2"):            # Papers 1 and 2 inserts are just the data booklet
            return None
        if p == "3":
            p = "3A"                                     # the Paper 3 insert belongs to Section A
        return f"AQA-7408-{p}-{kind}-{m.group(3)}.pdf"
    return None


def main():
    os.makedirs(OUT, exist_ok=True)
    html = get(PAGE).decode("utf-8", "replace").replace('\\"', '"')
    rows = {}
    for m in re.finditer(r'"originalFilename":"([^"]+)".{0,600}?"url":"(https://cdn\.sanity\.io/files/[^"]+)"', html):
        name = clean_name(m.group(1))
        if name and name not in rows:
            rows[name] = {"name": name, "orig": m.group(1), "url": m.group(2)}
    rows["AQA-7408-SPEC.pdf"] = {"name": "AQA-7408-SPEC.pdf", "orig": "AQA-7407-7408-SP-2015.PDF", "url": SPEC}
    for r in sorted(rows.values(), key=lambda r: r["name"]):
        path = os.path.join(OUT, r["name"])
        if os.path.exists(path) and os.path.getsize(path) > 10000:
            continue
        try:
            data = get(r["url"])
        except Exception as e:
            print("  ! failed:", r["orig"], e)
            continue
        if not data.startswith(b"%PDF"):
            print("  ! not a PDF:", r["orig"])
            continue
        with open(path, "wb") as f:
            f.write(data)
        print(f"  {r['name']:36s} {len(data) // 1024:6d} KB  <- {r['orig']}")
    with open(os.path.join(OUT, "manifest.json"), "w") as f:
        json.dump(sorted(rows.values(), key=lambda r: r["name"]), f, indent=1)
    print(len(rows), "documents")


if __name__ == "__main__":
    main()
