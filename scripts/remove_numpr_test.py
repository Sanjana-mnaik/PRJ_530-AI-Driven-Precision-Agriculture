import docx
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

doc = docx.Document(r"c:\PRJ-530\p\KrishiAI_IEEE_Final.docx")

for s in doc.styles:
    if "Heading" in s.name or "caption" in s.name:
        pPr = s._element.xpath("./w:pPr")
        if pPr:
            numPr = pPr[0].xpath("./w:numPr")
            if numPr:
                print(f"Removing numPr from style: {s.name}")
                pPr[0].remove(numPr[0])

# Also check any direct paragraph numPr
for p in doc.paragraphs:
    numPr = p._p.xpath("./w:pPr/w:numPr")
    if numPr:
        p._p.pPr.remove(numPr[0])

test_out = r"c:\PRJ-530\p\test_numpr_removed.docx"
doc.save(test_out)
print("Saved to", test_out)
