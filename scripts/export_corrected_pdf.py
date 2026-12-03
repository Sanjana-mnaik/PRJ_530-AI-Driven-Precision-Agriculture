import os
import sys
import win32com.client
import pythoncom

def export_docx_to_pdf(docx_path, pdf_path):
    pythoncom.CoInitialize()
    word = win32com.client.Dispatch("Word.Application")
    word.Visible = False
    try:
        abs_docx = os.path.abspath(docx_path)
        abs_pdf = os.path.abspath(pdf_path)
        print(f"Opening: {abs_docx}")
        doc = word.Documents.Open(abs_docx)
        print(f"Exporting to: {abs_pdf}")
        # wdFormatPDF = 17
        doc.SaveAs2(abs_pdf, FileFormat=17)
        doc.Close(False)
        print("Export completed successfully.")
    finally:
        word.Quit()
        pythoncom.CoUninitialize()

if __name__ == "__main__":
    docx_file = "TR1013_FINAL_CORRECTED.docx"
    pdf_file = "TR1013_FINAL_CORRECTED.pdf"
    export_docx_to_pdf(docx_file, pdf_file)
