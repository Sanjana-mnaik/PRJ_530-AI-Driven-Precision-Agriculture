import os
import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

def create_p(doc, text="", style='Normal', align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before_pt=0, space_after_pt=6, line_spacing=1.5, bold=False, italic=False, font_size_pt=12):
    p = doc.add_paragraph(style=style)
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before_pt)
    p.paragraph_format.space_after = Pt(space_after_pt)
    p.paragraph_format.line_spacing = line_spacing
    if text:
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(font_size_pt)
        r.bold = bold
        r.italic = italic
        r.font.color.rgb = RGBColor(0, 0, 0)
    return p

def create_caption(doc, text):
    return create_p(doc, text, style='Normal', align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=6, space_after_pt=6, line_spacing=1.15, bold=True, font_size_pt=11)

def create_h2(doc, text):
    return create_p(doc, text, style='Heading 2', align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=12, space_after_pt=4, line_spacing=1.15, bold=True, font_size_pt=14)

def format_custom_table(tbl, col_widths, col_alignments):
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tblPr = tbl._tbl.tblPr
    tblBorders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="6" w:space="0" w:color="333333"/>
            <w:left w:val="single" w:sz="6" w:space="0" w:color="333333"/>
            <w:bottom w:val="single" w:sz="6" w:space="0" w:color="333333"/>
            <w:right w:val="single" w:sz="6" w:space="0" w:color="333333"/>
            <w:insideH w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/>
            <w:insideV w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/>
        </w:tblBorders>
    ''')
    tblPr.append(tblBorders)
    
    for row_idx, row in enumerate(tbl.rows):
        trPr = row._tr.get_or_add_trPr()
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        is_header = (row_idx == 0)
        if is_header:
            trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
            
        for col_idx, cell in enumerate(row.cells):
            tcPr = cell._tc.get_or_add_tcPr()
            tcW = parse_xml(f'<w:tcW {nsdecls("w")} w:w="{int(col_widths[col_idx] * 1440)}" w:type="dxa"/>')
            tcPr.append(tcW)
            tcMar = parse_xml(f'''
                <w:tcMar {nsdecls("w")}>
                    <w:top w:w="80" w:type="dxa"/>
                    <w:bottom w:w="80" w:type="dxa"/>
                    <w:left w:w="120" w:type="dxa"/>
                    <w:right w:w="120" w:type="dxa"/>
                </w:tcMar>
            ''')
            tcPr.append(tcMar)
            
            if is_header:
                tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="D9D9D9"/>'))
                
            for p in cell.paragraphs:
                p.alignment = col_alignments[col_idx]
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.line_spacing = 1.0
                for r in p.runs:
                    r.font.name = "Times New Roman"
                    r.font.size = Pt(10)
                    r.bold = is_header
                    r.font.color.rgb = RGBColor(0, 0, 0)

def main():
    src_path = r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_REFERENCES_APPENDIX_A_CORRECTED.docx'
    dst_path = r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_APPENDIX_C_FINAL.docx'
    
    doc = docx.Document(src_path)
    body = doc._body._body
    
    # Locate APPENDIX-C
    app_c_start = None
    for i, el in enumerate(body):
        tag = el.tag.split('}')[-1]
        if tag == 'p':
            txt = docx.text.paragraph.Paragraph(el, doc).text.strip()
            if txt.startswith("APPENDIX-C") or "APPENDIX-C" in txt:
                app_c_start = i
                break
                
    if app_c_start is None:
        raise ValueError("Could not find APPENDIX-C in document!")
        
    print(f"APPENDIX-C starts at index: {app_c_start}, Total elements: {len(body)}")
    
    # We will remove elements from app_c_start to len(body) - 2 (leaving sectPr at the very end)
    sectPr = body[-1]
    num_to_remove = len(body) - 1 - app_c_start
    print(f"Removing {num_to_remove} elements from index {app_c_start}...")
    
    for _ in range(num_to_remove):
        body.remove(body[app_c_start])
        
    # Now build the new elements directly on `doc` (appended to end), then insert them before sectPr
    # 1. Heading 1: APPENDIX-C\nENCLOSURES with pageBreakBefore
    p_h1 = doc.add_paragraph(style='Heading 1')
    p_h1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_h1.paragraph_format.space_before = Pt(12)
    p_h1.paragraph_format.space_after = Pt(6)
    p_h1.paragraph_format.line_spacing = 1.15
    pPr = p_h1._p.get_or_add_pPr()
    pPr.append(parse_xml(f'<w:pageBreakBefore {nsdecls("w")}/>'))
    
    r_h1_1 = p_h1.add_run("APPENDIX-C\n")
    r_h1_1.font.name = "Times New Roman"
    r_h1_1.font.size = Pt(16)
    r_h1_1.bold = True
    r_h1_1.font.color.rgb = RGBColor(0, 0, 0)
    
    r_h1_2 = p_h1.add_run("ENCLOSURES")
    r_h1_2.font.name = "Times New Roman"
    r_h1_2.font.size = Pt(16)
    r_h1_2.bold = True
    r_h1_2.font.color.rgb = RGBColor(0, 0, 0)
    
    # Introductory paragraph
    p_intro = create_p(
        doc,
        "This appendix presents official institutional enclosures, conference acceptance documentation, academic integrity reports, and sustainability mappings verifying the research rigor and institutional compliance of KrishiAI.",
        style='Normal',
        align=WD_ALIGN_PARAGRAPH.JUSTIFY,
        space_before_pt=6,
        space_after_pt=12,
        line_spacing=1.5,
        font_size_pt=12
    )
    
    # C.1 Section
    p_c1_h2 = create_h2(doc, "C.1 Conference Paper Acceptance Notification")
    p_c1_text = create_p(
        doc,
        "Our peer-reviewed research manuscript entitled 'AI-Driven Precision Agriculture System for Crop Health Monitoring and Foliar Pathology Diagnosis (KrishiAI)' (Paper ID: TR1013) was officially accepted for presentation and publication in the proceedings of the National Conference on Digital Technology and Engineering (NCDTE-26), organized by the Department of Computer Science and Engineering, RV Institute of Technology and Management (RVITM), Bengaluru. Figure C.1 reproduces the official conference paper acceptance notification email.",
        style='Normal',
        align=WD_ALIGN_PARAGRAPH.JUSTIFY,
        space_before_pt=4,
        space_after_pt=8,
        line_spacing=1.5,
        font_size_pt=12
    )
    
    # C.1 Image: acceptance mail proof.png
    mail_img_path = r'c:\PRJ-530\apendixC\acceptance mail proof.png'
    p_c1_img = doc.add_paragraph()
    p_c1_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_c1_img.paragraph_format.space_before = Pt(6)
    p_c1_img.paragraph_format.space_after = Pt(4)
    r_c1_img = p_c1_img.add_run()
    r_c1_img.add_picture(mail_img_path, width=Inches(6.2))
    
    p_c1_cap = create_caption(doc, "Figure C.1. Official NCDTE-26 Conference Acceptance Notification Email (Paper ID: TR1013)")
    
    # C.2 Section
    p_c2_h2 = create_h2(doc, "C.2 Academic Integrity & Plagiarism Screening Report")
    p_c2_text = create_p(
        doc,
        "In accordance with institutional guidelines, the complete KrishiAI project report was subjected to automated anti-plagiarism screening. The document achieved an overall similarity index of exactly 4.0%, significantly below the mandatory institutional ceiling of 15.0%. Figure C.2 reproduces the official institutional similarity index screening certificate.",
        style='Normal',
        align=WD_ALIGN_PARAGRAPH.JUSTIFY,
        space_before_pt=4,
        space_after_pt=8,
        line_spacing=1.5,
        font_size_pt=12
    )
    
    # C.2 Image: fig_plagiarism_report.png
    plag_img_path = r'c:\PRJ-530\research_figures\fig_plagiarism_report.png'
    p_c2_img = doc.add_paragraph()
    p_c2_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_c2_img.paragraph_format.space_before = Pt(6)
    p_c2_img.paragraph_format.space_after = Pt(4)
    r_c2_img = p_c2_img.add_run()
    r_c2_img.add_picture(plag_img_path, width=Inches(5.8))
    
    p_c2_cap = create_caption(doc, "Figure C.2. Institutional Similarity Index / Plagiarism Screening Report (4.0% Overall Similarity)")
    
    # C.3 Section
    p_c3_h2 = create_h2(doc, "C.3 Project Enclosures and Repository Verification Summary")
    p_c3_text = create_p(
        doc,
        "Table C.1 summarizes all project verification artifacts, official repositories, and conference enclosures associated with KrishiAI.",
        style='Normal',
        align=WD_ALIGN_PARAGRAPH.JUSTIFY,
        space_before_pt=4,
        space_after_pt=8,
        line_spacing=1.5,
        font_size_pt=12
    )
    p_c3_cap = create_caption(doc, "Table C.1. Summary of Project Enclosures and Verification Artifacts")
    
    # Table C.1
    t_c1_data = [
        ['Enclosure Item', 'Artifact / Identifier', 'Verification & Archival Status'],
        ['Conference Paper Acceptance', 'NCDTE-26 Notification (Paper ID: TR1013)', 'Accepted with Minor Revision; Camera-Ready Submitted (Figure C.1)'],
        ['Plagiarism Clearance Certificate', 'Institutional Turnitin / Plagiarism Audit', 'Certified: 4.0% Overall Similarity Index (<15.0% Limit) (Figure C.2)'],
        ['Project Implementation Repository', 'KrishiAI GitHub Repository (PRJ-530)', 'Complete codebase, PyTorch weights, and test suites archived'],
        ['Automated Test Verification Log', 'PyTest 82-Test Execution Transcript', '100% Pass Rate across vision, validation, calibration, and ledger suites'],
        ['SDG Sustainability Framework', 'UN SDG Mapping Framework (SDGs 2, 9, 12, 13)', 'Documented alignment with global sustainability goals (Table C.2, Figure C.3)']
    ]
    tbl_c1 = doc.add_table(rows=len(t_c1_data), cols=3)
    for r_idx, row in enumerate(t_c1_data):
        for c_idx, val in enumerate(row):
            tbl_c1.rows[r_idx].cells[c_idx].text = val
    format_custom_table(tbl_c1, [1.8, 2.2, 2.5], [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT])
    
    p_spacer1 = create_p(doc, "", style='Normal', space_before_pt=0, space_after_pt=6, line_spacing=1.0)
    
    # C.4 Section
    p_c4_h2 = create_h2(doc, "C.4 Mapping with UN Sustainable Development Goals (SDGs)")
    p_c4_text = create_p(
        doc,
        "Table C.2 and Figure C.3 detail how KrishiAI directly supports United Nations Sustainable Development Goals SDG 2 (Zero Hunger), SDG 9 (Industry, Innovation and Infrastructure), SDG 12 (Responsible Consumption and Production), and SDG 13 (Climate Action) by mitigating smallholder crop losses, democratizing edge deep learning, enforcing pesticide safety, and guiding climate-resilient farming.",
        style='Normal',
        align=WD_ALIGN_PARAGRAPH.JUSTIFY,
        space_before_pt=4,
        space_after_pt=8,
        line_spacing=1.5,
        font_size_pt=12
    )
    p_c4_cap1 = create_caption(doc, "Table C.2. Mapping of KrishiAI with UN Sustainable Development Goals (SDGs)")
    
    # Table C.2
    t_c2_data = [
        ['UN SDG', 'Target & Focus Area', 'Alignment and Contribution of KrishiAI'],
        ['SDG 2', 'Zero Hunger (Target 2.4)', 'Suppresses smallholder harvest loss (20-40%) via sub-second early symptom detection across 5 staple food crops.'],
        ['SDG 9', 'Industry, Innovation and Infrastructure (Target 9.5)', 'Deploys edge-efficient MobileNetV2 with SHA-256 blockchain ledger, expanding digital agricultural infrastructure in rural areas.'],
        ['SDG 12', 'Responsible Consumption and Production (Target 12.4)', 'Enforces emergency chemical holds, pre-harvest intervals (PHI), and mandatory PPE, preventing pesticide misuse and environmental toxicity.'],
        ['SDG 13', 'Climate Action (Target 13.1)', 'Incorporates microclimatic weather stress in AVI [0, 100] modeling to guide proactive climate-resilient crop management.']
    ]
    tbl_c2 = doc.add_table(rows=len(t_c2_data), cols=3)
    for r_idx, row in enumerate(t_c2_data):
        for c_idx, val in enumerate(row):
            tbl_c2.rows[r_idx].cells[c_idx].text = val
    format_custom_table(tbl_c2, [1.0, 2.0, 3.5], [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT])
    
    # C.4 Image: fig_sdg_alignment.png
    sdg_img_path = r'c:\PRJ-530\research_figures\fig_sdg_alignment.png'
    p_c4_img = doc.add_paragraph()
    p_c4_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_c4_img.paragraph_format.space_before = Pt(8)
    p_c4_img.paragraph_format.space_after = Pt(4)
    r_c4_img = p_c4_img.add_run()
    r_c4_img.add_picture(sdg_img_path, width=Inches(5.8))
    
    p_c4_cap2 = create_caption(doc, "Figure C.3. Mapping of KrishiAI with United Nations Sustainable Development Goals (SDGs)")

    # All these elements were added to `doc` directly, so their picture relationships and tables
    # are already correctly registered in `doc.part.related_parts`.
    # And because they were added after body was trimmed, they are positioned right before `sectPr`!
    
    doc.save(dst_path)
    print(f"Successfully generated {dst_path}")

if __name__ == '__main__':
    main()
