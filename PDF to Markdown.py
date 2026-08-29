import pdfplumber

def extract_text_from_pdf(pdf_path):
    all_text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            # Extract text with layout preserving its structure
            text = page.extract_text(x_tolerance=2, y_tolerance=2)
            if text:
                # Add a Markdown horizontal rule between pages for clarity
                all_text += text + "\n\n---\n\n"
    return all_text

# Example: Get the text from your PDF
pdf_content = extract_text_from_pdf("Banana-Nutmeg Smoothie.pdf")

def save_as_markdown(content, output_md_path):
    try:
        # Open the file in write mode ('w') and specify UTF-8 encoding
        with open(output_md_path, 'w', encoding='utf-8') as md_file:
            md_file.write(content)
        print(f"Successfully converted PDF content to {output_md_path}")
    except IOError as e:
        print(f"Error writing file: {e}")

# Example: Save the extracted content to a new file
save_as_markdown(pdf_content, "Banana-Nutmeg Smoothie.md")
