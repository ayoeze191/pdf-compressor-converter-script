import os
import pdfplumber
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH


class ConversionError(Exception):
    """Raised when PDF to Word conversion fails."""
    pass


def convert_pdf_to_word(pdf_path: str, output_path: str) -> dict:
    if not os.path.exists(pdf_path):
        raise ConversionError(f"PDF file not found: {pdf_path}")

    try:
        doc = Document()

        normal_style = doc.styles["Normal"]
        normal_style.font.name = "Arial"
        normal_style.font.size = Pt(11)

        pages_processed = 0
        pages_skipped = 0

        with pdfplumber.open(pdf_path) as pdf:
            total_pages = len(pdf.pages)

            for page_number, page in enumerate(pdf.pages, start=1):
                text = page.extract_text()

                if not text or not text.strip():
                    pages_skipped += 1
                    continue

                lines = text.split("\n")

                for line in lines:
                    stripped = line.strip()
                    if not stripped:
                        doc.add_paragraph("")
                    else:
                        para = doc.add_paragraph(stripped)
                        para.alignment = WD_ALIGN_PARAGRAPH.LEFT

                if page_number < total_pages:
                    doc.add_page_break()

                pages_processed += 1

        if pages_processed == 0:
            raise ConversionError(
                "No readable text found in the PDF. "
                "The file may be image-based and requires OCR."
            )

        doc.save(output_path)

        return {
            "pages_processed": pages_processed,
            "pages_skipped": pages_skipped,
            "output_path": output_path,
            "filename": os.path.basename(output_path),
        }

    except ConversionError:
        raise
    except Exception as e:
        raise ConversionError(f"Conversion failed: {str(e)}") from e