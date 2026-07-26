"""
Document Parser Module
Handles text extraction from PDF, DOCX, and TXT files
"""
import os
from pathlib import Path
from typing import Optional
import PyPDF2
from docx import Document


class DocumentParser:
    """Parse and extract text from various document formats"""
    
    @staticmethod
    def extract_text(file_path: str) -> str:
        """
        Extract text from a document based on file extension
        
        Args:
            file_path: Path to the document file
            
        Returns:
            Extracted text as string
            
        Raises:
            ValueError: If file format is not supported
            FileNotFoundError: If file doesn't exist
        """
        path = Path(file_path)
        
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        extension = path.suffix.lower()
        
        if extension == '.pdf':
            return DocumentParser._extract_from_pdf(file_path)
        elif extension == '.docx':
            return DocumentParser._extract_from_docx(file_path)
        elif extension == '.txt':
            return DocumentParser._extract_from_txt(file_path)
        else:
            raise ValueError(f"Unsupported file format: {extension}")
    
    @staticmethod
    def _extract_from_pdf(file_path: str) -> str:
        """Extract text from PDF file"""
        text = ""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
        except Exception as e:
            raise ValueError(f"Error reading PDF: {str(e)}")
        
        return text.strip()
    
    @staticmethod
    def _extract_from_docx(file_path: str) -> str:
        """Extract text from DOCX file"""
        try:
            doc = Document(file_path)
            text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
        except Exception as e:
            raise ValueError(f"Error reading DOCX: {str(e)}")
        
        return text.strip()
    
    @staticmethod
    def _extract_from_txt(file_path: str) -> str:
        """Extract text from TXT file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                text = file.read()
        except UnicodeDecodeError:
            # Try with different encoding if UTF-8 fails
            with open(file_path, 'r', encoding='latin-1') as file:
                text = file.read()
        except Exception as e:
            raise ValueError(f"Error reading TXT: {str(e)}")
        
        return text.strip()
    
    @staticmethod
    def clean_text(text: str) -> str:
        """
        Clean extracted text by removing extra whitespace and special characters
        
        Args:
            text: Raw text to clean
            
        Returns:
            Cleaned text
        """
        # Remove multiple spaces
        text = ' '.join(text.split())
        
        # Remove multiple newlines
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        text = '\n'.join(lines)
        
        return text
    
    @staticmethod
    def save_text(text: str, output_path: str) -> None:
        """
        Save extracted text to a file
        
        Args:
            text: Text to save
            output_path: Path where to save the text
        """
        with open(output_path, 'w', encoding='utf-8') as file:
            file.write(text)


def parse_document(file_path: str, clean: bool = True) -> str:
    """
    Convenience function to parse a document
    
    Args:
        file_path: Path to document
        clean: Whether to clean the extracted text
        
    Returns:
        Extracted (and optionally cleaned) text
    """
    parser = DocumentParser()
    text = parser.extract_text(file_path)
    
    if clean:
        text = parser.clean_text(text)
    
    return text


if __name__ == "__main__":
    # Test the parser
    import sys
    
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        try:
            text = parse_document(file_path)
            print(f"Successfully extracted {len(text)} characters")
            print("\nFirst 500 characters:")
            print(text[:500])
        except Exception as e:
            print(f"Error: {e}")
    else:
        print("Usage: python document_parser.py <file_path>")
