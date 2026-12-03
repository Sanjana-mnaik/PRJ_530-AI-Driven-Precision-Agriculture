import os
import sys
import docx
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

def create_part_b():
    output_docx = os.path.abspath('FINALREPORT/PART-B_KRISHIAI_FINAL.docx')
    print(f"Generating Part B: {output_docx}")
    
    doc = Document()
    
    # -------------------------------------------------------------
    # SECTION SETUP (Page Margins & Size - Matching Friend's Part B)
    # -------------------------------------------------------------
    sec = doc.sections[0]
    sec.page_width = Inches(8.27)   # A4 Width: 210 mm = 8.27 in (595.45 pt)
    sec.page_height = Inches(11.69) # A4 Height: 297 mm = 11.69 in (841.7 pt)
    sec.top_margin = Inches(1.0)    # 72 pt
    sec.bottom_margin = Inches(1.0) # 72 pt
    sec.left_margin = Inches(1.25)  # 90 pt (Binding margin)
    sec.right_margin = Inches(1.0)  # 72 pt
    sec.different_first_page_header_footer = False
    
    # Configure Roman numeral pagination starting at v (5)
    pgNumType = parse_xml(r'<w:pgNumType %s w:fmt="lowerRoman" w:start="5"/>' % nsdecls('w'))
    sec._sectPr.append(pgNumType)
    
    # -------------------------------------------------------------
    # HEADER & FOOTER SETUP (Exact XML Matching Friend's Report)
    # -------------------------------------------------------------
    # Header: Right-aligned, Italic 10.5 pt with bottom border
    header_p = sec.header.paragraphs[0]
    header_p.text = ""
    header_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    pPr = header_p._p.get_or_add_pPr()
    pBdr = parse_xml(r'<w:pBdr %s><w:bottom w:val="single" w:sz="18" w:space="4" w:color="000000"/></w:pBdr>' % nsdecls('w'))
    pPr.append(pBdr)
    r_head = header_p.add_run("AI-Driven Precision Agriculture System for Crop Health Monitoring (KrishiAI)")
    r_head.font.name = "Times New Roman"
    r_head.font.size = Pt(10.5)
    r_head.font.italic = True
    
    # Footer: Left institution text, tab, dynamic PAGE field, with top border
    footer_p = sec.footer.paragraphs[0]
    footer_p.text = ""
    footer_p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    f_pPr = footer_p._p.get_or_add_pPr()
    f_pBdr = parse_xml(r'<w:pBdr %s><w:top w:val="single" w:sz="18" w:space="4" w:color="000000"/></w:pBdr>' % nsdecls('w'))
    f_pPr.append(f_pBdr)
    
    # Right-aligned tab at pos 8670
    tabs_elm = parse_xml(r'<w:tabs %s><w:tab w:val="right" w:pos="8670"/></w:tabs>' % nsdecls('w'))
    f_pPr.append(tabs_elm)
    
    r_foot1 = footer_p.add_run("Presidency School of Computer Science and Engineering, Presidency University.\t")
    r_foot1.font.name = "Times New Roman"
    r_foot1.font.size = Pt(10)
    
    # Dynamic PAGE field XML
    runs_xml = [
        r'<w:r %s><w:fldChar w:fldCharType="begin"/></w:r>' % nsdecls('w'),
        r'<w:r %s><w:instrText xml:space="preserve">PAGE</w:instrText></w:r>' % nsdecls('w'),
        r'<w:r %s><w:fldChar w:fldCharType="separate"/></w:r>' % nsdecls('w'),
        r'<w:r %s><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:sz w:val="20"/></w:rPr><w:t>v</w:t></w:r>' % nsdecls('w'),
        r'<w:r %s><w:rPr><w:sz w:val="20"/></w:rPr><w:fldChar w:fldCharType="end"/></w:r>' % nsdecls('w')
    ]
    for r_xml in runs_xml:
        footer_p._p.append(parse_xml(r_xml))
        
    # Configure default style
    doc.styles['Normal'].font.name = 'Times New Roman'
    doc.styles['Normal'].font.size = Pt(12)
    doc.styles['Normal'].paragraph_format.line_spacing = 1.5
    doc.styles['Normal'].paragraph_format.space_after = Pt(10)

    # Helper functions
    def add_page_heading(title, page_break=True):
        if page_break:
            p_break = doc.add_paragraph()
            p_break.paragraph_format.space_before = Pt(0)
            p_break.paragraph_format.space_after = Pt(0)
            r = p_break.add_run()
            r.add_break(docx.enum.text.WD_BREAK.PAGE)
            
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(14)
        p.paragraph_format.line_spacing = 1.5
        r = p.add_run(title)
        r.font.name = "Times New Roman"
        r.font.size = Pt(18)
        r.font.bold = True
        return p

    def add_body_p(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(10)
        p.paragraph_format.line_spacing = 1.5
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)
        return p

    def format_table(tbl, headers, data, col_widths=None, alignments=None):
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        
        # Style header row
        hdr_cells = tbl.rows[0].cells
        for idx, title in enumerate(headers):
            cell = hdr_cells[idx]
            cell.text = title
            cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER if not alignments or alignments[idx] == 'C' else WD_ALIGN_PARAGRAPH.LEFT
            cell.paragraphs[0].paragraph_format.space_before = Pt(3)
            cell.paragraphs[0].paragraph_format.space_after = Pt(3)
            cell.paragraphs[0].paragraph_format.line_spacing = 1.15
            run = cell.paragraphs[0].runs[0]
            run.font.name = "Times New Roman"
            run.font.size = Pt(10.5)
            run.font.bold = True
            
            # Header shading EFEFEF
            shading = parse_xml(r'<w:shd %s w:fill="EFEFEF"/>' % nsdecls('w'))
            cell._tc.get_or_add_tcPr().append(shading)
            
        # Add data rows
        for row_idx, row_data in enumerate(data):
            row_cells = tbl.rows[row_idx + 1].cells
            for col_idx, val in enumerate(row_data):
                cell = row_cells[col_idx]
                cell.text = str(val)
                align = alignments[col_idx] if alignments else ('L' if col_idx > 0 else 'C')
                cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER if align == 'C' else (WD_ALIGN_PARAGRAPH.RIGHT if align == 'R' else WD_ALIGN_PARAGRAPH.LEFT)
                cell.paragraphs[0].paragraph_format.space_before = Pt(2)
                cell.paragraphs[0].paragraph_format.space_after = Pt(2)
                cell.paragraphs[0].paragraph_format.line_spacing = 1.15
                if cell.paragraphs[0].runs:
                    run = cell.paragraphs[0].runs[0]
                    run.font.name = "Times New Roman"
                    run.font.size = Pt(10.5)
                    
        # Apply borders
        tblBorders = parse_xml(
            r'<w:tblBorders %s>'
            r'  <w:top w:val="single" w:sz="6" w:space="0" w:color="CCCCCC"/>'
            r'  <w:left w:val="single" w:sz="6" w:space="0" w:color="CCCCCC"/>'
            r'  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="CCCCCC"/>'
            r'  <w:right w:val="single" w:sz="6" w:space="0" w:color="CCCCCC"/>'
            r'  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="E0E0E0"/>'
            r'  <w:insideV w:val="single" w:sz="4" w:space="0" w:color="E0E0E0"/>'
            r'</w:tblBorders>' % nsdecls('w')
        )
        tbl._tbl.tblPr.append(tblBorders)
        
        # Apply column widths if provided
        if col_widths:
            for row in tbl.rows:
                for idx, width in enumerate(col_widths):
                    row.cells[idx].width = Inches(width)

    # =============================================================
    # 1. ABSTRACT (Page v)
    # =============================================================
    add_page_heading("ABSTRACT", page_break=False)
    
    add_body_p(
        "Crop foliar pathogens—encompassing fungal, bacterial, and viral infections—routinely inflict devastating harvest losses "
        "estimated between 20% and 40% across staple agricultural crops, critically undermining smallholder rural livelihoods and global "
        "food security. Smallholder farmers face acute diagnostic latency: university pathologists and extension agronomists are geographically "
        "concentrated in urban centers, requiring days or weeks for expert field inspections. In the interim, ambiguous foliar symptoms "
        "prompt farmers to resort to unguided chemical pesticide applications that accelerate pathogen resistance, pollute aquifers, and "
        "inflate farm debt without arresting crop loss. This project designs, implements, and empirically validates KrishiAI, an integrated, "
        "full-stack precision agriculture and crop foliar disease diagnosis platform engineered to provide sub-second edge diagnosis and "
        "verifiable decision support. KrishiAI operates strictly on genuine leaf photographs sourced from the peer-reviewed PlantVillage "
        "open-access repository, implementing an uncompromising zero-synthetic-image policy with mathematically verified zero duplicate "
        "data leakage across training, validation, and held-out test splits. The vision core is anchored on a PyTorch MobileNetV2 deep "
        "convolutional neural network utilizing inverted residual blocks and depthwise separable convolutions across 14 target pathology "
        "and healthy classes spanning five staple crops (Corn, Grape, Pepper, Potato, Tomato). Prior to inference, an automated multi-stage "
        "validation gateway evaluates resolution (≥ 64×64), Laplacian focus blur variance (σ²_Laplacian ≥ 0.00015), and HSV foliar pigmentation "
        "(≥ 15%) to reject blurred or non-plant inputs. The application pairs unconstrained multi-class prediction with an intelligent crop "
        "conflict auditing engine and logs all diagnostics to a local SHA-256 hash-chained tamper-evident audit ledger with Proof-of-Work nonces."
    )
    
    add_body_p(
        "Rigorous empirical evaluation of the active inference pipeline across three operational regimes demonstrates: "
        "(1) 98.00% accuracy (97.99% Macro F1, 343/350 correct) on held-out controlled laboratory benchmark photographs (PlantVillage); "
        "(2) 46.67% unrestricted accuracy (44.52% Macro F1) and 66.67% crop-conditioned accuracy on external in-the-wild field test images "
        "(PlantDoc, n = 90); and (3) 77.27% accuracy on an exploratory smartphone ambient field probe (n = 22). Crucially, the smartphone "
        "probe exposed an empirical confidence inversion wherein misclassified field images exhibited a higher average uncalibrated softmax "
        "confidence (90.76%) than correct predictions (89.67%), proving that raw neural network outputs cannot be deployed without safeguards. "
        "On the held-out validation distribution, post-hoc temperature scaling (T* = 0.9075) improved probability calibration, reducing "
        "validation Expected Calibration Error (ECE) from 0.9821% to 0.9407%, Negative Log-Likelihood (NLL) from 0.040062 to 0.037789, and "
        "Brier score from 0.020168 to 0.019578. Out-of-distribution uncertainty screening combines normalized predictive Shannon entropy "
        "(H_norm > 0.72) and Maximum Softmax Probability (c_AI < 45.0%) to trigger cautious advisory warnings when inputs are ambiguous. To support "
        "farm management without making unsubstantiated harvest assertions, KrishiAI computes an Agronomic Vulnerability Index (AVI, 0–100) "
        "combining FAO/ICAR foliar severity scaling, phenological growth stage multipliers, microclimatic stressors, and mitigation credits into "
        "transparent risk bands (Minimal, Moderate, High, Severe). The platform incorporates an authenticated agronomist expert review workflow, "
        "and the complete application successfully passed all 82 automated system unit, integration, and security regression tests with a 100% pass rate.\n\n"
        "Keywords: Precision Agriculture, Foliar Pathology, MobileNetV2, Temperature Scaling, Expected Calibration Error, PlantVillage, PlantDoc, Blockchain Provenance."
    )

    # =============================================================
    # 2. TABLE OF CONTENTS (Pages vi – vii)
    # =============================================================
    add_page_heading("TABLE OF CONTENTS")
    
    t2_headers = ["CHAPTER NO", "TITLE", "PAGE NO"]
    t2_data = [
        ["", "ABSTRACT", "v"],
        ["", "TABLE OF CONTENTS", "vii"],
        ["", "LIST OF TABLES", "ix"],
        ["", "LIST OF FIGURES", "x"],
        ["", "ABBREVIATIONS", "xi"],
        ["CHAPTER 1", "1. INTRODUCTION\n   1.1 Background and Agricultural Context\n   1.2 Scope and Technical Boundaries\n   1.3 Problem Statement\n   1.4 Objectives and Methodology Overview\n   1.5 Organization of the Report", "1"],
        ["CHAPTER 2", "2. LITERATURE SURVEY\n   2.1 Foundational Foliar Pathology & Deep Learning Architectures\n   2.2 Domain Shift, Probability Calibration & Out-of-Distribution Gating\n   2.3 Botanical Epidemiological Modeling & Cryptographic Provenance", "5"],
        ["CHAPTER 3", "3. RESEARCH GAPS OF EXISTING METHODS\n   3.1 Lab vs. Field Domain Shift & Confidence Inversion\n   3.2 Black-Box Ungated Inference, Silent Slicing & Fabricated Yield Claims\n   3.3 Lack of Tamper-Evident Provenance & Summary of Identified Gaps", "8"],
        ["CHAPTER 4", "4. PROPOSED METHODOLOGY\n   4.1 Methodology Outline and Technology Stack\n   4.2 Proposed System Architecture\n   4.3 Deep Inference Core, Temperature Calibration & Uncertainty Gating\n   4.4 Crop Conflict Auditing & Agronomic Vulnerability Pipeline\n   4.5 Security Engine, Cryptographic Integrity & Agronomist Review", "10"],
        ["CHAPTER 5", "5. OBJECTIVES\n   5.1 Primary and Technical Sub-Objectives\n   5.2 Objective-to-Module Traceability Matrix", "15"],
        ["CHAPTER 6", "6. SYSTEM DESIGN & IMPLEMENTATION\n   6.1 Module-Wise Implementation Details\n   6.2 Mathematical Formulations and Core Equations\n   6.3 Full-Stack Frontend UI Architecture", "17"],
        ["CHAPTER 7", "7. TIMELINE FOR EXECUTION OF PROJECT (GANTT CHART)\n   7.1 Phased Schedule and Work Breakdown Structure\n   7.2 Project Gantt Chart and Milestone Deliverables", "21"],
        ["CHAPTER 8", "8. OUTCOMES\n   8.1 Technical Deliverables and Quantitative Gains\n   8.2 Mapping with Sustainable Development Goals (SDGs)\n   8.3 Real-World Smallholder Applicability & Field Boundaries", "23"],
        ["CHAPTER 9", "9. RESULTS AND DISCUSSIONS\n   9.1 Experimental Setup and Performance Metrics\n   9.2 Three-Regime Empirical Diagnostic Evaluation\n   9.3 Post-Hoc Temperature Calibration & Gating Verification", "25"],
        ["", "CONCLUSION AND FUTURE WORK", "30"],
        ["", "REFERENCES", "32"],
        ["", "APPENDIX-A: PSEUDOCODE", "33"],
        ["", "APPENDIX-B: SCREENSHOTS", "35"],
        ["", "APPENDIX-C: ENCLOSURES", "42"]
    ]
    t2 = doc.add_table(rows=len(t2_data)+1, cols=3)
    format_table(t2, t2_headers, t2_data, [1.2, 4.0, 0.8], ['C', 'L', 'C'])

    # =============================================================
    # 3. LIST OF TABLES (Page viii)
    # =============================================================
    add_page_heading("LIST OF TABLES")
    
    t3_headers = ["Sl. No.", "Table Name", "Table Caption", "Page No."]
    t3_data = [
        ["1", "Table 1.1", "Contribution Mapping Across Report Chapters", "3"],
        ["2", "Table 2.1", "Summary of Reviewed Literature and Agricultural AI Studies", "6"],
        ["3", "Table 3.1", "Summary of Research Gaps and Proposed KrishiAI Resolutions", "9"],
        ["4", "Table 4.1", "Software and Hardware Stack Used in KrishiAI", "10"],
        ["5", "Table 4.2", "Security and Integrity Verification Pipeline Functions", "13"],
        ["6", "Table 5.1", "Traceability Matrix Mapping Objectives to Source Modules", "16"],
        ["7", "Table 6.1", "REST API Endpoint Specification in Flask Backend", "18"],
        ["8", "Table 6.2", "Frontend UI State and Component Mapping", "20"],
        ["9", "Table 7.1", "20-Week Work Breakdown Structure (WBS) and Milestones", "21"],
        ["10", "Table 8.1", "Mapping of Project Outcomes to UN Sustainable Development Goals", "23"],
        ["11", "Table 9.1", "Per-Class Performance Metrics (Precision, Recall, F1) on 350 Held-Out Real Photographs", "25"],
        ["12", "Table 9.2", "Three-Regime Empirical Benchmark Comparison", "26"],
        ["13", "Table 9.3", "Validation Set Calibration Comparison", "27"],
        ["14", "Table 9.4", "Out-of-Distribution Gating Matrix", "28"],
        ["15", "Table 9.5", "Automated Software Test Suite Execution Summary", "28"],
        ["16", "Table C.1", "Summary of Project Enclosures and Verification Artifacts", "43"]
    ]
    t3 = doc.add_table(rows=len(t3_data)+1, cols=4)
    format_table(t3, t3_headers, t3_data, [0.6, 1.1, 3.5, 0.8], ['C', 'C', 'L', 'C'])

    # =============================================================
    # 4. LIST OF FIGURES (Page ix)
    # =============================================================
    add_page_heading("LIST OF FIGURES")
    
    t4_headers = ["Sl. No.", "Figure Name", "Figure Caption", "Page No."]
    t4_data = [
        ["1", "Figure 4.1", "Proposed Full-Stack System Architecture of KrishiAI", "11"],
        ["2", "Figure 4.2", "End-to-End Foliar Pathology Diagnostic and Verification Workflow", "13"],
        ["3", "Figure 6.1", "MobileNetV2 Inverted Residual Architecture and Foliar Feature Extraction Flow", "17"],
        ["4", "Figure 7.1", "20-Week Project Execution Gantt Chart Across Five Phases", "21"],
        ["5", "Figure 9.1", "Empirical Calibration Reliability Diagram (Optimal Temperature T* = 0.9075)", "27"],
        ["6", "Figure 9.2", "Three-Regime Domain Shift & Evaluation Analytics", "28"],
        ["7", "Figure B.1", "Application Home / Landing Dashboard Screen", "35"],
        ["8", "Figure B.2", "In-Browser WebRTC Camera Stream and Image Upload Interface", "36"],
        ["9", "Figure B.3", "Diagnostic Result and Calibrated Confidence Display", "37"],
        ["10", "Figure B.4", "Evidence-Based Agronomic Management Guidance & PPE Safety", "38"],
        ["11", "Figure B.5", "Authenticated Agronomist Expert Review Interface", "39"],
        ["12", "Figure B.6", "Cryptographic Blockchain Audit Ledger Explorer", "39"],
        ["13", "Figure B.7", "Farmer Diagnostic History and Field Longitudinal Tracking", "40"],
        ["14", "Figure B.8", "Administrative Telemetry and System Health Console", "41"],
        ["15", "Figure C.1", "Official NCDTE-26 Conference Acceptance Notification (Paper ID: TR1013)", "42"],
        ["16", "Figure C.2", "Institutional Similarity Index / Plagiarism Screening Report (4.0% Overall Similarity)", "43"],
        ["17", "Figure C.3", "Mapping of KrishiAI with United Nations Sustainable Development Goals (SDGs)", "44"]
    ]
    t4 = doc.add_table(rows=len(t4_data)+1, cols=4)
    format_table(t4, t4_headers, t4_data, [0.6, 1.1, 3.5, 0.8], ['C', 'C', 'L', 'C'])

    # =============================================================
    # 5. ABBREVIATIONS (Pages x – xi)
    # =============================================================
    add_page_heading("ABBREVIATIONS")
    
    t5_headers = ["Abbreviation", "Full Form"]
    t5_data = [
        ["AI", "Artificial Intelligence"],
        ["API", "Application Programming Interface"],
        ["AUC-ROC", "Area Under the Receiver Operating Characteristic Curve"],
        ["AVI", "Agronomic Vulnerability Index"],
        ["CC BY-SA", "Creative Commons Attribution-ShareAlike"],
        ["CLAHE", "Contrast Limited Adaptive Histogram Equalization"],
        ["CLI", "Command-Line Interface"],
        ["CNN", "Convolutional Neural Network"],
        ["CPU", "Central Processing Unit"],
        ["CSV", "Comma-Separated Values"],
        ["CV", "Computer Vision / Cross-Validation"],
        ["ECE", "Expected Calibration Error"],
        ["EIL", "Economic Injury Level"],
        ["ET", "Economic Threshold"],
        ["FAO", "Food and Agriculture Organization of the United Nations"],
        ["FLOPs", "Floating-Point Operations"],
        ["FN", "False Negative"],
        ["FP", "False Positive"],
        ["FPR", "False Positive Rate"],
        ["GPU", "Graphics Processing Unit"],
        ["GUI", "Graphical User Interface"],
        ["HSV", "Hue, Saturation, Value (Color Model)"],
        ["HTML", "HyperText Markup Language"],
        ["ICAR", "Indian Council of Agricultural Research"],
        ["IEEE", "Institute of Electrical and Electronics Engineers"],
        ["IoT", "Internet of Things"],
        ["IPM", "Integrated Pest Management"],
        ["JPEG", "Joint Photographic Experts Group"],
        ["JSON", "JavaScript Object Notation"],
        ["KVK", "Krishi Vigyan Kendra (Agricultural Science Centre)"],
        ["L-BFGS", "Limited-memory Broyden–Fletcher–Goldfarb–Shanno Algorithm"],
        ["ML", "Machine Learning"],
        ["MobileNetV2", "Mobile Neural Network Version 2"],
        ["MSP", "Maximum Softmax Probability"],
        ["NLL", "Negative Log-Likelihood"],
        ["OOD", "Out-of-Distribution"],
        ["ORM", "Object-Relational Mapping"],
        ["PHI", "Pre-Harvest Interval"],
        ["PIL", "Python Imaging Library (Pillow)"],
        ["PNG", "Portable Network Graphics"],
        ["PoW", "Proof of Work"],
        ["PPE", "Personal Protective Equipment"],
        ["PyTorch", "Python Torch Deep Learning Framework"],
        ["RBAC", "Role-Based Access Control"],
        ["ReLU", "Rectified Linear Unit"],
        ["REST", "Representational State Transfer"],
        ["RGB", "Red, Green, Blue (Color Model)"],
        ["ROC", "Receiver Operating Characteristic"],
        ["SDG", "Sustainable Development Goal"],
        ["SGD", "Stochastic Gradient Descent"],
        ["SHA-256", "Secure Hash Algorithm (256-bit)"],
        ["SQLite", "Structured Query Language Lite"],
        ["SSL", "Secure Sockets Layer"],
        ["TLS", "Transport Layer Security"],
        ["WebRTC", "Web Real-Time Communication"]
    ]
    t5 = doc.add_table(rows=len(t5_data)+1, cols=2)
    format_table(t5, t5_headers, t5_data, [1.5, 4.5], ['L', 'L'])

    doc.save(output_docx)
    print(f"Successfully generated: {output_docx}")

if __name__ == '__main__':
    create_part_b()
