import docx

doc = docx.Document('PART-B_KRISHIAI_FINAL.docx')
# Print all elements in body between Table 1 and Table 2
found_t1 = False
for idx, child in enumerate(doc.element.body):
    tag = child.tag.split('}')[-1]
    if tag == 'tbl':
        tbl = docx.table.Table(child, doc)
        if len(tbl.columns) == 4:
            found_t1 = True
            print(f"Table 1 is child {idx}")
    elif found_t1:
        if tag == 'tbl':
            print(f"Table 2 is child {idx}")
            break
        print(f"Child {idx} [{tag}]: text={repr(child.text[:40] if child.text else '')}")
        print("  XML:", child.xml)
