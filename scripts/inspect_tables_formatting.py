import docx
from lxml import etree

doc = docx.Document('FINALREPORT/PART-B.docx')
for t_idx, tbl in enumerate(doc.tables):
    print(f"\n==================== TABLE {t_idx} ====================")
    print(f"Rows: {len(tbl.rows)}, Cols: {len(tbl.columns)}")
    tblPr = tbl._element.xpath('w:tblPr')[0]
    borders = tblPr.xpath('w:tblBorders')
    if borders:
        print("Borders XML:", etree.tostring(borders[0], encoding='utf-8').decode('utf-8'))
    else:
        print("No tblBorders XML found")
    
    # Check Row 0 cells
    r0 = tbl.rows[0]
    print("Row 0 trPr / formatting:")
    for c_idx, cell in enumerate(r0.cells):
        shd = cell._tc.xpath('w:tcPr/w:shd')
        shd_val = shd[0].attrib if shd else "None"
        tcW = cell._tc.xpath('w:tcPr/w:tcW')
        w_val = tcW[0].attrib if tcW else "None"
        p = cell.paragraphs[0]
        fonts = [f"{r.font.name}/{r.font.size.pt if r.font.size else None}pt/b={r.bold}" for r in p.runs]
        print(f"  Col {c_idx}: width={w_val}, shd={shd_val}, align={p.alignment}, fonts={fonts}, text={repr(p.text)}")
    
    # Check Row 1 cells
    if len(tbl.rows) > 1:
        r1 = tbl.rows[1]
        print("Row 1 cell fonts & styles:")
        for c_idx, cell in enumerate(r1.cells):
            p = cell.paragraphs[0] if cell.paragraphs else None
            fonts = [f"{r.font.name}/{r.font.size.pt if r.font.size else None}pt/b={r.bold}" for r in p.runs] if p else []
            tcW = cell._tc.xpath('w:tcPr/w:tcW')
            w_val = tcW[0].attrib if tcW else "None"
            print(f"  Col {c_idx}: width={w_val}, align={p.alignment if p else None}, fonts={fonts}, text={repr(p.text[:30] if p else '')}")
