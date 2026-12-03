import docx
import shutil
import os

src_path = r'c:\PRJ-530\FINALREPORT\PART-B_KRISHIAI_FINAL.docx'
dst_path_root = r'c:\PRJ-530\PART-B_CORRECTED.docx'
dst_path_finalreport = r'c:\PRJ-530\FINALREPORT\PART-B_CORRECTED.docx'

# Load original document
doc = docx.Document(src_path)

# ==============================================================================
# 1. ABSTRACT — DO NOT TOUCH
# Paragraphs 0, 1, 2 are 100% untouched.
# ==============================================================================

# ==============================================================================
# 2. TABLE OF CONTENTS — PAGE NUMBERS ONLY (Table 0)
# ==============================================================================
t0 = doc.tables[0]
toc_page_updates = {
    6: '1',    # Chapter 1
    7: '5',    # Chapter 2
    8: '10',   # Chapter 3
    9: '12',   # Chapter 4
    10: '23',  # Chapter 5
    11: '25',  # Chapter 6
    12: '31',  # Chapter 7
    13: '33',  # Chapter 8
    14: '35',  # Chapter 9
    15: '42',  # Conclusion and Future Work
    16: '44',  # References
    17: '45',  # Appendix-A
    18: '48',  # Appendix-B
    19: '53',  # Appendix-C
}

for row_idx, new_page in toc_page_updates.items():
    cell_p = t0.rows[row_idx].cells[2].paragraphs[0]
    if cell_p.runs:
        cell_p.runs[0].text = new_page
    else:
        cell_p.text = new_page

# ==============================================================================
# 3. LIST OF TABLES — VERIFY USING PART C (Table 1)
# 16 existing entries preserved, page numbers updated to Part C.
# Structure 100% preserved (no rows added or deleted).
# ==============================================================================
t1 = doc.tables[1]
tables_data = [
    ('1', 'Table 1.1', 'Contribution Mapping Across Report Chapters', '4'),
    ('2', 'Table 2.1', 'Summary of Reviewed Literature and Agricultural AI Studies', '6'),
    ('3', 'Table 3.1', 'Summary of Research Gaps and Proposed KrishiAI Resolutions', '11'),
    ('4', 'Table 4.1', 'Software and Hardware Stack Used in KrishiAI', '13'),
    ('5', 'Table 4.2', 'Security and Integrity Verification Pipeline Functions', '21'),
    ('6', 'Table 5.1', 'Traceability Matrix Mapping Objectives to Source Modules', '24'),
    ('7', 'Table 6.1', 'REST API Endpoint Specification in Flask Backend', '29'),
    ('8', 'Table 6.2', 'Frontend UI State and Component Mapping', '29'),
    ('9', 'Table 7.1', '20-Week Work Breakdown Structure (WBS) and Milestones', '31'),
    ('10', 'Table 8.1', 'Mapping of Project Outcomes to UN Sustainable Development Goals', '34'),
    ('11', 'Table 9.1', 'Per-Class Performance Metrics (Precision, Recall, F1) on 350 Held-Out Real Photographs', '36'),
    ('12', 'Table 9.2', 'Three-Regime Empirical Benchmark Comparison', '37'),
    ('13', 'Table 9.3', 'Validation Set Calibration Comparison', '38'),
    ('14', 'Table 9.4', 'Out-of-Distribution Gating Matrix', '39'),
    ('15', 'Table 9.5', 'Automated Software Test Suite Execution Summary', '40'),
    ('16', 'Table C.1', 'Summary of Project Enclosures and Verification Artifacts', '54')
]

for idx, (sl, name, caption, page) in enumerate(tables_data, start=1):
    row = t1.rows[idx]
    # Col 0: Sl. No.
    row.cells[0].paragraphs[0].runs[0].text = sl
    # Col 1: Table Name
    row.cells[1].paragraphs[0].runs[0].text = name
    # Col 2: Table Caption
    row.cells[2].paragraphs[0].runs[0].text = caption
    # Col 3: Page No.
    row.cells[3].paragraphs[0].runs[0].text = page

