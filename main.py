"""
PDF Merger - Combine multiple PDFs into one.
"""
import os
import sys
from typing import List
import PyPDF2

class PDFMerger:
    def __init__(self):
        self.merger = PyPDF2.PdfMerger()

    def add_file(self, filepath: str):
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"{filepath} not found")
        self.merger.append(filepath)
        print(f"Added: {filepath}")

    def add_files(self, files: List[str]):
        for f in files:
            self.add_file(f)

    def merge(self, output: str = "merged.pdf"):
        self.merger.write(output)
        self.merger.close()
        print(f"Merged PDF saved as: {output}")

def main():
    merger = PDFMerger()
    if len(sys.argv) < 2:
        print("Usage: python main.py file1.pdf file2.pdf ...")
        return
    merger.add_files(sys.argv[1:])
    merger.merge()

if __name__ == "__main__":
    main()
