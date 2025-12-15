from pathlib import Path
from docling.document_converter import DocumentConverter
import sys
import json

def main():
    if len(sys.argv) < 2:
        print("Usage: python docling.py <filename.pdf>")
        return

    filename = sys.argv[1]
    source_pdf = Path("data") / filename

    if not source_pdf.exists():
        print(f"Error: File {source_pdf} does not exist in 'data/' folder.")
        return

    # Create output folder
    output_folder = Path("output") / source_pdf.stem
    output_folder.mkdir(parents=True, exist_ok=True)

    output_md = output_folder / f"{source_pdf.stem}.md"
    output_json = output_folder / f"{source_pdf.stem}.json"

    # Convert document
    converter = DocumentConverter()
    result = converter.convert(source_pdf)

    # Export Markdown
    output_md.write_text(result.document.export_to_markdown(), encoding="utf-8")

    # Export JSON
    doc_dict = result.document.export_to_dict()
    with output_json.open("w", encoding="utf-8") as json_file:
        json.dump(doc_dict, json_file, ensure_ascii=False, indent=4)

    print(f"✅ Conversion complete! Markdown saved to: {output_md.resolve()}")
    print(f"✅ Conversion complete! JSON saved to: {output_json.resolve()}")

if __name__ == "__main__":
    main()
