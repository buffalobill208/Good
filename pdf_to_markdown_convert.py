import pdfplumber
import os

pdf_file = "Banana-Nutmeg Smoothie.pdf"
md_file = pdf_file.replace(".pdf", ".md")

with pdfplumber.open(pdf_file) as pdf:
    all_text = []
    for page in pdf.pages:
        text = page.extract_text()
        if text:
            all_text.append(text)

# Join the extracted text with double newlines for markdown paragraphs
text_md = "\n\n".join(all_text)

# Basic header as filename
md_content = f"# {os.path.splitext(pdf_file)[0]}\n\n{text_md}"

with open(md_file, "w", encoding="utf-8") as f:
    f.write(md_content)

print(f"Converted '{pdf_file}' to '{md_file}' with basic markdown formatting.")
