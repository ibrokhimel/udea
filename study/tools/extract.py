"""Extract text from every file in UDEA-LMS into raw/ markdown files.
Run: uv run --with pymupdf --with python-docx --with python-pptx --with rapidocr-onnxruntime python tools/extract.py
"""
import os, re, io, json, hashlib, zipfile, sys
import pymupdf
from docx import Document
from pptx import Presentation

SRC = r"C:/Users/User/Documents/UDEA-LMS"
WIKI = r"C:/Users/User/Documents/UDEA-Wiki"
RAW = os.path.join(WIKI, "raw")

_ocr = None
def ocr_bytes(img_bytes):
    global _ocr
    if _ocr is None:
        from rapidocr_onnxruntime import RapidOCR
        _ocr = RapidOCR()
    res, _ = _ocr(img_bytes)
    if not res:
        return ""
    # sort by top y then x, join into lines
    res.sort(key=lambda r: (round(r[0][0][1] / 12), r[0][0][0]))
    lines, cur, cury = [], [], None
    for box, txt, conf in res:
        y = round(box[0][1] / 12)
        if cury is not None and y != cury:
            lines.append(" ".join(cur)); cur = []
        cur.append(txt); cury = y
    if cur: lines.append(" ".join(cur))
    return "\n".join(lines)

def pdf_text(p):
    d = pymupdf.open(p)
    parts, ocr_pages = [], 0
    for i, pg in enumerate(d):
        t = pg.get_text()
        if len(t.strip()) < 40 and d.page_count <= 60:  # scanned page -> OCR
            png = pg.get_pixmap(dpi=200).tobytes("png")
            t = ocr_bytes(png); ocr_pages += 1
        parts.append(f"\n\n### Page {i+1}\n\n{t.strip()}")
    return "".join(parts), f"{d.page_count} pages" + (f", {ocr_pages} OCR'd" if ocr_pages else "")

def docx_text(p):
    d = Document(p)
    out = []
    body = d.element.body
    for child in body.iterchildren():
        tag = child.tag.split('}')[-1]
        if tag == 'p':
            import docx.text.paragraph as dp
            para = dp.Paragraph(child, d)
            t = para.text.strip()
            if not t: continue
            st = (para.style.name or "").lower()
            if st.startswith("heading"):
                lvl = re.findall(r'\d', st); out.append("#" * (int(lvl[0]) + 2 if lvl else 3) + " " + t)
            elif "list" in st: out.append("- " + t)
            else: out.append(t)
        elif tag == 'tbl':
            import docx.table as dt
            tb = dt.Table(child, d)
            rows = []
            for r in tb.rows:
                cells = []
                for c in r.cells:
                    ct = c.text.strip().replace("\n", " ").replace("|", "/")
                    if not cells or cells[-1] != ct: cells.append(ct)
                rows.append("| " + " | ".join(cells) + " |")
            if rows:
                n = rows[0].count("|") - 1
                rows.insert(1, "|" + "---|" * max(n, 1))
                out.append("\n".join(rows))
    # OCR embedded images
    z = zipfile.ZipFile(p)
    imgs = [n for n in z.namelist() if n.startswith("word/media/") and n.lower().rsplit('.', 1)[-1] in ("png", "jpg", "jpeg", "bmp")]
    for n in imgs:
        data = z.read(n)
        if len(data) < 15000: continue
        t = ocr_bytes(data)
        if len(t) > 30: out.append(f"\n**[Image text: {os.path.basename(n)}]**\n\n{t}")
    return "\n\n".join(out), f"{len(imgs)} images"

