import re, docx

doc_c = docx.Document(r'FINALREPORT\PART-C.docx')

full_text = []
for p in doc_c.paragraphs:
    full_text.append(p.text)
for t in doc_c.tables:
    for r in t.rows:
        for c in r.cells:
            full_text.append(c.text)
text = '\n'.join(full_text)

# Find all uppercase acronyms
raw_acronyms = set(re.findall(r'\b[A-Z0-9]{2,15}\b', text))
print(f'Total candidate acronyms found: {len(raw_acronyms)}')

# Common non-acronym words
ignore = {'AND', 'THE', 'FOR', 'NOT', 'WITH', 'FROM', 'THIS', 'THAT', 'EACH', 'BOTH', 'ALSO', 'HAVE', 'MORE',
          'SOME', 'INTO', 'OVER', 'SUCH', 'THAN', 'THEM', 'THEN', 'WELL', 'WILL', 'BEEN', 'WERE', 'WHAT', 'WHEN',
          'WHERE', 'WHICH', 'WHILE', 'WHOSE', 'ABOUT', 'AFTER', 'AGAIN', 'BELOW', 'COULD', 'EVERY', 'FIRST', 'FOUND',
          'GREAT', 'MIGHT', 'NEVER', 'OTHER', 'SHALL', 'SINCE', 'STILL', 'THEIR', 'THERE', 'THESE', 'THOSE', 'UNDER',
          'WHERE', 'WHILE', 'WOULD', 'CHAPTER', 'TABLE', 'FIGURE', 'SECTION', 'APPENDIX', 'PART', 'PAGE', 'SUMMARY',
          'RESULTS', 'DISCUSSION', 'CONCLUSION', 'FUTURE', 'WORK', 'STUDY', 'SYSTEM', 'SYSTEMS', 'DATA', 'METHOD',
          'PROPOSED', 'EXISTING', 'GAPS', 'OUTCOMES', 'OBJECTIVES', 'DESIGN', 'IMPLEMENTATION', 'REVIEW', 'SURVEY',
          'LITERATURE', 'EXECUTION', 'TIMELINE', 'SCHEDULE', 'DELIVERABLES', 'REPORT', 'PROJECT', 'REPORTS',
          'VALID', 'INVALID', 'REJECTED', 'ACCEPTED', 'CONFIRMED', 'BASELINE', 'BENCHMARK', 'TOTAL', 'MEAN',
          'HIGH', 'MODERATE', 'MINIMAL', 'SEVERE', 'RISK', 'STAGE', 'SCORE', 'LEVEL', 'CLASS', 'CLASSES', 'CROPS',
          'IMAGE', 'IMAGES', 'MODEL', 'MODELS', 'ACCURACY', 'PRECISION', 'RECALL', 'ERROR', 'LOSS', 'TEST', 'TRAIN',
          'VAL', 'VALIDATION', 'PERFORMANCE', 'METRICS', 'CODE', 'STATUS', 'HTTP', 'HTTPS', 'GET', 'POST', 'ID',
          'URL', 'KEY', 'VALUE', 'TYPE', 'NAME', 'USER', 'ROLE', 'DATE', 'TIME', 'HASH', 'BLOCK', 'CHAIN', 'LEDGER',
          'NODE', 'PORT', 'HOST', 'IP', 'CPU', 'GPU', 'RAM', 'SSD', 'HDD', 'OS', 'UI', 'UX', 'AI', 'ML', 'DL',
          'GB', 'MB', 'KB', 'MS', 'HZ', 'GHZ', 'MHZ', 'PX', 'RGB', 'HSV', 'BGR', 'CMYK', 'CSV', 'JSON', 'XML',
          'HTML', 'CSS', 'JS', 'DOM', 'API', 'REST', 'CRUD', 'SQL', 'DB', 'ORM', 'SDK', 'IDE', 'CLI', 'GUI',
          'WSGI', 'ASGI', 'PIP', 'VENV', 'CONDA', 'GIT', 'SVN', 'SSH', 'SSL', 'TLS', 'TCP', 'UDP', 'IP', 'DNS',
          'DHCP', 'LAN', 'WAN', 'WIFI', 'IOT', 'IIOT', 'EDGE', 'CLOUD', 'SAAS', 'PAAS', 'IAAS', 'DEVOPS', 'CI',
          'CD', 'TOC', 'LOF', 'LOT', 'LOA', 'IEEE', 'ACM', 'ISO', 'IEC', 'ITU', 'W3C', 'IETF', 'RFC', 'UN', 'SDG',
          'SDGS', 'FAO', 'ICAR', 'WHO', 'WTO', 'UNESCO', 'UNICEF', 'UNDP', 'UNEP', 'WB', 'IMF', 'OECD', 'BRICS'}

# Filter acronyms that appear in text and have an expansion or technical meaning
acrs = sorted([a for a in raw_acronyms if a not in ignore and len(a) >= 2])
print('Filtered acronyms:')
for a in acrs:
    cnt = len(re.findall(r'\b' + re.escape(a) + r'\b', text))
    print(f'  {a:15s}: {cnt:3d} matches')
