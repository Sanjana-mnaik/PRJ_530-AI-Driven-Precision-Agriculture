import copy
import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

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

def add_pseudocode_line(p, line_num, code_text, indent_level=0, keywords=None):
    if keywords is None:
        keywords = {"if", "then", "else", "end if", "for", "to", "do", "end for", "return", "loop:", "break loop", "end loop"}
    
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    
    # Line number run
    num_str = f"{line_num:2d}:  " if line_num < 10 else f"{line_num}:  "
    r_num = p.add_run(num_str)
    r_num.font.name = "Times New Roman"
    r_num.font.size = Pt(10)
    r_num.bold = True
    r_num.font.color.rgb = RGBColor(80, 80, 80)
    
    # Indent run
    if indent_level > 0:
        r_indent = p.add_run("    " * indent_level)
        r_indent.font.name = "Times New Roman"
        r_indent.font.size = Pt(10)
    
    # Parse words for bold keywords
    # Tokenize by keeping whitespace and punctuation
    words = code_text.split(" ")
    i = 0
    while i < len(words):
        w = words[i]
        # Check two-word keywords: 'end if', 'end for', 'break loop', 'end loop'
        if i + 1 < len(words) and f"{w} {words[i+1]}".lower() in keywords:
            kw = f"{w} {words[i+1]}"
            r = p.add_run(kw + (" " if i + 2 <= len(words) else ""))
            r.font.name = "Times New Roman"
            r.font.size = Pt(10)
            r.bold = True
            r.font.color.rgb = RGBColor(0, 0, 0)
            i += 2
        elif w.lower() in keywords:
            r = p.add_run(w + (" " if i + 1 < len(words) else ""))
            r.font.name = "Times New Roman"
            r.font.size = Pt(10)
            r.bold = True
            r.font.color.rgb = RGBColor(0, 0, 0)
            i += 1
        else:
            r = p.add_run(w + (" " if i + 1 < len(words) else ""))
            r.font.name = "Times New Roman"
            r.font.size = Pt(10)
            r.bold = False
            r.font.color.rgb = RGBColor(0, 0, 0)
            i += 1

