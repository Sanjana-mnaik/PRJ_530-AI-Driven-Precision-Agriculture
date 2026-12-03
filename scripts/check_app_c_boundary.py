import docx

doc = docx.Document(r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_REFERENCES_APPENDIX_A_CORRECTED.docx')
body = doc._body._body

app_c_start = None
for i, el in enumerate(body):
    tag = el.tag.split('}')[-1]
    if tag == 'p':
        txt = docx.text.paragraph.Paragraph(el, doc).text.strip()
        if txt.startswith("APPENDIX-C") or "APPENDIX-C" in txt:
            app_c_start = i
            break

print(f"Total elements: {len(body)}")
print(f"APPENDIX-C starts at index: {app_c_start}")
for i in range(app_c_start - 2, len(body)):
    el = body[i]
    tag = el.tag.split('}')[-1]
    txt = docx.text.paragraph.Paragraph(el, doc).text.strip() if tag == 'p' else 'TABLE'
    print(f"  [{i}] <{tag}>: {repr(txt[:60])}")