def pptx_text(p):
    pr = Presentation(p)
    out = []
    for i, s in enumerate(pr.slides, 1):
        lines = []
        for sh in s.shapes:
            if sh.has_text_frame:
                for para in sh.text_frame.paragraphs:
                    t = "".join(r.text for r in para.runs).strip()
                    if t: lines.append(("  " * para.level) + "- " + t)
            if getattr(sh, "has_table", False) and sh.has_table:
                for r in sh.table.rows:
                    lines.append("| " + " | ".join(c.text.strip().replace("\n", " ") for c in r.cells) + " |")
        text = "\n".join(lines)
        if len(text) < 30:  # image-only slide -> OCR biggest picture
            pics = [sh for sh in s.shapes if sh.shape_type == 13]
            for pic in pics[:2]:
                try:
                    t = ocr_bytes(pic.image.blob)
                    if len(t) > 30: text += "\n[Image text]\n" + t
                except Exception: pass
        notes = ""
        if s.has_notes_slide:
            notes = s.notes_slide.notes_text_frame.text.strip()
        out.append(f"\n\n### Slide {i}\n\n{text}" + (f"\n\n> Notes: {notes}" if notes else ""))
    return "".join(out), f"{len(pr.slides)} slides"

def other_text(p, ext):
    if ext == "zip":
        z = zipfile.ZipFile(p); out = []
        for n in z.namelist():
            if n.endswith("/"): continue
            out.append(f"\n\n### {n}\n\n```java\n{z.read(n).decode('utf-8', 'replace')}\n```")
        return "".join(out), f"{len(z.namelist())} entries"
    if ext in ("jpg", "jpeg", "png"):
        return ocr_bytes(open(p, "rb").read()), "image OCR"
    if ext == "mp4":
        return "_Video file. Transcript not extracted yet._", "video"
    lang = {"php": "php", "html": "html"}.get(ext, "")
    return f"```{lang}\n" + open(p, encoding="utf-8", errors="replace").read() + "\n```", "text"

def slug(s):
    s = re.sub(r"[^\w\s.-]", "", s).strip().lower()
    return re.sub(r"[\s_]+", "-", s)

manifest = []
only = sys.argv[1:]  # optional substring filters
for dp_, _, fs in os.walk(SRC):
    for f in sorted(fs):
        p = os.path.join(dp_, f)
        rel = os.path.relpath(p, SRC).replace("\\", "/")
        if only and not any(o in rel for o in only): continue
        ext = f.rsplit(".", 1)[-1].lower()
        parts = rel.split("/")
        module = parts[0]; week = parts[1] if len(parts) > 2 else "_root"
        outp = os.path.join(RAW, slug(module.split(" ")[0]), slug(week), slug(f) + ".md")
        os.makedirs(os.path.dirname(outp), exist_ok=True)
        try:
            if ext == "pdf": body, info = pdf_text(p)
            elif ext == "docx": body, info = docx_text(p)
            elif ext == "pptx": body, info = pptx_text(p)
            else: body, info = other_text(p, ext)
        except Exception as e:
            body, info = f"_Extraction error: {e}_", "error"
        body = re.sub(r"\n{3,}", "\n\n", body)
        sha = hashlib.sha256(body.encode()).hexdigest()
        fm = f"---\nsource_file: \"{rel}\"\nmodule: \"{module}\"\nweek: \"{week}\"\ntype: {ext}\ninfo: \"{info}\"\nsha256: {sha}\n---\n\n# {f}\n\n"
        open(outp, "w", encoding="utf-8").write(fm + body)
        manifest.append({"source": rel, "raw": os.path.relpath(outp, WIKI).replace("\\", "/"), "module": module,
                         "week": week, "ext": ext, "info": info, "chars": len(body)})
        print(f"{len(body):>8} | {info:<22} | {rel}", flush=True)

mp = os.path.join(WIKI, "tools", "manifest.json")
if only and os.path.exists(mp):
    old = {m["source"]: m for m in json.load(open(mp, encoding="utf-8"))}
    for m in manifest: old[m["source"]] = m
    manifest = list(old.values())
json.dump(manifest, open(mp, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("files:", len(manifest), "chars:", sum(m["chars"] for m in manifest))
