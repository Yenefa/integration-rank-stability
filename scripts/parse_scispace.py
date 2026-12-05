import csv, sys, io
p = r"C:\Users\安帅潮\Documents\deepseek-harness\default-workspace\scispace_papers.csv"
with open(p, encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))
print("papers:", len(rows))
for i, r in enumerate(rows, 1):
    print(f"--- {i} ---")
    print("title :", (r.get("Paper Title") or "").strip()[:110])
    print("author:", (r.get("First Author") or "").strip()[:40], "|", (r.get("Journal") or "").strip()[:40], "|", (r.get("Date") or "").strip()[:12])
    print("doi   :", (r.get("DOI") or "").strip()[:60])
    gap = (r.get("Research Gap") or "").strip().replace("\n", " ")
    print("gap   :", gap[:260])
