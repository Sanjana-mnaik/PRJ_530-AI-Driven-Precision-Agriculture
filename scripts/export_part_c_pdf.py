import os
import sys
import win32com.client

def export_part_c():
    IN_DOCX = os.path.abspath(r"c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_FINAL.docx")
    OUT_PDF = os.path.abspath(r"c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_FINAL.pdf")

    if not os.path.exists(IN_DOCX):
        print(f"Error: {IN_DOCX} does not exist!")
        sys.exit(1)

    print(f"Opening Word to convert: {IN_DOCX}")
    word = win32com.client.Dispatch("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    try:
        doc = word.Documents.Open(IN_DOCX, ReadOnly=True)
        print(f"Exporting to {OUT_PDF}...")
        # 17 = wdExportFormatPDF
        doc.ExportAsFixedFormat(OUT_PDF, 17)
        pages = doc.ComputeStatistics(2)
        print(f"Computed Pages: {pages}")
        doc.Close(False)
        print(f"Successfully generated {OUT_PDF}! Size: {os.path.getsize(OUT_PDF)} bytes")
    finally:
        word.Quit()

if __name__ == '__main__':
    export_part_c()
