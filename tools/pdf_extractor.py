"""PDF text extraction tool."""
import os


def extract_pdf_text(filepath: str) -> str:
    """
    Extract text content from a PDF or text file.
    
    Args:
        filepath: Path to the file to extract text from.
        
    Returns:
        Extracted text content from the file.
    """
    if not os.path.exists(filepath):
        return f"Error: File not found at {filepath}"
    
    if filepath.lower().endswith('.pdf'):
        try:
            from PyPDF2 import PdfReader
            reader = PdfReader(filepath)
            text_parts = [page.extract_text() for page in reader.pages if page.extract_text()]
            return "\n".join(text_parts) if text_parts else "No text found in PDF"
        except Exception as e:
            return f"Error extracting PDF: {str(e)}"
    else:
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            return f"Error reading file: {str(e)}"
