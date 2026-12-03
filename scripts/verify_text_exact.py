import docx, sys

sys.stdout.reconfigure(encoding='utf-8')
doc1 = docx.Document('c:/PRJ-530/FINALREPORT/PART-C_KRISHIAI_CH4_FINAL_CORRECTED.docx')
doc2 = docx.Document('c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_STAGE1_CORRECTED.docx')

c2_1 = [i for i, p in enumerate(doc1.paragraphs) if 'CHAPTER 2' in p.text][0]
c4_1 = [i for i, p in enumerate(doc1.paragraphs) if 'CHAPTER 4' in p.text][0]
c2_2 = [i for i, p in enumerate(doc2.paragraphs) if 'CHAPTER 2' in p.text][0]
c4_2 = [i for i, p in enumerate(doc2.paragraphs) if 'CHAPTER 4' in p.text][0]

p1_list = [p.text.strip() for p in doc1.paragraphs[c2_1:c4_1] if p.text.strip()]
p2_list = [p.text.strip() for p in doc2.paragraphs[c2_2:c4_2] if p.text.strip()]

print(f"Non-empty paras in Doc1 Ch2-3: {len(p1_list)}")
print(f"Non-empty paras in Doc2 Ch2-3: {len(p2_list)}")

# Flatten any \n in headings for doc2
p2_flat = []
for p in p2_list:
    if '\n' in p:
        for line in p.split('\n'):
            if line.strip():
                p2_flat.append(line.strip())
    else:
        p2_flat.append(p)

print(f"Flattened Doc2 Ch2-3: {len(p2_flat)}")

mismatch = 0
for idx, (t1, t2) in enumerate(zip(p1_list, p2_flat)):
    if t1 != t2:
        print(f"Mismatch at {idx}:")
        print(f"  doc1: {repr(t1[:60])}")
        print(f"  doc2: {repr(t2[:60])}")
        mismatch += 1

if mismatch == 0 and len(p1_list) == len(p2_flat):
    print("ALL PARAGRAPHS MATCH 100% EXACTLY!")
