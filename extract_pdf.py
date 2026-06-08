#!/usr/bin/env python3
import sys
import os

def try_pypdf2(file_path):
    try:
        import PyPDF2
        print("\n=== Trying PyPDF2 ===")
        with open(file_path, 'rb') as f:
            reader = PyPDF2.PdfReader(f)
            text = ""
            print(f"Number of pages: {len(reader.pages)}")
            for i, page in enumerate(reader.pages):
                page_text = page.extract_text()
                if i < 10:
                    print(f"\n--- Page {i+1} ---")
                    print(page_text[:1500])
                text += page_text + "\n"
            return text
    except Exception as e:
        print(f"PyPDF2 failed: {e}")
        return None

def try_pdftotext(file_path):
    try:
        print("\n=== Trying pdftotext ===")
        import subprocess
        result = subprocess.run(['pdftotext', '-enc', 'UTF-8', file_path, '-'], capture_output=True, text=True)
        if result.returncode == 0:
            text = result.stdout
            print(f"\nFirst 2000 characters:\n{text[:2000]}")
            return text
        else:
            print(f"pdftotext failed: {result.stderr}")
            return None
    except Exception as e:
        print(f"pdftotext not found or failed: {e}")
        return None

def main():
    files = [
        'نحو 3ث.pdf',
        'نحو 3ثانوي.pdf'
    ]
    
    for filename in files:
        if os.path.exists(filename):
            print(f"\n{'='*60}")
            print(f"Processing: {filename}")
            print('='*60)
            
            text = try_pdftotext(filename)
            if text:
                output_file = filename.replace('.pdf', '_extracted.txt')
                with open(output_file, 'w', encoding='utf-8') as f:
                    f.write(text)
                print(f"\nSaved to: {output_file}")
                continue
                
            text = try_pypdf2(filename)
            if text:
                output_file = filename.replace('.pdf', '_extracted.txt')
                with open(output_file, 'w', encoding='utf-8') as f:
                    f.write(text)
                print(f"\nSaved to: {output_file}")

if __name__ == "__main__":
    main()
