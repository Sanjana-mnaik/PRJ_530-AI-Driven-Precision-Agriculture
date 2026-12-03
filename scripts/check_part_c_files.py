import os, datetime

for f in [
    r'FINALREPORT\PART-C.docx',
    r'FINALREPORT\PART-C_KRISHIAI_FINAL.docx',
    r'FINALREPORT\PART-C_KRISHIAI_FINAL_CORRECTED.docx',
    r'FINALREPORT\KRISHIAI_PART_C_APPENDIX_C_FINAL.docx',
    r'FINALREPORT\PART-C_KRISHIAI_FINAL.pdf',
    r'FINALREPORT\PART-C_KRISHIAI_FINAL_CORRECTED.pdf',
]:
    if os.path.exists(f):
        mtime = datetime.datetime.fromtimestamp(os.path.getmtime(f))
        print(f'{f:50s} | {os.path.getsize(f):10d} | {mtime}')
