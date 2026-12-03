import pypdf
import sys

def verify_pdf():
    pdf_path = "FINALREPORT/PART-C_KRISHIAI_FINAL.pdf"
    reader = pypdf.PdfReader(pdf_path)
    total_pages = len(reader.pages)
    print(f"Total Pages in Part C PDF: {total_pages}")
    
    # Friend's project keywords that MUST NOT appear
    banned_terms = [
        "data compression", "backbone network", "brotli", "zstandard",
        "deflate", "optical fiber", "dense wavelength", "router hop", "middlebox"
    ]
    
    violations = []
    
    for idx, page in enumerate(reader.pages):
        text = page.extract_text() or ""
        lines = [l.strip() for l in text.split("\n") if l.strip()]
        
        # Check banned terms
        found_banned = [t for t in banned_terms if t in text.lower()]
        if found_banned:
            violations.append((idx + 1, found_banned))
            
        # Sample header/footer lines
        first_line = lines[0] if lines else "EMPTY"
        last_line = lines[-1] if lines else "EMPTY"
        
        if idx in [0, 1, 5, 10, 20, 30, 40, total_pages - 1]:
            print(f"Page {idx+1:02d}: Top: '{first_line[:50]}' | Bottom: '{last_line[:50]}'")
            
    if violations:
        print("\nWARNING: Banned terms found!")
        for p, terms in violations:
            print(f"  Page {p}: {terms}")
    else:
        print("\nPASSED: Zero contamination from friend's project detected!")
        
    print(f"\nVerification completed for {total_pages} pages.")

if __name__ == '__main__':
    verify_pdf()
