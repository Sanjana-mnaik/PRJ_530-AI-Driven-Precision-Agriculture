import docx

doc = docx.Document('PART-B_KRISHIAI_FINAL.docx')
# Let's inspect the body elements between Table 1 and Table 2
t1_elem = doc.tables[1]._element
p_abbr = None
to_remove = []
for p in doc.paragraphs:
    if p.text.strip() == 'Abbreviations':
        p_abbr = p
        break

# Remove all empty paragraphs immediately preceding Abbreviations
p_curr = p_abbr._element.getprevious()
while p_curr is not None and p_curr.tag.endswith('p') and not p_curr.text.strip():
    prev = p_curr.getprevious()
    p_curr.getparent().remove(p_curr)
    p_curr = prev

# Ensure Abbreviations has page_break_before so it always starts at top of next page
p_abbr.paragraph_format.page_break_before = True

doc.save('PART-B_KRISHIAI_FINAL.docx')
print("Successfully cleaned up space before Abbreviations.")