# ==============================================================================
# 4. LIST OF FIGURES — VERIFY USING PART C (Table 2)
# 17 figures verified against Part C, page numbers & caption updated.
# Structure 100% preserved (18 rows total).
# ==============================================================================
t2 = doc.tables[2]
figures_data = [
    ('1', 'Figure 4.1', 'Proposed Full-Stack System Architecture of KrishiAI', '15'),
    ('2', 'Figure 4.2', 'End-to-End Foliar Pathology Diagnostic and Verification Workflow', '21'),
    ('3', 'Figure 6.1', 'MobileNetV2 Inverted Residual Architecture and Foliar Feature Extraction Flow', '27'),
    ('4', 'Figure 7.1', '20-Week Project Execution Gantt Chart Across Five Phases', '32'),
    ('5', 'Figure 9.1', 'Empirical Calibration Reliability Diagram (Optimal Temperature T* = 0.9075)', '38'),
    ('6', 'Figure 9.2', 'Three-Regime Domain Shift & Evaluation Analytics', '39'),
    ('7', 'Figure B.1', 'Application Home / Landing Dashboard Screen', '49'),
    ('8', 'Figure B.2', 'In-Browser WebRTC Camera Stream and Image Upload Interface', '49'),
    ('9', 'Figure B.3', 'Diagnostic Result and Calibrated Confidence Display', '50'),
    ('10', 'Figure B.4', 'Evidence-Based Agronomic Management Guidance & PPE Safety', '50'),
    ('11', 'Figure B.5', 'Authenticated Agronomist Expert Review Interface', '51'),
    ('12', 'Figure B.6', 'Cryptographic Blockchain Audit Ledger Explorer', '51'),
    ('13', 'Figure B.7', 'Farmer Diagnostic History and Field Longitudinal Tracking', '52'),
    ('14', 'Figure B.8', 'Administrative Telemetry and System Health Console', '52'),
    ('15', 'Figure C.1', 'Official NCDTE-26 Conference Acceptance Notification Email (Paper ID: TR1013)', '53'),
    ('16', 'Figure C.2', 'Institutional Similarity Index / Plagiarism Screening Report (4.0% Overall Similarity)', '54'),
    ('17', 'Figure C.3', 'Mapping of KrishiAI with United Nations Sustainable Development Goals (SDGs)', '55')
]

for idx, (sl, name, caption, page) in enumerate(figures_data, start=1):
    row = t2.rows[idx]
    # Col 0: Sl. No.
    row.cells[0].paragraphs[0].runs[0].text = sl
    # Col 1: Figure Name
    row.cells[1].paragraphs[0].runs[0].text = name
    # Col 2: Figure Caption
    row.cells[2].paragraphs[0].runs[0].text = caption
    # Col 3: Page No.
    row.cells[3].paragraphs[0].runs[0].text = page

