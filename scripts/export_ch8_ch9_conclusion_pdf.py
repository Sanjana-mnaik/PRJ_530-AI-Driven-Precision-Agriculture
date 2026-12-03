import os
import win32com.client
import pythoncom

def export_pdf():
    docx_path = os.path.abspath(r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_CH8_CH9_CONCLUSION_CORRECTED.docx')
    pdf_path = os.path.abspath(r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_CH8_CH9_CONCLUSION_CORRECTED.pdf')
    
    pythoncom.CoInitialize()
    word = win32com.client.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    
    try:
        doc = word.Documents.Open(docx_path)
        # Update Table of Contents / fields if needed or simply save as PDF
        wdFormatPDF = 17
        doc.SaveAs(pdf_path, FileFormat=wdFormatPDF)
        
        # Get page count
        # wdStatisticPages = 2
        page_count = doc.ComputeStatistics(2)
        print(f"Exported PDF successfully to {pdf_path}")
        print(f"Total page count: {page_count}")
        doc.Close(False)
    finally:
        word.Quit()
        pythoncom.CoUninitialize()

if __name__ == '__main__':
    export_pdf()
