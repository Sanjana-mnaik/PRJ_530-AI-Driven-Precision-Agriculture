# -*- coding: utf-8 -*-
"""
inspect_friend_drawings.py
"""
import docx
import xml.etree.ElementTree as ET

doc = docx.Document(r"c:\PRJ-530\FINALREPORT\FRIEND.docx")

for i in range(355, len(doc.paragraphs)):
    p = doc.paragraphs[i]
    if 'w:drawing' in p._p.xml:
        root = ET.fromstring(p._p.xml)
        for elem in root.iter():
            tag = elem.tag.split('}')[-1]
            if tag == 'extent':
                cx = int(elem.attrib.get('cx', 0)) / 914400.0
                cy = int(elem.attrib.get('cy', 0)) / 914400.0
                caption = doc.paragraphs[i+1].text.strip() if i+1 < len(doc.paragraphs) else ""
                print(f"P{i:03d} FRIEND Drawing: cx={cx:.2f}\", cy={cy:.2f}\" | Next: '{caption[:50]}'")
