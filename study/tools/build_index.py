"""Build a SQLite FTS5 search index over raw/ and wiki/ markdown.
Run: python tools/build_index.py   (stdlib only)
"""
import os, re, sqlite3, json

WIKI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(WIKI, "tools", "search.db")

def chunks(text, path):
    """Split on page/slide/heading markers into ~1500-char chunks."""
    body = text.split("\n---\n", 1)[-1] if text.startswith("---") else text
    parts = re.split(r"\n(?=#{2,3} )", body)
    buf, label = "", ""
    for part in parts:
        m = re.match(r"#{2,3} (.+)", part)
        if not buf: label = m.group(1).strip() if m else ""
        buf += "\n" + part
        if len(buf) > 1500:
            yield label, buf.strip(); buf = ""
    if buf.strip(): yield label, buf.strip()

if os.path.exists(DB): os.remove(DB)
con = sqlite3.connect(DB)
con.execute("CREATE VIRTUAL TABLE chunks USING fts5(path, module, label, body, tokenize='porter unicode61')")
n = 0
for sub in ("wiki", "raw"):
    for dp, _, fs in os.walk(os.path.join(WIKI, sub)):
        for f in fs:
            if not f.endswith(".md"): continue
            p = os.path.join(dp, f)
            rel = os.path.relpath(p, WIKI).replace("\\", "/")
            text = open(p, encoding="utf-8").read()
            mod = re.search(r'module: "?([^"\n]+)', text)
            mod = mod.group(1) if mod else rel.split("/")[1]
            for label, body in chunks(text, rel):
                con.execute("INSERT INTO chunks VALUES (?,?,?,?)", (rel, mod, label, body)); n += 1
con.commit()
print("indexed chunks:", n)
