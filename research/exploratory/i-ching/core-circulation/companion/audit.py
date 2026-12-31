"""Verify the print assets, navigation and pagination of the three chapters."""
from itertools import combinations
from pathlib import Path
import sys

import fitz

root = Path(__file__).resolve().parent
book = Path(sys.argv[1]) if len(sys.argv) > 1 else root.parents[1] / "GFD-Circulation-in-the-Octahedral-Core.pdf"
figures = {
    4: "solid", 6: "trigrams", 7: "two", 8: "complement", 11: "split",
    13: "orbit", 16: "pascal", 17: "sixes", 19: "project", 20: "phase",
    23: "modes", 27: "wind", 29: "map", 30: "mirror", 31: "first",
    32: "events", 33: "pulse", 34: "exchange", 38: "hourglass",
}


def labels(page):
    return [(s["text"], fitz.Rect(s["bbox"]))
            for block in page.get_text("dict")["blocks"]
            for line in block.get("lines", []) for s in line["spans"]
            if s["text"].strip()]


with fitz.open(book) as doc:
    assert len(doc) == 41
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
        if n in figures:
            assert "Figure " in page.get_text() and page.get_xobjects(), n
            with fitz.open(root/"art"/(figures[n]+".pdf")) as plate:
                assert len(plate) == 1 and not plate[0].get_images(), n
                boxes = labels(plate[0])
                assert boxes, n
                for text, box in boxes:
                    assert plate[0].rect.contains(box), (n, text)
                for (left, a), (right, b) in combinations(boxes, 2):
                    assert (a & b).get_area() < 1, (n, left, right)
    print("Verified 41 pages, 25 bookmarks, 23 contents links and 19 vector diagrams.")
