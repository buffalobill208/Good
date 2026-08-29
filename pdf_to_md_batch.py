import pdfplumber
import re
from pathlib import Path

src_folder = Path('.')
ignored_dirs = {'.venv', '.git', '__pycache__'}


def should_skip(path: Path) -> bool:
    return any(part in ignored_dirs for part in path.parts)


def clean_layout_text(text):
    # layout=True preserves column order (avoids interleaving two-column
    # PDFs) but pads with whitespace to hold each character's x-position.
    # Collapse that padding back down for readable single-column output.
    lines = (re.sub(r' {2,}', ' ', line).strip() for line in text.splitlines())
    return "\n".join(line for line in lines if line)


pdf_files = [f for f in src_folder.rglob('*.pdf') if not should_skip(f)]

def sanitize_filename(filename):
    # Remove or replace characters not suitable for markdown/image filenames
    return filename.replace(' ', '_').replace('|', '').replace('&', 'and')

def extract_images(page, base_name, image_dir):
    images_md = []
    for i, img in enumerate(page.images):
        x0, top, x1, bottom = img['x0'], img['top'], img['x1'], img['bottom']
        cropped = page.crop((x0, top, x1, bottom))
        img_obj = cropped.to_image(resolution=150)
        img_filename = f"{base_name}_page{page.page_number}_img{i}.png"
        image_path = image_dir / img_filename
        img_obj.save(image_path, format="PNG")
        images_md.append(f'![Image](./{img_filename})')
    return images_md

for pdf_path in pdf_files:
    md_file = pdf_path.with_suffix('.md')
    base_name = sanitize_filename(pdf_path.stem)
    all_text = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text(layout=True)
            images_md = extract_images(page, base_name, pdf_path.parent)
            if text:
                all_text.append(clean_layout_text(text))
            if images_md:
                all_text.extend(images_md)
    text_md = "\n\n".join(all_text)
    md_content = f"# {pdf_path.stem}\n\n{text_md}"
    with open(md_file, "w", encoding="utf-8") as f:
        f.write(md_content)
    print(f"Converted '{pdf_path}' to '{md_file}' with markdown formatting and image references.")
