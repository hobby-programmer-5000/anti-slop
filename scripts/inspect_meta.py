"""Show the hidden metadata of .docx/.xlsx/.pptx/.pdf files and flag personal-data patterns in it.

usage: python inspect_meta.py [--name NAME]... FILE...
Prints REVIEW lines (author fields, comments, tracked changes, hidden sheets, custom properties,
XMP) for a person to judge, and FAIL lines for personal-data pattern hits anywhere in the file's
text parts. Exit code 1 if any FAIL. Standard library only.
Limits: PDF object streams that are compressed are not decoded, so their metadata is not seen.
"""
import re
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pii  # noqa: E402

OOXML = {".docx", ".xlsx", ".pptx", ".docm", ".xlsm", ".pptm"}
CORE_FIELDS = ["dc:creator", "cp:lastModifiedBy", "dc:title", "dc:subject", "dc:description",
               "cp:keywords", "cp:category", "cp:lastPrinted"]
APP_FIELDS = ["Company", "Manager", "Template", "HyperlinkBase"]
PDF_FIELDS = ["Author", "Creator", "Producer", "Title", "Subject", "Keywords"]


def strip_tags(xml):
    return re.sub(r"<[^>]+>", " ", xml)


def ooxml(path, names):
    review, fail = [], []
    with zipfile.ZipFile(path) as z:
        parts = z.namelist()
        def read(n):
            return z.read(n).decode("utf-8", "ignore") if n in parts else ""
        core, app = read("docProps/core.xml"), read("docProps/app.xml")
        for f in CORE_FIELDS:
            m = re.search(rf"<{f}[^>]*>([^<]+)</{f}>", core)
            if m and m.group(1).strip():
                review.append(f"{f} = {m.group(1).strip()}")
        for f in APP_FIELDS:
            m = re.search(rf"<{f}>([^<]+)</{f}>", app)
            if m and m.group(1).strip():
                review.append(f"{f} = {m.group(1).strip()}")
        if "docProps/custom.xml" in parts:
            review.append("custom properties: docProps/custom.xml")
        for n in parts:
            if re.search(r"comments\d*\.xml$|commentsExtended|threadedComments|/comments/", n):
                review.append(f"comments part: {n}")
            if n.startswith("customXml/") and n.endswith(".xml") and "itemProps" not in n:
                review.append(f"custom XML part: {n}")
        doc = read("word/document.xml")
        tracked = len(re.findall(r"<w:(?:ins|del)\b", doc))
        if tracked:
            review.append(f"tracked changes: {tracked}")
        wb = read("xl/workbook.xml")
        for m in re.finditer(r'<sheet\b[^>]*name="([^"]*)"[^>]*state="(hidden|veryHidden)"', wb):
            review.append(f"hidden sheet: {m.group(1)} ({m.group(2)})")
        for n in parts:
            if n.endswith((".xml", ".rels", ".vml")):
                hits = pii.find(strip_tags(read(n)), names)
                if hits:
                    fail.append(f"{n}: {hits}")
    return review, fail


def pdf(path, names):
    review, fail = [], []
    data = Path(path).read_bytes()
    text = data.decode("latin-1", "ignore")
    for f in PDF_FIELDS:
        for m in re.finditer(rf"/{f}\s*\(((?:\\.|[^\\)])*)\)", text):
            review.append(f"/{f} = {m.group(1)[:120]}")
    if re.search(r"<x:xmpmeta", text):
        review.append("XMP metadata present")
    if re.search(r"/ObjStm", text):
        review.append("compressed object streams present: metadata inside them is not checked")
    hits = pii.find(data.decode("utf-8", "ignore"), names)
    if hits:
        fail.append(f"text: {hits}")
    return review, fail


def inspect(path, names=()):
    suffix = Path(path).suffix.lower()
    if suffix in OOXML:
        return ooxml(path, names)
    if suffix == ".pdf":
        return pdf(path, names)
    return [], []


def main(argv):
    names, files = [], []
    it = iter(argv)
    for a in it:
        if a == "--name":
            names.append(next(it, ""))
        else:
            files.append(a)
    bad = False
    for f in files:
        review, fail = inspect(f, names)
        print(f"{f}:")
        for r in review:
            print(f"  REVIEW {r}")
        for x in fail:
            print(f"  FAIL pii {x}")
        if not review and not fail:
            print("  clean")
        bad |= bool(fail)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
