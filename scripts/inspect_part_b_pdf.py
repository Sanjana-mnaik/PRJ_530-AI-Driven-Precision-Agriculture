import pypdf

def verify_pdf():
    pdf_path = "FINALREPORT/PART-B_KRISHIAI_FINAL.pdf"
    reader = pypdf.PdfReader(pdf_path)
    print(f"Total Pages: {len(reader.pages)}")
    
    aehms_terms = ["aehms", "soldier", "military", "tactical", "battlefield", "telemedicine", "pulse oximeter"]
    
    for page_idx, page in enumerate(reader.pages):
        text = page.extract_text() or ""
        lines = [l.strip() for l in text.split("\n") if l.strip()]
        first_few = lines[:3]
        last_few = lines[-3:]
        print(f"\n--- PAGE {page_idx + 1} (len: {len(text.strip())} chars) ---")
        print(f"Header/Top: {first_few}")
        print(f"Footer/Bottom: {last_few}")
        
        # Check for any lingering AEHMS terms
        found_aehms = [t for t in aehms_terms if t in text.lower()]
        if found_aehms:
            print(f"WARNING: Found AEHMS terms on Page {page_idx + 1}: {found_aehms}")
            
    print("\nPDF verification complete.")

if __name__ == "__main__":
    verify_pdf()
