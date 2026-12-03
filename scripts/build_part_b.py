import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
import os

def create_part_b_krishiai():
    src_path = 'FINALREPORT/PART-B.docx'
    dst_path = 'PART-B_KRISHIAI_FINAL.docx'
    
    doc = docx.Document(src_path)
    
    # -------------------------------------------------------------
    # 1. ABSTRACT
    # -------------------------------------------------------------
    # P0 is "Abstract" heading (Times New Roman, 20pt, Bold, Centered)
    # P1 is empty
    # P2 is Paragraph 1
    # P3 is empty
    # P4 is Paragraph 2
    
    abstract_p1 = (
        "This project presents KrishiAI, an integrated, full-stack precision agriculture and crop foliar disease "
        "diagnosis platform engineered to address smallholder agricultural productivity loss, diagnostic latency, and "
        "unverified chemical interventions. KrishiAI operates strictly on genuine leaf photographs sourced from the "
        "peer-reviewed PlantVillage open-access repository, implementing a zero-synthetic-image policy with mathematically "
        "verified zero duplicate data leakage across partitions. The vision architecture is anchored on a PyTorch "
        "MobileNetV2 deep convolutional neural network utilizing inverted residual blocks and depthwise separable "
        "convolutions for edge-friendly inference across 14 target pathology and healthy classes spanning five staple "
        "agricultural crops (Corn, Grape, Pepper, Potato, and Tomato). Prior to model inference, an automated multi-stage "
        "pre-inference validation pipeline evaluates image resolution (minimum 64×64 pixels), Laplacian focus blur variance "
        "(σ²_Laplacian ≥ 0.00015), and HSV foliar pigmentation ratio (≥ 15%) to reject unreadable, blurred, or non-plant "
        "inputs. Unconstrained multi-class prediction eliminates artificial confidence slicing, and an intelligent crop "
        "conflict auditing engine flags discrepancies between user-selected crops and visual leaf morphology. The system "
        "backend is implemented in Python Flask with SQLite and features a local SHA-256 hash-chained tamper-evident audit "
        "ledger with Proof-of-Work nonces for verifiable diagnostic provenance."
    )
    
    abstract_p2 = (
        "Rigorous empirical evaluation of the active inference pipeline across three distinct operational regimes demonstrates: "
        "(1) 98.00% accuracy (97.99% Macro F1, 343/350 correct) on held-out controlled laboratory benchmark images (PlantVillage); "
        "(2) 46.67% unrestricted accuracy (44.52% Macro F1) and 66.67% crop-conditioned accuracy on external in-the-wild field "
        "test images (PlantDoc, n = 90); and (3) 77.27% accuracy on an exploratory smartphone ambient field probe (n = 22). "
        "Crucially, the exploratory smartphone probe exposed an empirical confidence inversion where misclassified field images "
        "exhibited a higher average uncalibrated softmax confidence (90.76%) than correct predictions (89.67%), underscoring the "
        "critical necessity for multi-tier uncertainty gating. On the held-out validation distribution, post-hoc temperature "
        "scaling (T* = 0.9075) improved probability calibration, reducing validation Expected Calibration Error (ECE) from 0.9821% "
        "to 0.9407%, Negative Log-Likelihood (NLL) from 0.040062 to 0.037789, and Brier score from 0.020168 to 0.019578. "
        "Out-of-distribution uncertainty screening combines normalized predictive Shannon entropy (H_norm > 0.72) and Maximum "
        "Softmax Probability (c_AI < 45.0%) to trigger cautious advisory warnings when inputs are ambiguous. To support farm "
        "management without making unsubstantiated harvest assertions, KrishiAI computes an Agronomic Vulnerability Index "
        "(AVI, 0–100) combining FAO/ICAR foliar severity scaling, phenological growth stage multipliers, microclimatic stressors, "
        "and mitigation credits into transparent risk bands (Minimal, Moderate, High, Severe). The platform incorporates an "
        "authenticated agronomist expert review workflow, and the complete application successfully passed all 82 automated system "
        "unit, integration, and security regression tests with a 100% pass rate."
    )
    
    # Update P2
    p2 = doc.paragraphs[2]
    p2.text = ""
    r2 = p2.add_run(abstract_p1)
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(12)
    p2.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p2.paragraph_format.line_spacing = 1.5
    
    # Update P4
    p4 = doc.paragraphs[4]
    p4.text = ""
    r4 = p4.add_run(abstract_p2)
    r4.font.name = "Times New Roman"
    r4.font.size = Pt(12)
    p4.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p4.paragraph_format.line_spacing = 1.5

    # -------------------------------------------------------------
    # 2. TABLE OF CONTENTS (Table 0)
    # -------------------------------------------------------------
    toc_table = doc.tables[0]
    
    # Row 8: Chapter 4 (Proposed Methodology)
    row8_title = (
        "PROPOSED METHODOLOGY\n"
        "3.1 METHODOLOGY OUTLINE \n"
        "3.2 TOOLS, TECHNOLOGIES, PLATFORMS USED \n"
        "3.3 PROPOSED ARCHITECTURE \n"
        "3.4 DATA COLLECTION & PREPROCESSING \n"
        "3.4.1 Data source and composition\n"
        "      3.4.2 Feature selection and structuring \n"
        "      3.4.3 Preprocessing workflow \n"
        "      3.4.4 Foliar Image Augmentation and Normalization\n"
        "      3.4.5 Data splitting and validation strategy \n"
        "3.5 DATA SET DESCRIPTION\n"
        "    3.5.1 Data Acquisition and Understanding\n"
        "    3.5.2 Foliar Feature Engineering & Normalization\n"
        "    3.5.3 Real Image Curation & Zero Leakage Audit\n"
        "3.6 WORKFLOW DIAGRAM\n"
        "3.7 SUMMARY"
    )
    row8_pages = "13\n13\n13\n14\n16\n16\n17\n17\n17\n17\n18\n18\n19\n20\n20\n21"
    
    c8_1 = toc_table.rows[8].cells[1]
    c8_1.text = ""
    r = c8_1.paragraphs[0].add_run(row8_title)
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    
    c8_2 = toc_table.rows[8].cells[2]
    c8_2.text = ""
    r = c8_2.paragraphs[0].add_run(row8_pages)
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    
    # Row 10: Chapter 6 (System Design and Implementation)
    row10_title = (
        "SYSTEM DESIGN AND IMPLEMENTATION\n"
        "4.1 MODULE-WISE IMPLEMENTATION DETAILS \n"
        "     4.1.1 Image Validation & Preprocessing Module\n"
        "     4.1.2 Calibrated Vision & Prediction Engine\n"
        "     4.1.3 MobileNetV2 Architecture & Model Training \n"
        "4.2 ALGORITHMS \n"
        "4.3 SCREENSHOTS\n"
        "4.4 INTEGRATION OF COMPONENTS\n"
        "4.5 SUMMARY"
    )
    row10_pages = "22\n22\n22\n23\n24\n24\n26\n29\n30"
    
    c10_1 = toc_table.rows[10].cells[1]
    c10_1.text = ""
    r = c10_1.paragraphs[0].add_run(row10_title)
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    
    c10_2 = toc_table.rows[10].cells[2]
    c10_2.text = ""
    r = c10_2.paragraphs[0].add_run(row10_pages)
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)

    # -------------------------------------------------------------
    # 3. LIST OF FIGURES
    # -------------------------------------------------------------
    # P32 is heading '       LIST OF FIGURES'
    # Following P32 are empty paragraphs P33 to P56.
    figures_list = [
        ("Figure 6.1", "High-Level System Architecture and Data Communication Flow", "23"),
        ("Figure 6.2", "End-to-End Operational Workflow Diagram", "25"),
        ("Figure B.1", "Application Home / Landing Dashboard Screen", "48"),
        ("Figure B.2", "In-Browser WebRTC Camera Stream and Image Upload Interface", "49"),
        ("Figure B.3", "Diagnostic Result and Calibrated Confidence Display", "50"),
        ("Figure B.4", "Top-3 Differential Candidates and Confidence Breakdown", "51"),
        ("Figure B.5", "Pre-Inference Vision Validation Rejection Alert", "51"),
        ("Figure B.6", "Out-of-Distribution High Entropy Uncertainty Advisory", "52"),
        ("Figure B.7", "Crop Conflict Protocol Notification and Chemical Hold Alert", "53"),
        ("Figure B.8", "Cryptographic Audit Ledger Explorer and Chain Integrity Dashboard", "54"),
    ]
    
    # We populate figures into the existing empty paragraphs P33 onwards
    for idx, (fig_num, fig_title, fig_pg) in enumerate(figures_list):
        p_idx = 33 + idx
        if p_idx < len(doc.paragraphs):
            p = doc.paragraphs[p_idx]
            p.text = ""
            line_str = f"{fig_num:<14} {fig_title:<68} {fig_pg:>5}"
            r = p.add_run(line_str)
            r.font.name = "Times New Roman"
            r.font.size = Pt(11)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_after = Pt(2)

    # -------------------------------------------------------------
    # 4. LIST OF TABLES (Table 1)
    # -------------------------------------------------------------
    table1 = doc.tables[1]
    
    # Clear existing data rows (keep header row 0)
    # The template had 1 data row. We will add rows for all project tables.
    tables_list = [
        ("1", "Table 2.1", "Authoritative Literature Survey Matrix Informing KrishiAI Implementation", "8"),
        ("2", "Table 4.1", "Verified Dataset Partitioning Breakdown Across 14 Foliar Pathology Classes", "15"),
        ("3", "Table 7.1", "Project Execution Milestones, Key Deliverables, and Verification Outputs", "28"),
        ("4", "Table 7.2", "Project Execution Gantt Chart (August 2025 – October 2026)", "29"),
        ("5", "Table 9.1", "Per-Class Performance Metrics on 350 Held-Out Real Test Photographs", "33"),
        ("6", "Table 9.2", "Automated Software Test Suite Execution Breakdown Across Modules", "35"),
        ("7", "Table B.1", "Application Screenshot Catalog and Implementation Mapping", "50"),
        ("8", "Table C.1", "Mapping KrishiAI with United Nations Sustainable Development Goals (SDGs)", "56"),
    ]
    
    # Update row 1 with first entry
    r1 = table1.rows[1]
    for c_idx, val in enumerate(tables_list[0]):
        r1.cells[c_idx].text = ""
        run = r1.cells[c_idx].paragraphs[0].add_run(val)
        run.font.name = "Times New Roman"
        run.font.size = Pt(11)
        r1.cells[c_idx].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx in [0, 1, 3] else WD_ALIGN_PARAGRAPH.LEFT
    
    # Add remaining rows
    for row_data in tables_list[1:]:
        new_row = table1.add_row()
        for c_idx, val in enumerate(row_data):
            cell = new_row.cells[c_idx]
            cell.text = ""
            run = cell.paragraphs[0].add_run(val)
            run.font.name = "Times New Roman"
            run.font.size = Pt(11)
            cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx in [0, 1, 3] else WD_ALIGN_PARAGRAPH.LEFT

    # -------------------------------------------------------------
    # 5. ABBREVIATIONS (Table 2)
    # -------------------------------------------------------------
    table2 = doc.tables[2]
    
    abbreviations = [
        ("AI", "Artificial Intelligence"),
        ("API", "Application Programming Interface"),
        ("AUC-ROC", "Area Under the Receiver Operating Characteristic Curve"),
        ("AVI", "Agronomic Vulnerability Index"),
        ("CC BY-SA", "Creative Commons Attribution-ShareAlike"),
        ("CLAHE", "Contrast Limited Adaptive Histogram Equalization"),
        ("CLI", "Command-Line Interface"),
        ("CNN", "Convolutional Neural Network"),
        ("COTS", "Commercial Off-The-Shelf"),
        ("CPU", "Central Processing Unit"),
        ("CSV", "Comma-Separated Values"),
        ("CV", "Computer Vision / Cross-Validation"),
        ("ECE", "Expected Calibration Error"),
        ("FAO", "Food and Agriculture Organization of the United Nations"),
        ("FN", "False Negative"),
        ("FP", "False Positive"),
        ("FPR", "False Positive Rate"),
        ("GPIO", "General Purpose Input/Output"),
        ("GPU", "Graphics Processing Unit"),
        ("GUI", "Graphical User Interface"),
        ("HSV", "Hue, Saturation, Value (Color Model)"),
        ("HTML", "HyperText Markup Language"),
        ("ICAR", "Indian Council of Agricultural Research"),
        ("IEEE", "Institute of Electrical and Electronics Engineers"),
        ("IoT", "Internet of Things"),
        ("IPM", "Integrated Pest Management"),
        ("JPEG", "Joint Photographic Experts Group"),
        ("JSON", "JavaScript Object Notation"),
        ("KVK", "Krishi Vigyan Kendra (Agricultural Science Centre)"),
        ("L-BFGS", "Limited-memory Broyden–Fletcher–Goldfarb–Shanno Algorithm"),
        ("ML", "Machine Learning"),
        ("MobileNetV2", "Mobile Neural Network Version 2"),
        ("MSP", "Maximum Softmax Probability"),
        ("NLL", "Negative Log-Likelihood"),
        ("OOD", "Out-of-Distribution"),
        ("ORM", "Object-Relational Mapping"),
        ("PHI", "Pre-Harvest Interval"),
        ("PIL", "Python Imaging Library (Pillow)"),
        ("PNG", "Portable Network Graphics"),
        ("PoW", "Proof of Work"),
        ("PPE", "Personal Protective Equipment"),
        ("PyTorch", "Python Torch Deep Learning Framework"),
        ("RBAC", "Role-Based Access Control"),
        ("ReLU", "Rectified Linear Unit"),
        ("REST", "Representational State Transfer"),
        ("RGB", "Red, Green, Blue (Color Model)"),
        ("ROC", "Receiver Operating Characteristic"),
        ("SDG", "Sustainable Development Goal"),
        ("SGD", "Stochastic Gradient Descent"),
        ("SHA-256", "Secure Hash Algorithm (256-bit)"),
        ("SQLite", "Structured Query Language Lite"),
        ("SSL", "Secure Sockets Layer"),
        ("TLS", "Transport Layer Security"),
    ]
    
    # Table 2 has 54 rows (row 0 is header)
    for idx, (abbr, full) in enumerate(abbreviations):
        r_idx = idx + 1
        if r_idx < len(table2.rows):
            row = table2.rows[r_idx]
            # Col 0: Abbr
            row.cells[0].text = ""
            r_abbr = row.cells[0].paragraphs[0].add_run(abbr)
            r_abbr.font.name = "Times New Roman"
            r_abbr.font.size = Pt(11)
            row.cells[0].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.LEFT
            
            # Col 1: Full Form
            row.cells[1].text = ""
            r_full = row.cells[1].paragraphs[0].add_run(full)
            r_full.font.name = "Times New Roman"
            r_full.font.size = Pt(11)
            row.cells[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.LEFT

    # Save to PART-B_KRISHIAI_FINAL.docx
    doc.save(dst_path)
    print(f"Successfully generated {dst_path}")

if __name__ == '__main__':
    create_part_b_krishiai()
