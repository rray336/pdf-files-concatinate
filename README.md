# PDF Concatenator Script

This Python script allows Rahul to concatenate multiple PDF files from a specified input folder into a single PDF file. The resulting combined PDF is then saved to a designated output location.

## Features

*   **Batch Concatenation**: Merges all PDF files found in a given directory.
*   **Timestamp Ordering**: PDF files are concatenated in the order of their last modification timestamp, ensuring a consistent output sequence.
*   **Customizable Paths**: Supports command-line arguments for specifying input and output paths.
*   **Error Handling**: Includes checks for non-existent input folders and absence of PDF files.

## Usage

To run the script, navigate to the directory containing `pdf_concatenator.py` in Rahul's terminal and execute the following command:

```bash
python pdf_concatenator.py
```

### Default Paths

*   **Input Folder**: `C:\Users\RAYRAH\Downloads\pdf-files`
*   **Output File**: `C:\Users\RAYRAH\Downloads\combined.pdf`

The script will look for all `.pdf` files in the default input folder, concatenate them in order of their modification timestamp, and save the combined PDF to the default output path.

### Custom Paths

Rahul can specify custom input and output paths using the `-i` (or `--input`) and `-o` (or `--output`) arguments:

```bash
python pdf_concatenator.py -i "path/to/your/input/folder" -o "path/to/your/output/file.pdf"
```

**Example:**

```bash
python pdf_concatenator.py -i "C:\MyDocuments\PDFs_to_combine" -o "C:\MyReports\Quarterly_Report.pdf"
```

## Requirements

The script requires the `PyPDF2` library. If Rahul does not have it installed, it can be installed using pip:

```bash
pip install PyPDF2
