import docx

doc1 = docx.Document('c:/PRJ-530/FINALREPORT/PART-C_KRISHIAI_CH4_FINAL_CORRECTED.docx')
doc2 = docx.Document('c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_STAGE1_CORRECTED.docx')

# Find start of Ch2 and start of Ch4 in doc1
c2_1 = [i for i, p in enumerate(doc1.paragraphs) if 'CHAPTER 2' in p.text][0]
c4_1 = [i for i, p in enumerate(doc1.paragraphs) if 'CHAPTER 4' in p.text][0]

c2_2 = [i for i, p in enumerate(doc2.paragraphs) if 'CHAPTER 2' in p.text][0]
c4_2 = [i for i, p in enumerate(doc2.paragraphs) if 'CHAPTER 4' in p.text][0]

print(f"Doc1 Ch2-3 range: {c2_1} to {c4_1} ({c4_1 - c2_1} paras)")
print(f"Doc2 Ch2-3 range: {c2_2} to {c4_2} ({c4_2 - c2_2} paras)")

print("\n--- DOC1 (CH4 FINAL) ---")
for i in range(c2_1, c4_1):
    p = doc1.paragraphs[i]
    print(f"{i-c2_1:02d} [{p.style.name}]: {repr(p.text)}")

print("\n--- DOC2 (STAGE 1) ---")
for i in range(c2_2, c4_2):
    p = doc2.paragraphs[i]
    print(f"{i-c2_2:02d} [{p.style.name}]: {repr(p.text)}")
