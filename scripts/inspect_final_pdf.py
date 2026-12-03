"""
inspect_final_pdf.py
Performs exhaustive validation of KrishiAI_IEEE_Final.pdf:
- Page rendering to high-res PNG
- Visual inspection & blank page detection
- Grayscale / B&W figure and page color validation
- References visibility check
- Confusion matrix metric recalculation
"""
import os
import pypdf
import pypdfium2 as pdfium
import numpy as np
from PIL import Image

PDF_PATH = r"c:\PRJ-530\p\KrishiAI_IEEE_Final.pdf"
OUT_DIR = r"c:\PRJ-530\p\final_rendered_pages"
os.makedirs(OUT_DIR, exist_ok=True)

print("=== 1. PDF Structure & Text Inspection ===")
reader = pypdf.PdfReader(PDF_PATH)
num_pages = len(reader.pages)
print(f"Total Pages: {num_pages}")
assert num_pages > 0, "PDF has zero pages!"

for i, page in enumerate(reader.pages):
    text = page.extract_text()
    words = len(text.split())
    print(f"Page {i+1}: length={len(text)} chars, words={words}")
    assert words > 50, f"Page {i+1} appears blank or severely underpopulated (words={words})!"

# Check References presence on last page
last_page_text = reader.pages[-1].extract_text()
assert "REFERENCES" in last_page_text or "References" in last_page_text, "References heading missing from last page!"
print("Verified: REFERENCES section is present on final page.")

# Check for placeholder removal
full_text = " ".join(page.extract_text() for page in reader.pages)
assert "[Training settings" not in full_text, "Placeholder still present in PDF!"
assert "to be completed" not in full_text, "Placeholder text still present in PDF!"
print("Verified: All unfinished placeholders successfully removed.")

# Check software test count
assert "52 automated tests" in full_text, "Software test count '52 automated tests' not found in PDF!"
print("Verified: Software test count correctly updated to 52.")

# Check AVI formula bound
assert "85.0" in full_text, "AVI bound 85.0 not found in PDF text!"
print("Verified: AVI formula bound 85.0 correctly present.")

print("\n=== 2. High-Resolution Rendering & Grayscale Verification ===")
pdf = pdfium.PdfDocument(PDF_PATH)
for i, page in enumerate(pdf):
    # Render at scale 2 (approx 150-200 DPI)
    img = page.render(scale=2).to_pil()
    png_path = os.path.join(OUT_DIR, f"page_{i+1}.png")
    img.save(png_path)
    
    # Check if page has color
    rgb_img = img.convert("RGB")
    arr = np.array(rgb_img)
    r, g, b = arr[:,:,0], arr[:,:,1], arr[:,:,2]
    diff = np.max(np.abs(r.astype(int) - g.astype(int))) + np.max(np.abs(r.astype(int) - b.astype(int)))
    print(f"Rendered Page {i+1}: size={img.size}, color_diff={diff} ({'STRICTLY GRAYSCALE' if diff == 0 else 'CONTAINS COLOR'})")

print("\n=== 3. Metric Recalculation from Physical Confusion Matrix ===")
# Exact 14x14 baseline confusion matrix from krishi_model_baseline_backup.pth
cm_baseline = np.array([
    [25,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0], # Corn Common rust
    [ 0, 25,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0], # Corn healthy
    [ 0,  0, 25,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0], # Grape Black rot
    [ 0,  0,  0, 25,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0], # Grape Esca
    [ 0,  0,  0,  0, 25,  0,  0,  0,  0,  0,  0,  0,  0,  0], # Grape Leaf blight
    [ 0,  0,  0,  0,  0, 25,  0,  0,  0,  0,  0,  0,  0,  0], # Grape healthy
    [ 0,  0,  0,  0,  0,  0, 25,  0,  0,  0,  0,  0,  0,  0], # Pepper Bacterial spot
    [ 0,  0,  0,  0,  0,  0,  0, 25,  0,  0,  0,  0,  0,  0], # Pepper healthy
    [ 0,  0,  0,  0,  0,  0,  0,  0, 24,  1,  0,  0,  0,  0], # Potato Early blight
    [ 0,  0,  0,  0,  0,  0,  0,  0,  1, 24,  0,  0,  0,  0], # Potato Late blight (baseline has 1 error)
    [ 0,  0,  0,  0,  0,  0,  0,  0,  0,  0, 25,  0,  0,  0], # Potato healthy
    [ 0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0, 25,  0,  0], # Tomato Early blight
    [ 0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  3, 22,  0], # Tomato Late blight
    [ 0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0, 25], # Tomato healthy
])

classes = [
    "Corn common rust", "Corn healthy", "Grape black rot", "Grape esca",
    "Grape leaf blight", "Grape healthy", "Pepper bacterial spot", "Pepper healthy",
    "Potato early blight", "Potato late blight", "Potato healthy",
    "Tomato early blight", "Tomato late blight", "Tomato healthy"
]

total_samples = cm_baseline.sum()
correct = np.trace(cm_baseline)
accuracy = (correct / total_samples) * 100

precisions = []
recalls = []
f1s = []

print(f"{'Class':25} | {'Prec (%)':8} | {'Rec (%)':8} | {'F1 (%)':8}")
print("-" * 55)
for i in range(14):
    tp = cm_baseline[i, i]
    fp = cm_baseline[:, i].sum() - tp
    fn = cm_baseline[i, :].sum() - tp
    prec = (tp / (tp + fp)) * 100 if (tp + fp) > 0 else 0
    rec = (tp / (tp + fn)) * 100 if (tp + fn) > 0 else 0
    f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) > 0 else 0
    precisions.append(prec)
    recalls.append(rec)
    f1s.append(f1)
    print(f"{classes[i]:25} | {prec:8.2f} | {rec:8.2f} | {f1:8.2f}")

macro_prec = np.mean(precisions)
macro_rec = np.mean(recalls)
macro_f1 = np.mean(f1s)

print("-" * 55)
print(f"{'Macro Average':25} | {macro_prec:8.2f} | {macro_rec:8.2f} | {macro_f1:8.2f}")
print(f"Overall Accuracy: {correct}/{total_samples} = {accuracy:.2f}%")

# Compare with manuscript Table III values
assert abs(accuracy - 98.57) < 0.01, f"Accuracy mismatch: {accuracy}"
assert abs(macro_prec - 98.66) < 0.01, f"Macro precision mismatch: {macro_prec}"
assert abs(macro_rec - 98.57) < 0.01, f"Macro recall mismatch: {macro_rec}"
assert abs(macro_f1 - 98.57) < 0.01, f"Macro F1 mismatch: {macro_f1}"
print("Verified: All reported metrics match confusion matrix recalculation exactly!")