# ==============================================================================
# 5. ABBREVIATIONS — PART C ONLY (Table 3)
# 55 genuine abbreviations from Part C, populated into all 55 existing rows.
# Structure 100% preserved (56 rows total, zero rows added/deleted).
# ==============================================================================
t3 = doc.tables[3]
abbreviations_55 = [
    ('AI', 'Artificial Intelligence'),
    ('API', 'Application Programming Interface'),
    ('AVI', 'Agronomic Vulnerability Index'),
    ('CNN', 'Convolutional Neural Network'),
    ('CPU', 'Central Processing Unit'),
    ('CSS', 'Cascading Style Sheets'),
    ('CUDA', 'Compute Unified Device Architecture'),
    ('DDR4', 'Double Data Rate 4 Synchronous Dynamic RAM'),
    ('DOM', 'Document Object Model'),
    ('ECE', 'Expected Calibration Error'),
    ('EIL', 'Economic Injury Level'),
    ('ET', 'Economic Threshold'),
    ('FAO', 'Food and Agriculture Organization of the United Nations'),
    ('FLOPs', 'Floating-Point Operations'),
    ('GDDR6', 'Graphics Double Data Rate 6 Synchronous Dynamic RAM'),
    ('GPU', 'Graphics Processing Unit'),
    ('HMAC', 'Hash-based Message Authentication Code'),
    ('HSV', 'Hue, Saturation, Value (Color Model)'),
    ('HTML', 'HyperText Markup Language'),
    ('HTTP', 'Hypertext Transfer Protocol'),
    ('ICAR', 'Indian Council of Agricultural Research'),
    ('IEEE', 'Institute of Electrical and Electronics Engineers'),
    ('IoT', 'Internet of Things'),
    ('IPM', 'Integrated Pest Management'),
    ('JPEG', 'Joint Photographic Experts Group'),
    ('JSON', 'JavaScript Object Notation'),
    ('KVK', 'Krishi Vigyan Kendra (Agricultural Science Centre)'),
    ('L-BFGS', 'Limited-memory Broyden–Fletcher–Goldfarb–Shanno Algorithm'),
    ('MobileNetV2', 'Mobile Neural Network Version 2'),
    ('MSP', 'Maximum Softmax Probability'),
    ('NCDTE', 'National Conference on Disruptive Technologies in Engineering'),
    ('NLL', 'Negative Log-Likelihood'),
    ('OOD', 'Out-of-Distribution'),
    ('OpenCV', 'Open Source Computer Vision Library'),
    ('PBKDF2', 'Password-Based Key Derivation Function 2'),
    ('PHI', 'Pre-Harvest Interval'),
    ('PIL', 'Python Imaging Library (Pillow)'),
    ('PNG', 'Portable Network Graphics'),
    ('PoW', 'Proof of Work'),
    ('PPE', 'Personal Protective Equipment'),
    ('PyTorch', 'Python Torch Deep Learning Framework'),
    ('RAM', 'Random Access Memory'),
    ('RBAC', 'Role-Based Access Control'),
    ('REST', 'Representational State Transfer'),
    ('RFC', 'Request for Comments'),
    ('RVITM', 'R.V. Institute of Technology and Management'),
    ('SDG', 'Sustainable Development Goal'),
    ('SHA-256', 'Secure Hash Algorithm (256-bit)'),
    ('SQLite', 'Structured Query Language Lite'),
    ('UI', 'User Interface'),
    ('UN', 'United Nations'),
    ('VRAM', 'Video Random Access Memory'),
    ('WBS', 'Work Breakdown Structure'),
    ('WebRTC', 'Web Real-Time Communication'),
    ('WSGI', 'Web Server Gateway Interface')
]

assert len(abbreviations_55) == 55
assert len(t3.rows) == 56, f"Expected 56 rows in Table 3, found {len(t3.rows)}"

for idx, (abbr, full) in enumerate(abbreviations_55, start=1):
    row = t3.rows[idx]
    
    # Col 0: Abbreviation
    c0_p = row.cells[0].paragraphs[0]
    if c0_p.runs:
        c0_p.runs[0].text = abbr
    else:
        c0_p.add_run(abbr)
    c0_p.runs[0].font.name = "Times New Roman"
    c0_p.runs[0].font.size = docx.shared.Pt(10.5)
    c0_p.runs[0].bold = False

    # Col 1: Full Form
    c1_p = row.cells[1].paragraphs[0]
    if c1_p.runs:
        c1_p.runs[0].text = full
    else:
        c1_p.add_run(full)
    c1_p.runs[0].font.name = "Times New Roman"
    c1_p.runs[0].font.size = docx.shared.Pt(10.5)
    c1_p.runs[0].bold = False

# Save to destination documents
doc.save(dst_path_finalreport)
doc.save(dst_path_root)

print(f"Successfully saved PART-B_CORRECTED.docx to:\n  {dst_path_finalreport}\n  {dst_path_root}")
