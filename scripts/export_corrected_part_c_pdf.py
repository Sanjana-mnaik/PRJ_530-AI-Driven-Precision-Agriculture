import os
import sys
import win32com.client
import pythoncom

def export_pdf():
    pythoncom.CoInitialize()
    word = win32com.client.Dispatch("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0

    base_dir = os.path.abspath("FINALREPORT")
    docx_file = os.path.join(base_dir, "PART-C_KRISHIAI_FINAL_CORRECTED.docx")
    pdf_file = os.path.join(base_dir, "PART-C_KRISHIAI_FINAL_CORRECTED.pdf")

    print(f"Opening {docx_file}...")
    doc = word.Documents.Open(docx_file)
    try:
        print(f"Exporting to {pdf_file}...")
        # 17 = wdExportFormatPDF
        doc.ExportAsFixedFormat(
            OutputFileName=pdf_file,
            ExportFormat=17,
            OpenAfterExport=False,
            OptimizeFor=0, # wdExportOptimizeForPrint
            CreateBookmarks=1 # wdExportCreateHeadingBookmarks
        )
        print("Export successful!")
    finally:
        doc.Close(False)
        word.Quit()
        pythoncom.CoUninitialize()

if __name__ == '__main__':
    export_pdf()
