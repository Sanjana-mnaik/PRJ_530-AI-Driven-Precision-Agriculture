import win32com.client
import os, sys

sys.stdout.reconfigure(encoding='utf-8')

docx_path = os.path.abspath('c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_CH2_CH3_CORRECTED.docx')
pdf_path = os.path.abspath('c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_CH2_CH3_CORRECTED.pdf')

word = win32com.client.DispatchEx("Word.Application")
word.Visible = False
word.DisplayAlerts = False

try:
    doc = word.Documents.Open(docx_path, ReadOnly=True)
    # wdExportFormatPDF = 17
    doc.ExportAsFixedFormat(pdf_path, 17)
    page_count = doc.ComputeStatistics(2) # wdStatisticPages = 2
    doc.Close(False)
    print(f"Exported successfully to: {pdf_path}")
    print(f"Total Page Count: {page_count}")
except Exception as e:
    print(f"Error during export: {e}")
    sys.exit(1)
finally:
    word.Quit()
