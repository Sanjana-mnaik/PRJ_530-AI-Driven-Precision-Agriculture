import os
import pypdf
import pypdfium2 as pdfium
import numpy as np

PDF_PATH = r"c:\PRJ-530\KrishiAI_Content_Corrected(6.1).pdf"
OUT_DIR = r"c:\PRJ-530\scratch\rendered_pages_v6_1"
os.makedirs(OUT_DIR, exist_ok=True)

reader = pypdf.PdfReader(PDF_PATH)
num_pages = len(reader.pages)
print(f"Total Pages: {num_pages}")

pdf = pdfium.PdfDocument(PDF_PATH)
with open(r'c:\PRJ-530\scratch\v6_1_inspection_report.txt', 'w', encoding='utf-8') as rep:
    rep.write(f"=== KrishiAI Version 6.1 PDF Inspection ===\n")
    rep.write(f"Total Pages: {num_pages}\n\n")

    for i in range(num_pages):
        page = pdf[i]
        img = page.render(scale=150/72).to_pil()
        png_path = os.path.join(OUT_DIR, f"page_{i+1}.png")
        img.save(png_path)

        text = reader.pages[i].extract_text()
        words = len(text.split())

        # Grayscale check
        arr = np.array(img.convert("RGB"))
        r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]
        max_diff = max(np.max(np.abs(r.astype(int) - g.astype(int))), np.max(np.abs(g.astype(int) - b.astype(int))))

        rep.write(f"--- Page {i+1} ---\n")
        rep.write(f"Word count: {words}, Characters: {len(text)}, Max color diff: {max_diff} ({'Grayscale' if max_diff == 0 else 'Color/Near-Grayscale'})\n")
        rep.write("First 150 chars: " + repr(text[:150].replace('\n', ' ')) + "\n")
        rep.write("Last 150 chars:  " + repr(text[-150:].replace('\n', ' ')) + "\n\n")

print("Generated inspection report and page images.")
