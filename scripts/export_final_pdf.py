import win32com.client
import os
import sys

def convert_to_pdf(docx_path, pdf_path):
    abs_docx = os.path.abspath(docx_path)
    abs_pdf = os.path.abspath(pdf_path)
    print(f"Converting {abs_docx} -> {abs_pdf}...")

    word = None
    try:
        word = win32com.client.DispatchEx("Word.Application")
        word.Visible = False
        word.DisplayAlerts = 0
        
        doc = word.Documents.Open(abs_docx)
        # 17 is wdExportFormatPDF
        doc.ExportAsFixedFormat(
            OutputFileName=abs_pdf,
            ExportFormat=17,
            OpenAfterExport=False,
            OptimizeFor=0, # wdExportOptimizeForPrint
            CreateBookmarks=1, # wdExportCreateHeadingBookmarks
            DocStructureTags=True
        )
        doc.Close(False)
        print("PDF export successful!")
    except Exception as e:
        print(f"Error during export: {e}")
        sys.exit(1)
    finally:
        if word:
            try:
                word.Quit()
            except:
                pass

if __name__ == "__main__":
    convert_to_pdf("FINALREPORT/PART-C_KRISHIAI_FINAL.docx", "FINALREPORT/PART-C_KRISHIAI_FINAL.pdf")
