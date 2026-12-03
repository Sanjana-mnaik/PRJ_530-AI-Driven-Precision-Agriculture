import docx
import os
import win32com.client
import pythoncom
import pypdf

def apply_micro_corrections():
    src_docx = "TR1013_FINAL_CORRECTED.docx"
    dst_docx = "TR1013_FINAL_SUBMISSION.docx"
    dst_pdf = "TR1013_FINAL_SUBMISSION.pdf"

    doc = docx.Document(src_docx)

    # 1. Page 7 - Conclusion
    # Find: "the system prevents overconfident diagnostic failures from reaching farmers."
    # Replace: "the system introduces multiple safeguards intended to reduce the risk of overconfident diagnostic failures reaching farmers."
    found_c = False
    for p in doc.paragraphs:
        if "the system prevents overconfident diagnostic failures from reaching farmers." in p.text:
            for r in p.runs:
                if "the system prevents overconfident diagnostic failures from reaching farmers." in r.text:
                    r.text = r.text.replace(
                        "the system prevents overconfident diagnostic failures from reaching farmers.",
                        "the system introduces multiple safeguards intended to reduce the risk of overconfident diagnostic failures reaching farmers."
                    )
                    found_c = True
                    print("Successfully replaced Conclusion wording.")
            if not found_c:
                # If across multiple runs
                p.text = p.text.replace(
                    "the system prevents overconfident diagnostic failures from reaching farmers.",
                    "the system introduces multiple safeguards intended to reduce the risk of overconfident diagnostic failures reaching farmers."
                )
                found_c = True
                print("Replaced at paragraph level.")

    # 2. Page 5 - Table 2
    # Find: "Baseline classification perfection on controlled images."
    # Replace: "Strong baseline classification performance on controlled images."
    found_t = False
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                if "Baseline classification perfection on controlled images." in cell.text:
                    for p in cell.paragraphs:
                        for r in p.runs:
                            if "Baseline classification perfection on controlled images." in r.text:
                                r.text = r.text.replace(
                                    "Baseline classification perfection on controlled images.",
                                    "Strong baseline classification performance on controlled images."
                                )
                                found_t = True
                                print("Successfully replaced Table 2 wording.")

    assert found_c, "Failed to find conclusion target phrase!"
    assert found_t, "Failed to find table target phrase!"

    doc.save(dst_docx)
    print(f"Saved {dst_docx}")

    # Export to PDF via Word COM
    pythoncom.CoInitialize()
    word = win32com.client.Dispatch("Word.Application")
    word.Visible = False
    try:
        abs_docx = os.path.abspath(dst_docx)
        abs_pdf = os.path.abspath(dst_pdf)
        print(f"Opening in Word COM: {abs_docx}")
        wdoc = word.Documents.Open(abs_docx)
        print(f"Exporting PDF to: {abs_pdf}")
        wdoc.SaveAs2(abs_pdf, FileFormat=17) # 17 = wdFormatPDF
        wdoc.Close(False)
        print("PDF export complete.")
    finally:
        word.Quit()
        pythoncom.CoUninitialize()

    # Verify PDF page count and content
    reader = pypdf.PdfReader(dst_pdf)
    num_pages = len(reader.pages)
    print(f"Total PDF pages: {num_pages}")
    
    full_text = ""
    for idx, page in enumerate(reader.pages):
        txt = page.extract_text()
        print(f"Page {idx+1}: chars={len(txt)} | start={txt[:40]!r} | end={txt[-40:]!r}")
        full_text += f"\n--- PAGE {idx+1} ---\n" + txt

    print("\n--- CONTENT CHECKS ---")
    print("Conclusion change present:", "the system introduces multiple safeguards intended to reduce the risk of overconfident diagnostic failures reaching farmers." in full_text)
    print("Table 2 change present:", "Strong baseline classification performance on controlled images." in full_text)
    print("Old conclusion absent:", "the system prevents overconfident diagnostic failures from reaching farmers." not in full_text)
    print("Old table text absent:", "Baseline classification perfection on controlled images." not in full_text)

    # Check References 1-13
    for i in range(1, 14):
        print(f"Reference [{i}] present: {f'[{i}]' in full_text}")

if __name__ == "__main__":
    apply_micro_corrections()
