"""Search the course database.
Usage: python tools/search.py "balance sheet current assets" [--module UDE4049] [-n 8] [--full]
Prints the best-matching chunks with their file path and page/slide label.
"""
import os, sys, sqlite3, re, argparse

WIKI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser()
ap.add_argument("query", nargs="+")
ap.add_argument("--module", default="")
ap.add_argument("-n", type=int, default=8)
ap.add_argument("--full", action="store_true", help="print whole chunk instead of snippet")
a = ap.parse_args()

words = [w for w in re.findall(r"\w+", " ".join(a.query)) if len(w) > 1]
q = " OR ".join(f'"{w}"' for w in words)
con = sqlite3.connect(os.path.join(WIKI, "tools", "search.db"))
sql = ("SELECT path, label, " + ("body" if a.full else "snippet(chunks, 3, '[', ']', ' … ', 40)") +
       ", bm25(chunks, 0, 0, 2, 1) AS s FROM chunks WHERE chunks MATCH ?")
args = [q]
if a.module:
    sql += " AND module LIKE ?"; args.append(f"%{a.module}%")
# wiki pages first (they're the curated layer), then raw
sql += " ORDER BY (path LIKE 'wiki/%') DESC, s LIMIT ?"
rows = con.execute(sql.replace("ORDER BY (path LIKE 'wiki/%') DESC, s", "ORDER BY s"), args + [a.n]).fetchall()
for path, label, text, s in rows:
    print(f"\n=== {path}  [{label}]")
    print(text.strip()[:4000])
if not rows: print("no matches")
