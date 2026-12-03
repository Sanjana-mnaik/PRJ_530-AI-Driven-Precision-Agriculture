import docx
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import os

def set_row_cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    if trPr.find(qn('w:cantSplit')) is None:
        trPr.append(OxmlElement('w:cantSplit'))

def set_row_tbl_header(row):
    trPr = row._tr.get_or_add_trPr()
    if trPr.find(qn('w:tblHeader')) is None:
        trPr.append(OxmlElement('w:tblHeader'))

def apply_corrections():
    src_path = 'FINALREPORT/PART-C_KRISHIAI_FINAL.docx'
    dst_path = 'FINALREPORT/PART-C_KRISHIAI_FINAL_CORRECTED.docx'
    
    print(f"Loading {src_path}...")
    doc = docx.Document(src_path)

    # ----------------------------------------------------
    # ISSUE 6: Update Figure 9.1 Image with T* = 0.9075
    # ----------------------------------------------------
    fig06_path = 'research_figures/fig06_calibration_reliability.png'
    if os.path.exists(fig06_path):
        with open(fig06_path, 'rb') as f:
            new_img_bytes = f.read()
        for rel_id, part in doc.part.related_parts.items():
            if 'image5.png' in part.partname:
                part._blob = new_img_bytes
                print(f"Updated {part.partname} with fresh {fig06_path} (T* = 0.9075)")

    # ----------------------------------------------------
    # ISSUE 1: Page 4 — Table 1.1 Pagination
    # ----------------------------------------------------
    # P13 is "1.5 Organization of the Report"
    # P14 is intro paragraph
    # P15 is Table 1.1 caption
    # Setting page_break_before on P13 moves Section 1.5 + Table 1.1 cleanly to Page 4,
    # perfectly filling Page 4 and eliminating the awkward row split.
    p13 = doc.paragraphs[13]
    p13.paragraph_format.page_break_before = True
    p13.paragraph_format.keep_with_next = True
    
    p14 = doc.paragraphs[14]
    p14.paragraph_format.keep_with_next = True
    
    p15 = doc.paragraphs[15]
    p15.paragraph_format.keep_with_next = True

    # ----------------------------------------------------
    # ISSUE 3 & 4: Pages 27-29 (Table 9.3, 9.4, 9.5)
    # ----------------------------------------------------
    # Resize Figure 9.1 (P124) from 5.60"x4.31" to 4.50"x3.46"
    # so Figure 9.1 and the ENTIRE Table 9.3 fit on Page 27!
    p124 = doc.paragraphs[124]
    for r in p124.runs:
        for ext in r._element.xpath('.//wp:extent'):
            ext.set('cx', str(int(4.50 * 914400)))
            ext.set('cy', str(int(3.46 * 914400)))
        for ext in r._element.xpath('.//a:ext'):
            ext.set('cx', str(int(4.50 * 914400)))
            ext.set('cy', str(int(3.46 * 914400)))
    print("Resized Figure 9.1 to 4.50\" x 3.46\"")

    # Resize Figure 9.2 (P129) from 5.80"x3.20" to 5.20"x2.87"
    p129 = doc.paragraphs[129]
    for r in p129.runs:
        for ext in r._element.xpath('.//wp:extent'):
            ext.set('cx', str(int(5.20 * 914400)))
            ext.set('cy', str(int(2.87 * 914400)))
        for ext in r._element.xpath('.//a:ext'):
            ext.set('cx', str(int(5.20 * 914400)))
            ext.set('cy', str(int(2.87 * 914400)))
    print("Resized Figure 9.2 to 5.20\" x 2.87\"")

    # Table 9.5 caption (P132): keep_with_next = True so caption is NEVER detached
    p132 = doc.paragraphs[132]
    p132.paragraph_format.keep_with_next = True

    # ----------------------------------------------------
    # ISSUE 2 & 5: GLOBAL TABLE FORMATTING
    # w:cantSplit on ALL rows of ALL tables
    # w:tblHeader on Row 0 of ALL tables
    # ----------------------------------------------------
    print(f"Applying cantSplit and tblHeader across all {len(doc.tables)} tables...")
    for t_idx, tbl in enumerate(doc.tables):
        for r_idx, row in enumerate(tbl.rows):
            set_row_cant_split(row)
            if r_idx == 0:
                set_row_tbl_header(row)

    # ----------------------------------------------------
    # ISSUE 7: PREVENT CAPTION ORPHANING ACROSS DOCUMENT
    # ----------------------------------------------------
    for i, p in enumerate(doc.paragraphs):
        # Image paragraph -> keep_with_next (holds figure with caption)
        has_img = False
        for r in p.runs:
            if 'graphic' in r._element.xml:
                has_img = True
                break
        if has_img:
            p.paragraph_format.keep_with_next = True

        # Table caption paragraph -> keep_with_next (holds caption with table)
        if p.text.strip().startswith('Table ') and '.' in p.text[:12]:
            p.paragraph_format.keep_with_next = True

    print(f"Saving corrected document to {dst_path}...")
    doc.save(dst_path)
    print("Successfully saved corrected document!")

if __name__ == '__main__':
    apply_corrections()
