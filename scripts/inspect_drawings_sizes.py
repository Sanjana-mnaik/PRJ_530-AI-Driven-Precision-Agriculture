# -*- coding: utf-8 -*-
"""
inspect_drawings_sizes.py
"""
import docx
import xml.etree.ElementTree as ET

doc = docx.Document(r"c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_CH2_CORRECTED.docx")

for i, p in enumerate(doc.paragraphs):
    if 'w:drawing' in p._p.xml:
        root = ET.fromstring(p._p.xml)
        extents = root.findall('.//{http://schemas.openxmlformats.org/drawingml/2006/main}extent')
        for ext in extents:
            cx_in = int(ext.attrib.get('cx', 0)) / 914400.0
            cy_in = int(ext.attrib.get('cy', 0)) / 914400.0
            caption = doc.paragraphs[i+1].text.strip() if i+1 < len(doc.paragraphs) else ""
            print(f"P{i:03d} Drawing: cx={cx_in:.2f}\", cy={cy_in:.2f}\" | Next: '{caption[:50]}'")
