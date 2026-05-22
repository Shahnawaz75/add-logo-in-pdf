📄 PDF Logo Adder (Transparent Overlay)

Add a transparent logo to every page of a PDF without breaking layout or background colors.

✨ Features
🖼️ Supports transparent PNG logos
🎚️ Adjustable size & opacity
📄 Works on multi-page PDFs
🎯 Auto placement (top-right corner)
🧼 Keeps original PDF quality intact
📦 Installation
pip install pillow PyPDF2 reportlab
🚀 Usage
Run Script
python script.py
Or Use in Code
from script import add_logo_to_pdf_with_transparency

add_logo_to_pdf_with_transparency(
    pdf_path="input.pdf",
    logo_path="logo.png",
    output_path="output.pdf",
    logo_size=40,
    opacity=0.9
)
⚙️ Parameters
Parameter	Description
pdf_path	Input PDF file
logo_path	Logo image (PNG recommended)
output_path	Output PDF file
logo_size	Size in mm (default: 40)
opacity	0 to 1 transparency
📌 Notes
Best results with PNG logos (transparent background)
JPEG logos are automatically converted
Logo is placed at top-right corner
Temporary files are auto-deleted
📂 Example Output
✓ Successfully added logo to all pages!
✓ Logo applied with transparency
