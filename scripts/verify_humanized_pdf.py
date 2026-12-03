import os
import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import pypdf
import pypdfium2 as pdfium
import numpy as np

pdf_path = r"c:\PRJ-530\p\KrishiAI_IEEE_Humanized.pdf"
reader = pypdf.PdfReader(pdf_path)
page_count = len(reader.pages)
print(f"Total pages: {page_count}")

# Render pages to inspect layout and color
output_dir = r"c:\PRJ-530\p\humanized_rendered_pages"
os.makedirs(output_dir, exist_ok=True)

pdf = pdfium.PdfDocument(pdf_path)
print(f"Checking {page_count} pages with pypdfium2...")

for i in range(page_count):
    page = pdf[i]
    # Render at 200 DPI
    image = page.render(scale=200/72).to_pil()
    img_path = os.path.join(output_dir, f"page_{i+1}.png")
    image.save(img_path)
    
    # Check grayscale
    arr = np.array(image)
    if len(arr.shape) == 3 and arr.shape[2] >= 3:
        r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]
        diff_rg = np.max(np.abs(r.astype(int) - g.astype(int)))
        diff_gb = np.max(np.abs(g.astype(int) - b.astype(int)))
        max_diff = max(diff_rg, diff_gb)
        print(f"Page {i+1}: max color diff = {max_diff} ({'STRICT GRAYSCALE' if max_diff == 0 else 'COLOR DETECTED!'})")
    else:
        print(f"Page {i+1}: single channel / grayscale")

# Inspect text of last page
print("\n--- Page 5 Text Preview ---")
if page_count >= 5:
    p5_text = reader.pages[4].extract_text()
    print("Page 5 length:", len(p5_text))
    print(p5_text[:500])
    print("...")
    print(p5_text[-500:])
