import win32com.client
import os

docx_path = os.path.abspath(r'c:\PRJ-530\FINALREPORT\PART_B_LIST_OF_FIGURES_CORRECTED.docx')
pdf_path = os.path.abspath(r'c:\PRJ-530\FINALREPORT\PART_B_LIST_OF_FIGURES_CORRECTED.pdf')

word = win32com.client.DispatchEx("Word.Application")
word.Visible = False
word.DisplayAlerts = False

try:
    doc = word.Documents.Open(docx_path, ReadOnly=True)
    doc.SaveAs(pdf_path, FileFormat=17) # wdFormatPDF = 17
    doc.Close(False)
    print(f"Successfully exported PDF: {pdf_path}")
except Exception as e:
    print(f"Error exporting PDF: {e}")
    raise
finally:
    word.Quit()
