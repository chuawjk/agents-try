"""
Utility functions for Tokyo Travel Planner

Shared utilities for file handling, document loading, and mockdata creation.
"""

from pathlib import Path
from llama_index.core import Document


def create_mock_files(culture_content: str, logistics_content: str) -> None:
    """
    Create mock data files if they don't already exist.
    
    Args:
        culture_content: Content for culture_guide.txt
        logistics_content: Content for logistics_prices.txt
    """
    culture_file = Path("culture_guide.txt")
    logistics_file = Path("logistics_prices.txt")
    
    if not culture_file.exists():
        with open(culture_file, "w", encoding="utf-8") as f:
            f.write(culture_content)
        print(f"✓ Created {culture_file}")
    
    if not logistics_file.exists():
        with open(logistics_file, "w", encoding="utf-8") as f:
            f.write(logistics_content)
        print(f"✓ Created {logistics_file}")


def load_documents_from_file(file_path: str) -> list[Document]:
    """
    Load documents from a text file.
    
    Args:
        file_path: Path to the text file
        
    Returns:
        List containing a single Document with the file contents
    """
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    return [Document(text=content, metadata={"source": file_path})]
