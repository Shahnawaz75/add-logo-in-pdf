import os
from pathlib import Path
from PIL import Image
from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from io import BytesIO

def add_logo_to_pdf_with_transparency(pdf_path, logo_path, output_path, logo_size=40, opacity=0.9):
    """
    Add PNG logo to every page of PDF with proper transparency handling.
    Preserves background colors and doesn't mess up the PDF.
    
    Args:
        pdf_path: Path to input PDF
        logo_path: Path to PNG logo
        output_path: Path to save output PDF
        logo_size: Size of logo in mm (default: 40mm)
        opacity: Logo opacity 0-1 (default: 0.9, allowing background to show through)
    """
    
    pdf_path = Path(pdf_path)
    logo_path = Path(logo_path)
    output_path = Path(output_path)
    
    if not pdf_path.exists():
        print(f"✗ Error: PDF file '{pdf_path}' not found!")
        return False
    
    if not logo_path.exists():
        print(f"✗ Error: Logo file '{logo_path}' not found!")
        return False
    
    print(f"PDF: {pdf_path.name}")
    print(f"Logo: {logo_path.name}")
    print(f"Logo Size: {logo_size}mm")
    print(f"Opacity: {opacity * 100:.0f}%")
    print(f"Output: {output_path.name}")
    print()
    
    try:
        # Load and prepare logo
        print("Loading logo with transparency...")
        logo_img = Image.open(logo_path)
        
        # Ensure logo has alpha channel (transparency)
        if logo_img.mode != 'RGBA':
            logo_img = logo_img.convert('RGBA')
        
        # Apply opacity to the alpha channel
        if opacity < 1.0:
            alpha = logo_img.split()[3]
            alpha = alpha.point(lambda p: int(p * opacity))
            logo_img.putalpha(alpha)
        
        # Resize logo
        logo_pixels = int(logo_size * 3.78)  # mm to pixels
        logo_img.thumbnail((logo_pixels, logo_pixels), Image.Resampling.LANCZOS)
        
        # Save temporary logo with transparency
        temp_logo = Path(output_path.parent) / "temp_logo_transparent.png"
        logo_img.save(temp_logo, 'PNG')
        
        # Read the input PDF
        print("Reading PDF...")
        reader = PdfReader(str(pdf_path))
        writer = PdfWriter()
        
        total_pages = len(reader.pages)
        print(f"Processing {total_pages} pages...\n")
        
        # Get page dimensions
        first_page = reader.pages[0]
        page_width = float(first_page.mediabox.width)
        page_height = float(first_page.mediabox.height)
        
        margin = 15
        
        # Process each page
        for page_num, page in enumerate(reader.pages, 1):
            # Create overlay with logo using transparency
            packet = BytesIO()
            can = canvas.Canvas(packet, pagesize=(page_width, page_height))
            
            # Position logo at top-right corner
            logo_pixels_actual = int(logo_size * 3.78)
            x_pos = page_width - logo_pixels_actual - margin
            y_pos = page_height - logo_pixels_actual - margin
            
            # Draw logo with transparency support
            can.drawImage(str(temp_logo), x_pos, y_pos, 
                         width=logo_pixels_actual, height=logo_pixels_actual,
                         preserveAspectRatio=True, mask='auto')
            
            can.save()
            packet.seek(0)
            
            # Merge logo layer with original page
            logo_pdf = PdfReader(packet)
            logo_page = logo_pdf.pages[0]
            page.merge_page(logo_page)
            writer.add_page(page)
            
            # Progress indicator
            if (page_num) % 5 == 0 or page_num == total_pages:
                print(f"  ✓ Page {page_num}/{total_pages} done")
        
        # Write output PDF
        print(f"\nSaving output PDF...")
        with open(output_path, 'wb') as output_file:
            writer.write(output_file)
        
        # Clean up temporary file
        if temp_logo.exists():
            temp_logo.unlink()
        
        # Check output
        if output_path.exists():
            output_size_mb = output_path.stat().st_size / (1024 * 1024)
            print(f"\n✓ Successfully added logo to all pages!")
            print(f"  Pages processed: {total_pages}")
            print(f"  Logo position: Top-right corner")
            print(f"  Output size: {output_size_mb:.2f} MB")
            print(f"  Location: {output_path}")
            print(f"\n✓ Logo applied with transparency - background preserved!")
            return True
        else:
            print("✗ Output file was not created!")
            return False
            
    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    # Paths
    pdf_file = "final/name.pdf"
    logo_file = "final/name.jpeg"
    output_file = "final/nameoutput.pdf"
    
    add_logo_to_pdf_with_transparency(pdf_file, logo_file, output_file, logo_size=40, opacity=0.9)
