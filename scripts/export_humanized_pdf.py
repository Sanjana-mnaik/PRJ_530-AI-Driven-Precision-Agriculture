import os
import sys
import win32com.client
import pythoncom

doc_path = os.path.abspath(r"c:\PRJ-530\p\KrishiAI_IEEE_Humanized.docx")
pdf_path_p = os.path.abspath(r"c:\PRJ-530\p\KrishiAI_IEEE_Humanized.pdf")
pdf_path_root = os.path.abspath(r"c:\PRJ-530\KrishiAI_IEEE_Humanized.pdf")

print(f"Exporting {doc_path} -> {pdf_path_p} ...")

pythoncom.CoInitialize()
try:
    word = win32com.client.Dispatch("Word.Application")
    word.Visible = False
    word.DisplayAlerts = False
    
    doc = word.Documents.Open(doc_path)
    # 17 = wdExportFormatPDF
    doc.SaveAs2(pdf_path_p, FileFormat=17)
    doc.SaveAs2(pdf_path_root, FileFormat=17)
    doc.Close(False)
    word.Quit()
    print("Export successful!")
except Exception as e:
    print(f"Error during export: {e}")
    sys.exit(1)
finally:
    pythoncom.CoUninitialize()
