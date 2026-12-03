import docx, re

doc = docx.Document(r'FINALREPORT\PART-C.docx')
text = '\n'.join([p.text for p in doc.paragraphs] + [c.text for t in doc.tables for r in t.rows for c in r.cells])

for term in ['SSL', 'TLS', 'HTTPS', 'WSGI', 'CSRF', 'CORS', 'SHA', 'AES', 'BCRYPT', 'SQL']:
    matches = len(re.findall(r'\b' + term + r'\b', text, re.IGNORECASE))
    print(f'{term:10s}: {matches} matches')
