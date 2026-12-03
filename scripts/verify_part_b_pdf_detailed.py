import pypdf

def verify_part_b_pdf():
    pdf_path = "FINALREPORT/PART-B_KRISHIAI_FINAL.pdf"
    reader = pypdf.PdfReader(pdf_path)
    total_pages = len(reader.pages)
    print(f"Total Pages in Part B PDF: {total_pages}")
    
    # Banned terms from friend's project
    banned_terms = [
        "data compression", "backbone network", "brotli", "zstandard",
        "deflate", "optical fiber", "dense wavelength", "router hop", "middlebox", "fastapi"
    ]
    
    for idx, page in enumerate(reader.pages):
        text = page.extract_text() or ""
        lines = [l.strip() for l in text.split("\n") if l.strip()]
        first_few = lines[:3] if lines else []
        last_few = lines[-2:] if lines else []
        
        # Check banned terms
        found = [t for t in banned_terms if t in text.lower()]
        status = "PASSED" if not found else f"FAILED ({found})"
        
        print(f"\n--- PAGE {idx+1} ({status}) | Chars: {len(text.strip())} ---")
        print(f"  Top: {first_few}")
        print(f"  Bottom: {last_few}")

if __name__ == '__main__':
    verify_part_b_pdf()
