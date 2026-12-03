import docx

def update_loa():
    src_path = r'c:\PRJ-530\FINALREPORT\PART_B_LIST_OF_TABLES_CORRECTED.docx'
    dst_path = r'c:\PRJ-530\FINALREPORT\PART_B_LIST_OF_ABBREVIATIONS_CORRECTED.docx'

    doc = docx.Document(src_path)
    t3 = doc.tables[3]

    abbreviations = [
        ('AI', 'Artificial Intelligence'),
        ('API', 'Application Programming Interface'),
        ('AVI', 'Agronomic Vulnerability Index'),
        ('CNN', 'Convolutional Neural Network'),
        ('CPU', 'Central Processing Unit'),
        ('CSS', 'Cascading Style Sheets'),
        ('CUDA', 'Compute Unified Device Architecture'),
        ('DOM', 'Document Object Model'),
        ('ECE', 'Expected Calibration Error'),
        ('EIL', 'Economic Injury Level'),
        ('ET', 'Economic Threshold'),
        ('FAO', 'Food and Agriculture Organization of the United Nations'),
        ('FLOPs', 'Floating-Point Operations'),
        ('GPU', 'Graphics Processing Unit'),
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
        ('L-BFGS', 'Limited-memory Broyden\u2013Fletcher\u2013Goldfarb\u2013Shanno Algorithm'),
        ('MobileNetV2', 'Mobile Neural Network Version 2'),
        ('MSP', 'Maximum Softmax Probability'),
        ('NCDTE', 'National Conference on Disruptive Technologies in Engineering'),
        ('NLL', 'Negative Log-Likelihood'),
        ('OOD', 'Out-of-Distribution'),
        ('OpenCV', 'Open Source Computer Vision Library'),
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
        ('WBS', 'Work Breakdown Structure'),
        ('WebRTC', 'Web Real-Time Communication')
    ]

    print(f"Total abbreviations to set: {len(abbreviations)}")
    print(f"Current Table 3 rows: {len(t3.rows)}")

    # Update existing rows 1 to 49
    for idx, (abbr, full) in enumerate(abbreviations, start=1):
        row = t3.rows[idx]
        
        # Col 0: Abbreviation
        cell0_p = row.cells[0].paragraphs[0]
        if not cell0_p.runs:
            cell0_p.add_run(abbr)
        else:
            cell0_p.runs[0].text = abbr
        cell0_p.runs[0].font.name = "Times New Roman"
        cell0_p.runs[0].font.size = docx.shared.Pt(10.5)
        cell0_p.runs[0].bold = False

        # Col 1: Full Form
        cell1_p = row.cells[1].paragraphs[0]
        if not cell1_p.runs:
            cell1_p.add_run(full)
        else:
            cell1_p.runs[0].text = full
        cell1_p.runs[0].font.name = "Times New Roman"
        cell1_p.runs[0].font.size = docx.shared.Pt(10.5)
        cell1_p.runs[0].bold = False

    # Remove extra rows (from index len(abbreviations) + 1 to end)
    rows_to_remove = len(t3.rows) - (len(abbreviations) + 1)
    print(f"Removing {rows_to_remove} extra rows from index {len(abbreviations) + 1}...")
    for _ in range(rows_to_remove):
        # Always remove the element at index 50
        extra_tr = t3.rows[len(abbreviations) + 1]._tr
        t3._tbl.remove(extra_tr)

    print(f"Final Table 3 rows: {len(t3.rows)} (Header + {len(t3.rows) - 1} entries)")
    assert len(t3.rows) == len(abbreviations) + 1

    doc.save(dst_path)
    print(f"Successfully generated:\n{dst_path}")

if __name__ == '__main__':
    update_loa()
