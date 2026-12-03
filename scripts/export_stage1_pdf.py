# -*- coding: utf-8 -*-
"""
export_stage1_pdf.py
Exports KRISHIAI_PART_C_STAGE1_CORRECTED.docx to PDF using Word COM automation.
"""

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
        doc.ExportAsFixedFormat(
            OutputFileName=abs_pdf,
            ExportFormat=17,
            OpenAfterExport=False,
            OptimizeFor=0,
            CreateBookmarks=1,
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
    convert_to_pdf(
        "FINALREPORT/KRISHIAI_PART_C_STAGE1_CORRECTED.docx",
        "FINALREPORT/KRISHIAI_PART_C_STAGE1_CORRECTED.pdf"
    )
