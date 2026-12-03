import copy
import docx

def update_lot():
    src_path = r'c:\PRJ-530\FINALREPORT\PART_B_LIST_OF_FIGURES_CORRECTED.docx'
    dst_path = r'c:\PRJ-530\FINALREPORT\PART_B_LIST_OF_TABLES_CORRECTED.docx'

    doc = docx.Document(src_path)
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
        ('16', 'Table C.1', 'Summary of Project Enclosures and Verification Artifacts', '54'),
        ('17', 'Table C.2', 'Mapping of KrishiAI with UN Sustainable Development Goals (SDGs)', '55')
    ]

    print(f"Initial Table 1 rows: {len(t1.rows)}")

    # If t1 has 17 rows (header + 16 entries), we clone the last row to make 18 rows (header + 17 entries)
    if len(t1.rows) == 17:
        last_tr = t1.rows[-1]._tr
        new_tr = copy.deepcopy(last_tr)
        t1._tbl.append(new_tr)
        print(f"Added row 17 by deepcopying last row. New row count: {len(t1.rows)}")

    assert len(t1.rows) == 18, f"Expected 18 rows, found {len(t1.rows)}"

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

        print(f"Row {idx:2d}: {sl} | {name} | {caption} | {page}")

    doc.save(dst_path)
    print(f"\nSuccessfully saved updated List of Tables to:\n{dst_path}")

if __name__ == '__main__':
    update_lot()
