import os
import win32com.client

IN_DOCX = os.path.abspath(r"c:\PRJ-530\KrishiAI_Content_Corrected(6.1).docx")
OUT_PDF = os.path.abspath(r"c:\PRJ-530\KrishiAI_Content_Corrected(6.1).pdf")

print(f"Opening {IN_DOCX}...")
word = win32com.client.Dispatch("Word.Application")
word.Visible = False
try:
    doc = word.Documents.Open(IN_DOCX)
    print(f"Exporting to {OUT_PDF}...")
    doc.ExportAsFixedFormat(OUT_PDF, 17) # 17 is wdExportFormatPDF
    page_count = doc.ComputeStatistics(2) # 2 is wdStatisticPages
    doc.Close(False)
    print(f"Successfully generated {OUT_PDF}! Pages: {page_count}, Size: {os.path.getsize(OUT_PDF)} bytes")
finally:
    word.Quit()
