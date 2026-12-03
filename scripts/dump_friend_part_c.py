import docx

ref_path = 'FINALREPORT/Combined_Project_Report_Part_A_B_C (1).docx'
doc = docx.Document(ref_path)

print(f"Total paragraphs: {len(doc.paragraphs)}")
print(f"Total tables: {len(doc.tables)}")

# Print detailed structure of paragraphs from P090 onwards
with open("scratch/friend_part_c_structure.txt", "w", encoding="utf-8") as f:
    for idx in range(90, len(doc.paragraphs)):
        p = doc.paragraphs[idx]
        txt = p.text.strip()
        style = p.style.name if p.style else ""
        font_name = p.runs[0].font.name if p.runs and p.runs[0].font.name else "inherit"
        font_size = p.runs[0].font.size.pt if p.runs and p.runs[0].font.size else "inherit"
        bold = p.runs[0].bold if p.runs else False
        align = p.alignment
        line_spacing = p.paragraph_format.line_spacing
        space_after = p.paragraph_format.space_after.pt if p.paragraph_format.space_after else "none"
        
        # Check if contains page break
        has_pb = any('lastRenderedPageBreak' in run._element.xml or 'w:br' in run._element.xml for run in p.runs)
        
        f.write(f"P{idx:03d} | Style:{style} | Font:{font_name} {font_size}pt Bold:{bold} | Align:{align} | LS:{line_spacing} SA:{space_after} | PB:{has_pb} :: {txt[:100]}\n")

print("Saved scratch/friend_part_c_structure.txt")
