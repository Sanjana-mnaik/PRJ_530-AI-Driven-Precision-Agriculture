import docx

doc = docx.Document(r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_CH8_CH9_CONCLUSION_CORRECTED.docx')
body = doc._body._body

with open(r'c:\PRJ-530\scripts\current_app_a.txt', 'w', encoding='utf-8') as f:
    for i, el in enumerate(body):
        tag = el.tag.split('}')[-1]
        if tag == 'p':
            txt = ''.join(el.itertext()).strip()
            if any(k in txt.upper() for k in ['APPENDIX- A', 'APPENDIX A', 'APPENDIX-A', 'ALGORITHM', 'REFERENCES']):
                f.write(f"EL[{i}] <p> ({el.attrib.get('style', '')}): {txt[:100]}\n")
        elif tag == 'tbl':
            tbl = docx.table.Table(el, doc)
            txt = tbl.rows[0].cells[0].text.strip().replace('\n', ' ') if tbl.rows else ''
            if any(k in txt.upper() for k in ['APPENDIX', 'ALGORITHM', 'STEP', 'INPUT']):
                f.write(f"EL[{i}] <tbl> rows={len(tbl.rows)}: {txt[:100]}\n")

print("Dumped current appendix references.")
