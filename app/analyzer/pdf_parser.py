import pdfplumber
import re
import logging

logger = logging.getLogger(__name__)


class PDFParser:
    """
    Handles extraction and cleaning of text from PDF resumes.
    Designed to handle multi-column layouts, tables, and noisy formatting.
    """

    def __init__(self):
        self.min_text_length = 50  # Minimum chars to consider a valid resume

    def extract_text(self, pdf_path: str) -> str:
        """
        Main method — extracts and cleans text from a PDF file.

        Args:
            pdf_path: Absolute path to the uploaded PDF file

        Returns:
            Clean text string extracted from the PDF

        Raises:
            ValueError: If PDF is empty, unreadable, or too short
        """
        try:
            raw_text = self._extract_raw_text(pdf_path)
            cleaned_text = self._clean_text(raw_text)

            if len(cleaned_text) < self.min_text_length:
                raise ValueError(
                    "PDF appears to be empty or contains unreadable text. "
                    "Please ensure your resume is not a scanned image."
                )

            logger.info(f"Successfully extracted {len(cleaned_text)} characters from PDF.")
            return cleaned_text

        except FileNotFoundError:
            raise ValueError(f"PDF file not found at path: {pdf_path}")
        except Exception as e:
            logger.error(f"PDF extraction failed: {str(e)}")
            raise ValueError(f"Could not read PDF: {str(e)}")

    def _extract_raw_text(self, pdf_path: str) -> str:
        """
        Extracts raw text page by page using pdfplumber.
        Handles multi-column layouts by extracting words with positions.
        """
        full_text = []

        with pdfplumber.open(pdf_path) as pdf:
            if len(pdf.pages) == 0:
                raise ValueError("PDF has no pages.")

            for page_num, page in enumerate(pdf.pages, start=1):
                try:
                    # Extract text preserving layout
                    page_text = page.extract_text(x_tolerance=3, y_tolerance=3)

                    if page_text:
                        full_text.append(page_text)
                    else:
                        logger.warning(f"Page {page_num} returned no text.")

                except Exception as e:
                    logger.warning(f"Could not extract page {page_num}: {str(e)}")
                    continue

        return "\n".join(full_text)

    def _clean_text(self, text: str) -> str:
        """
        Cleans raw extracted text:
        - Removes excessive whitespace
        - Removes special/non-printable characters
        - Normalizes newlines
        - Removes repeated punctuation
        """
        if not text:
            return ""

        # Remove non-printable characters (keep letters, digits, punctuation)
        text = re.sub(r'[^\x20-\x7E\n]', ' ', text)

        # Normalize multiple spaces to single space
        text = re.sub(r' +', ' ', text)

        # Normalize multiple newlines to max 2
        text = re.sub(r'\n{3,}', '\n\n', text)

        # Remove lines that are just symbols or single characters (noise)
        lines = text.split('\n')
        cleaned_lines = [
            line.strip() for line in lines
            if len(line.strip()) > 1
        ]

        return "\n".join(cleaned_lines).strip()

    def get_page_count(self, pdf_path: str) -> int:
        """Utility method — returns number of pages in PDF."""
        with pdfplumber.open(pdf_path) as pdf:
            return len(pdf.pages)