def build_algorithm_box(doc, algo_id, title_text, input_text, output_text, code_lines):
    """
    Creates a clean bordered box table (1x1) for the algorithm.
    """
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    
    # Set table borders (thin black border around)
    tblPr = tbl._tbl.tblPr
    tblBorders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="8" w:space="0" w:color="333333"/>
            <w:left w:val="single" w:sz="8" w:space="0" w:color="333333"/>
            <w:bottom w:val="single" w:sz="8" w:space="0" w:color="333333"/>
            <w:right w:val="single" w:sz="8" w:space="0" w:color="333333"/>
            <w:insideH w:val="none"/>
            <w:insideV w:val="none"/>
        </w:tblBorders>
    ''')
    tblPr.append(tblBorders)
    
    # Set cell width to 6.5 inches (9360 dxa)
    tcPr = cell._tc.get_or_add_tcPr()
    tcW = parse_xml(f'<w:tcW {nsdecls("w")} w:w="9360" w:type="dxa"/>')
    tcPr.append(tcW)
    
    # Cell margins (padding: top 6pt, bottom 6pt, left 10pt, right 10pt)
    tcMar = parse_xml(f'''
        <w:tcMar {nsdecls("w")}>
            <w:top w:w="120" w:type="dxa"/>
            <w:bottom w:w="120" w:type="dxa"/>
            <w:left w:w="200" w:type="dxa"/>
            <w:right w:w="200" w:type="dxa"/>
        </w:tcMar>
    ''')
    tcPr.append(tcMar)
    
    # Light subtle shading for header area or whole box
    # Leave clean white for pristine academic appearance
    
    # Row properties: cantSplit
    trPr = tbl.rows[0]._tr.get_or_add_trPr()
    trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
    
    # First paragraph in cell: Input
    p_in = cell.paragraphs[0]
    p_in.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_in.paragraph_format.space_before = Pt(4)
    p_in.paragraph_format.space_after = Pt(2)
    p_in.paragraph_format.line_spacing = 1.15
    r_in_lbl = p_in.add_run("Input:  ")
    r_in_lbl.font.name = "Times New Roman"
    r_in_lbl.font.size = Pt(10)
    r_in_lbl.bold = True
    r_in_val = p_in.add_run(input_text)
    r_in_val.font.name = "Times New Roman"
    r_in_val.font.size = Pt(10)
    
    # Output paragraph
    p_out = cell.add_paragraph()
    p_out.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_out.paragraph_format.space_before = Pt(2)
    p_out.paragraph_format.space_after = Pt(6)
    p_out.paragraph_format.line_spacing = 1.15
    
    # Add bottom border to Output paragraph as a horizontal divider
    pPr_out = p_out._p.get_or_add_pPr()
    pBdr = parse_xml(f'''
        <w:pBdr {nsdecls("w")}>
            <w:bottom w:val="single" w:sz="6" w:space="6" w:color="888888"/>
        </w:pBdr>
    ''')
    pPr_out.append(pBdr)
    
    r_out_lbl = p_out.add_run("Output: ")
    r_out_lbl.font.name = "Times New Roman"
    r_out_lbl.font.size = Pt(10)
    r_out_lbl.bold = True
    r_out_val = p_out.add_run(output_text)
    r_out_val.font.name = "Times New Roman"
    r_out_val.font.size = Pt(10)
    
    # Numbered code lines
    for line_num, indent_lvl, code_txt in code_lines:
        p_line = cell.add_paragraph()
        add_pseudocode_line(p_line, line_num, code_txt, indent_lvl)
        
    return tbl

def main():
    src_path = r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_CH8_CH9_CONCLUSION_CORRECTED.docx'
    dst_path = r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_REFERENCES_APPENDIX_A_CORRECTED.docx'
    
    doc = docx.Document(src_path)
    body = doc._body._body
    
    # 1. Identify REFERENCES and verify entry 13
    ref_idx = None
    for i, el in enumerate(body):
        tag = el.tag.split('}')[-1]
        if tag == 'p':
            p_text = docx.text.paragraph.Paragraph(el, doc).text.strip()
            if p_text == "REFERENCES":
                ref_idx = i
                break
                
    print(f"Found REFERENCES at element index: {ref_idx}")
    
    # Verify entries following REFERENCES
    entry_13_idx = None
    for i in range(ref_idx + 1, ref_idx + 15):
        el = body[i]
        tag = el.tag.split('}')[-1]
        if tag == 'p':
            txt = docx.text.paragraph.Paragraph(el, doc).text.strip()
            if "Sanjana" in txt:
                entry_13_idx = i
                print(f"Found user reference at index {i}: {txt[:80]}")
                break
                
    if entry_13_idx is None:
        raise ValueError("Could not find reference entry containing user name!")
        
    # Remove ONLY entry 13
    el_to_remove = body[entry_13_idx]
    body.remove(el_to_remove)
    print(f"Successfully removed reference entry with user name at index {entry_13_idx}")
    
    # 2. Identify Appendix A range
    # Now that entry 13 is removed, find APPENDIX-A
    app_a_start_idx = None
    app_b_start_idx = None
    for i, el in enumerate(body):
        tag = el.tag.split('}')[-1]
        if tag == 'p':
            txt = docx.text.paragraph.Paragraph(el, doc).text.strip()
            if txt.startswith("APPENDIX-A") or "APPENDIX-A" in txt:
                if app_a_start_idx is None:
                    app_a_start_idx = i
            elif txt.startswith("APPENDIX-B") or "APPENDIX-B" in txt:
                if app_b_start_idx is None:
                    app_b_start_idx = i
                    break
                    
    print(f"Appendix A range to replace: {app_a_start_idx} to {app_b_start_idx} (count={app_b_start_idx - app_a_start_idx})")
    
    # Build replacement elements for Appendix A in a temp doc
    temp_doc = docx.Document()
    
    # Heading 1: APPENDIX-A\nPSEUDOCODE with pageBreakBefore
    p_app_h1 = temp_doc.add_paragraph(style='Heading 1')
    p_app_h1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_app_h1.paragraph_format.space_before = Pt(12)
    p_app_h1.paragraph_format.space_after = Pt(6)
    p_app_h1.paragraph_format.line_spacing = 1.15
    
    # Add pageBreakBefore
    pPr = p_app_h1._p.get_or_add_pPr()
    pPr.append(parse_xml(f'<w:pageBreakBefore {nsdecls("w")}/>'))
    
    r_h1_1 = p_app_h1.add_run("APPENDIX-A\n")
    r_h1_1.font.name = "Times New Roman"
    r_h1_1.font.size = Pt(16)
    r_h1_1.bold = True
    r_h1_1.font.color.rgb = RGBColor(0, 0, 0)
    
    r_h1_2 = p_app_h1.add_run("PSEUDOCODE")
    r_h1_2.font.name = "Times New Roman"
    r_h1_2.font.size = Pt(16)
    r_h1_2.bold = True
    r_h1_2.font.color.rgb = RGBColor(0, 0, 0)
    
    # Introductory paragraph
    p_intro = create_p(
        temp_doc,
        "This appendix gives the pseudocode of the main procedures described in Chapter 6. These include: Algorithm A.1 for multi-stage pre-inference vision validation and quality gating; Algorithm A.2 for post-hoc Platt temperature scaling and dual uncertainty estimation; and Algorithm A.3 for local cryptographic SHA-256 audit ledger mining and non-repudiation.",
        style='Normal',
        align=WD_ALIGN_PARAGRAPH.JUSTIFY,
        space_before_pt=6,
        space_after_pt=12,
        line_spacing=1.5,
        font_size_pt=12
    )
    
    # Algorithm A.1
    p_a1_title = create_p(
        temp_doc,
        "Algorithm A.1: Multi-Stage Pre-Inference Vision Validation Gateway",
        style='Heading 2',
        align=WD_ALIGN_PARAGRAPH.LEFT,
        space_before_pt=12,
        space_after_pt=4,
        line_spacing=1.15,
        bold=True,
        font_size_pt=13
    )
    
    a1_code = [
        (1, 0, "(W, H) ← GetDimensions(I_raw)"),
        (2, 0, "if W < 64 or H < 64 then"),
        (3, 1, "return (REJECTED, null, \"Image resolution below 64x64 minimum threshold\")"),
        (4, 0, "end if"),
        (5, 0, "I_gray ← ConvertToGrayscale(I_raw)"),
        (6, 0, "L ← Convolve2D(I_gray, Kernel = [[0, 1, 0], [1, -4, 1], [0, 1, 0]])"),
        (7, 0, "σ²_Laplacian ← Variance(L) / (255.0 × 255.0)"),
        (8, 0, "if σ²_Laplacian < 0.00015 then"),
        (9, 1, "return (REJECTED, null, \"Image focus blur detected (variance < 0.00015)\")"),
        (10, 0, "end if"),
        (11, 0, "I_hsv ← ConvertToHSV(I_raw)"),
        (12, 0, "FoliarMask ← (I_hsv.H ∈ [25, 95]) or (I_hsv.H ∈ [10, 25] and I_hsv.S > 0.20)"),
        (13, 0, "FoliarRatio ← CountNonZero(FoliarMask) / (W × H)"),
        (14, 0, "if FoliarRatio < 0.15 then"),
        (15, 1, "return (REJECTED, null, \"Insufficient plant foliage detected (< 15%)\")"),
        (16, 0, "end if"),
        (17, 0, "return (VALID, I_gray, \"Validation Passed\")")
    ]
    tbl_a1 = build_algorithm_box(
        temp_doc,
        "A1",
        "Algorithm A.1: Multi-Stage Pre-Inference Vision Validation Gateway",
        "Raw input image buffer I_raw, minimum resolution threshold (64×64), blur variance threshold (0.00015), foliar coverage threshold (15%)",
        "Boolean validation status (VALID / REJECTED), Grayscale tensor I_gray, Rejection advisory note",
        a1_code
    )
    
    p_sep1 = create_p(temp_doc, "", style='Normal', space_before_pt=0, space_after_pt=12, line_spacing=1.0)
    
    # Algorithm A.2
    p_a2_title = create_p(
        temp_doc,
        "Algorithm A.2: Temperature-Scaled Softmax and Dual Uncertainty Gating",
        style='Heading 2',
        align=WD_ALIGN_PARAGRAPH.LEFT,
        space_before_pt=12,
        space_after_pt=4,
        line_spacing=1.15,
        bold=True,
        font_size_pt=13
    )
    
    a2_code = [
        (1, 0, "z_scaled ← z / T*"),
        (2, 0, "for i = 1 to 14 do"),
        (3, 1, "p̂_i ← exp(z_scaled_i) / ∑_{j=1}^{14} exp(z_scaled_j)"),
        (4, 0, "end for"),
        (5, 0, "c_AI ← max(p̂)"),
        (6, 0, "k* ← argmax(p̂)"),
        (7, 0, "H_norm ← - (1 / ln(14)) × ∑_{k=1}^{14} p̂_k × ln(max(p̂_k, 1e-12))"),
        (8, 0, "if c_AI < τ_c or H_norm > τ_H then"),
        (9, 1, "UncertaintyStatus ← UNCERTAIN"),
        (10, 1, "AdvisoryNote ← \"High prediction uncertainty; secondary agronomist verification required\""),
        (11, 0, "else"),
        (12, 1, "UncertaintyStatus ← CONFIDENT"),
        (13, 1, "AdvisoryNote ← \"Calibrated diagnostic confidence\""),
        (14, 0, "end if"),
        (15, 0, "Top3Candidates ← SortDescending(p̂)[0:3]"),
        (16, 0, "return (p̂, k*, c_AI, H_norm, UncertaintyStatus, Top3Candidates)")
    ]
    tbl_a2 = build_algorithm_box(
        temp_doc,
        "A2",
        "Algorithm A.2: Temperature-Scaled Softmax and Dual Uncertainty Gating",
        "Raw model logit vector z ∈ ℝ^14, Learned temperature T* = 0.9075, Confidence threshold τ_c = 0.450, Entropy threshold τ_H = 0.720",
        "Calibrated probability vector p̂, Top class k*, Confidence c_AI, Normalized entropy H_norm, Uncertainty status, Top-3 candidates",
        a2_code
    )
    
    p_sep2 = create_p(temp_doc, "", style='Normal', space_before_pt=0, space_after_pt=12, line_spacing=1.0)
    
    # Algorithm A.3
    p_a3_title = create_p(
        temp_doc,
        "Algorithm A.3: Local Cryptographic Audit Ledger with Proof-of-Work Mining",
        style='Heading 2',
        align=WD_ALIGN_PARAGRAPH.LEFT,
        space_before_pt=12,
        space_after_pt=4,
        line_spacing=1.15,
        bold=True,
        font_size_pt=13
    )
    
    a3_code = [
        (1, 0, "H_image ← SHA256(I_raw)"),
        (2, 0, "Timestamp ← GetCurrentISO8601Time()"),
        (3, 0, "Nonce ← 0"),
        (4, 0, "BlockData ← Concatenate(H_prev, Timestamp, H_image, D, c_AI, AVI_Score)"),
        (5, 0, "loop:"),
        (6, 1, "CandidateHash ← SHA256(BlockData || Nonce)"),
        (7, 1, "if CandidateHash STARTS WITH \"00\" then"),
        (8, 2, "break loop"),
        (9, 1, "end if"),
        (10, 1, "Nonce ← Nonce + 1"),
        (11, 0, "end loop"),
        (12, 0, "B_new ← {Index: NextIndex(), PrevHash: H_prev, Time: Timestamp, ImgHash: H_image, Diagnosis: D, Conf: c_AI, AVI: AVI_Score, Nonce: Nonce, Hash: CandidateHash, AgronomistSignature: null, Status: \"Committed\"}"),
        (13, 0, "ExecuteSQL(\"INSERT INTO ledger_blocks VALUES (?)\", B_new)"),
        (14, 0, "return B_new")
    ]
    tbl_a3 = build_algorithm_box(
        temp_doc,
        "A3",
        "Algorithm A.3: Local Cryptographic Audit Ledger with Proof-of-Work Mining",
        "Previous block hash H_prev, Raw image buffer I_raw, Diagnosis D, Confidence c_AI, AVI Score, Difficulty prefix \"00\"",
        "Cryptographically mined and verified block B_new committed to local SQLite ledger",
        a3_code
    )

    # Sequence of elements to insert
    replacement_elements = [
        p_app_h1._p,
        p_intro._p,
        p_a1_title._p,
        tbl_a1._tbl,
        p_sep1._p,
        p_a2_title._p,
        tbl_a2._tbl,
        p_sep2._p,
        p_a3_title._p,
        tbl_a3._tbl
    ]
    
    # Remove existing Appendix A elements from body
    # They are between app_a_start_idx and app_b_start_idx
    num_to_remove = app_b_start_idx - app_a_start_idx
    ref_b_element = body[app_b_start_idx]
    
    for _ in range(num_to_remove):
        el_rem = body[app_a_start_idx]
        body.remove(el_rem)
        
    # Insert new elements before ref_b_element
    for repl in replacement_elements:
        body.insert(body.index(ref_b_element), repl)
        
    doc.save(dst_path)
    print(f"Successfully generated {dst_path}")

if __name__ == '__main__':
    main()
