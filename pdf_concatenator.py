# ABOUTME: This script concatenates all PDF files in a specified input folder.
# ABOUTME: It outputs the combined PDF to a specified output folder.

import os
import argparse
from PyPDF2 import PdfMerger

def concatenate_pdfs(input_folder, output_path):
    """
    Concatenates all PDF files in the input_folder into a single PDF file
    and saves it to the output_path.
    """
    if not os.path.isdir(input_folder):
        print(f"Error: Input folder '{input_folder}' does not exist.")
        return

    pdf_filenames = [f for f in os.listdir(input_folder) if f.lower().endswith('.pdf')]
    if not pdf_filenames:
        print(f"No PDF files found in '{input_folder}'.")
        return

    # Get full paths and modification times, then sort by timestamp
    pdf_files_with_timestamps = []
    for filename in pdf_filenames:
        filepath = os.path.join(input_folder, filename)
        try:
            timestamp = os.path.getmtime(filepath)
            pdf_files_with_timestamps.append((filepath, timestamp))
        except Exception as e:
            print(f"Error getting timestamp for {filename}: {e}")
            continue

    pdf_files_with_timestamps.sort(key=lambda x: x[1]) # Sort by timestamp

    merger = PdfMerger()
    
    print(f"Concatenating PDFs from: {input_folder} (ordered by timestamp)")
    for filepath, _ in pdf_files_with_timestamps:
        filename = os.path.basename(filepath)
        try:
            merger.append(filepath)
            print(f"  - Added: {filename}")
        except Exception as e:
            print(f"Error adding {filename}: {e}")
            continue

    try:
        # Ensure the output directory exists
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir)
            print(f"Created output directory: {output_dir}")

        merger.write(output_path)
        merger.close()
        print(f"Successfully concatenated PDFs to: {output_path}")
    except Exception as e:
        print(f"Error writing concatenated PDF to {output_path}: {e}")

def main():
    parser = argparse.ArgumentParser(description="Concatenate multiple PDF files into a single PDF.")
    parser.add_argument(
        "-i", "--input",
        default=r"C:\Users\RAYRAH\Downloads\pdf-files",
        help="Path to the input folder containing PDF files."
    )
    parser.add_argument(
        "-o", "--output",
        default=r"C:\Users\RAYRAH\Downloads\combined.pdf",
        help="Path to the output PDF file (e.g., C:\\Users\\RAYRAH\\Downloads\\combined.pdf)."
    )
    args = parser.parse_args()

    concatenate_pdfs(args.input, args.output)

if __name__ == "__main__":
    main()
