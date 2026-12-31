"""Verify the print assets, navigation and pagination of the three chapters."""
from itertools import combinations
from pathlib import Path
import sys

import fitz

import re
root = Path(__file__).resolve().parent
figures=re.findall(r'\\fig\{(.*?)\}\{(.*?)\}',(root/'body.tex').read_text())
assert len(figures)==22
def labels(page):
    return [(s["text"], fitz.Rect(s["bbox"]))
            for block in page.get_text("dict")["blocks"]
            for line in block.get("lines", []) for s in line["spans"]
            if s["text"].strip()]


tocs=[]
for edition in ["reading","proofs"]:
    if len(sys.argv) > 1:
        build = Path(sys.argv[1])
        pdf = build / (edition + ".pdf")
        log = (build / (edition + ".log")).read_text()
        assert not re.search(r'Overfull|LaTeX Warning|Package \w+ Warning|Missing character', log)
    else:
        suffix = "-With-Proofs" if edition == "proofs" else ""
        pdf = root.parents[1] / f"GFD-Circulation-in-the-Octahedral-Core{suffix}.pdf"
    doc = fitz.open(pdf)
    tocs.append([entry[1] for entry in doc.get_toc()])
    pages = {}
    destinations = [entry[2] for entry in doc.get_toc()]
    assert len(destinations) == 25 and destinations[:2] == [1, 2]
    assert [link["page"]+1 for link in doc[1].get_links()] == destinations[2:]
    for n, page in enumerate(doc, 1):
        assert abs(page.rect.width-432) < 1 and abs(page.rect.height-648) < 1
        for link in page.get_links():
            if link["kind"] == fitz.LINK_URI:
                assert link["uri"].startswith("https://")
            else:
                assert 0 <= link["page"] < len(doc), (n, link)
        if n > 1:
            assert page.get_text().rstrip().endswith(str(n)), n
        text=page.get_text()
        assert '??' not in text
        for w in page.get_text('words'):
            assert w[0]>=51 and w[2]<=381,(n,w)
        if page.get_xobjects():
            for name,num in figures:
                if not re.search(r'\bFigure\s+'+re.escape(num)+r'(?![.\d])',text):continue
                pages.setdefault(num,n)
                with fitz.open(root/"art"/(name+".pdf")) as plate:
                    assert len(plate) == 1 and not plate[0].get_images(), n
                    boxes = labels(plate[0])
                    assert boxes, n
                    for label, box in boxes:
                        assert plate[0].rect.contains(box), (n, label)
                    for (left, a), (right, b) in combinations(boxes, 2):
                        assert (a & b).get_area() < 1, (n, left, right)
    assert len(pages)==22,pages
    print(edition,len(doc),'pages, 25 bookmarks, 23 working contents jumps, all 22 captions with art, 6 x 9 inches, no missing characters, unresolved references or overflow.')
    print(pages)
assert tocs[0]==tocs[1]
print('Bookmark sequences agree in both editions.')
