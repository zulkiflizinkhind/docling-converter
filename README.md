# Docling PDF Converter

A simple Python tool to convert PDF documents to **Markdown** and **JSON** using [Docling](https://pypi.org/project/docling/).

---

## Project Structure

```plaintext
docling_project/
├── data/                   # Place your PDF files here
├── output/                 # Converted files saved here
├── docling_converter.py    # Main script
├── requirements.txt        # Python dependencies
└── README.md               # This file
```

---

## Setup

1. **Clone the repository** or copy the project folder to your machine.

2. **Create a virtual environment (optional but recommended)**

```bash
python -m venv venv
# Activate venv:
# Linux/macOS: source venv/bin/activate
# Windows: venv\Scripts\activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

---

## Usage

1. Put your PDF file into the `data/` folder.

2. Run the converter:

```bash
python docling_converter.py <filename.pdf>
```

Example:

```bash
python docling_converter.py invoice-sample.pdf
```

3. Output will be saved in `output/<filename>/` folder as:

- `<filename>.md` → Markdown version
- `<filename>.json` → JSON version

---

## Notes

- Make sure your PDF file exists in the `data/` folder before running.
- You can convert multiple files by running the script multiple times.

---

## License

MIT License
