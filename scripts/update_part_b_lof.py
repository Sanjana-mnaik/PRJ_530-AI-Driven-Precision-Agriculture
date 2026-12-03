import os
import docx

def update_lof():
    src_path = r'c:\PRJ-530\FINALREPORT\PART-B_KRISHIAI_FINAL.docx'
    dst_path = r'c:\PRJ-530\FINALREPORT\PART_B_LIST_OF_FIGURES_CORRECTED.docx'

    doc = docx.Document(src_path)
    t2 = doc.tables[2]

    # Data to populate: (Sl. No., Figure Name, Figure Caption, Page No.)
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

    assert len(t2.rows) == 18, f"Expected 18 rows in Table 2, found {len(t2.rows)}"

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

        print(f"Row {idx:2d}: {sl} | {name} | {caption} | {page}")

    doc.save(dst_path)
    print(f"\nSuccessfully saved updated List of Figures to:\n{dst_path}")

if __name__ == '__main__':
    update_lof()
