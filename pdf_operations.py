from pypdf import PdfReader, PdfWriter
import os
from PySide6.QtWidgets import QMessageBox
from typing import List, Optional, Dict, Any

class PdfOperations:
    """Class to handle PDF operations with proper error handling and validation."""
    
    @staticmethod
    def split_pdf(selection, parent=None) -> List[str]:
        """
        Split a PDF file with comprehensive error handling.
        
        Args:
            selection (dict): Contains file path, split method, and parameters
            parent: Parent widget for error dialogs
            
        Returns:
            List of output file paths, empty list on failure
        """
        file_path = selection["file"]
        method = selection["method"]
        param = selection["param"]
        save_to = selection.get("save_to")

        # Validate inputs
        if not file_path or not os.path.exists(file_path):
            PdfOperations.show_error("Invalid file path", "The selected file does not exist.", parent)
            return []
        
        if not save_to or not os.path.isdir(save_to):
            save_to = os.path.dirname(file_path)
            if not save_to:  # If still no directory, use current working directory
                save_to = os.getcwd()

        try:
            reader = PdfReader(file_path)
            if len(reader.pages) == 0:
                PdfOperations.show_error("Invalid PDF", "The selected PDF contains no pages.", parent)
                return []
                
            output_files = []
            # Generate base name for output files
            base_name = os.path.splitext(os.path.basename(file_path))[0]

            if method == "after_page":
                try:
                    page_num = int(param)
                    if page_num < 1 or page_num >= len(reader.pages):
                        PdfOperations.show_error(
                            "Invalid page number", 
                            f"Page number must be between 1 and {len(reader.pages)-1}.", 
                            parent
                        )
                        return []
                        
                    # First part - pages before the split point
                    writer1 = PdfWriter()
                    for i in range(page_num):
                        writer1.add_page(reader.pages[i])
                    out1 = os.path.join(save_to, f"{base_name}_part1.pdf")
                    with open(out1, "wb") as f:
                        writer1.write(f)
                    output_files.append(out1)

                    # Second part - pages after the split point
                    writer2 = PdfWriter()
                    for i in range(page_num, len(reader.pages)):
                        writer2.add_page(reader.pages[i])
                    out2 = os.path.join(save_to, f"{base_name}_part2.pdf")
                    with open(out2, "wb") as f:
                        writer2.write(f)
                    output_files.append(out2)

                except ValueError:
                    PdfOperations.show_error(
                        "Invalid input", 
                        "Please enter a valid page number.", 
                        parent
                    )
                    return []
                    
            elif method == "chunks":
                try:
                    chunks = int(param)
                    if chunks < 2:
                        PdfOperations.show_error(
                            "Invalid chunk count", 
                            "Chunks must be at least 2.", 
                            parent
                        )
                        return []
                    
                    # Calculate pages per chunk and split into equal parts
                    pages_per_chunk = len(reader.pages) // chunks
                    for c in range(chunks):
                        writer = PdfWriter()
                        start = c * pages_per_chunk
                        end = (c + 1) * pages_per_chunk if c < chunks - 1 else len(reader.pages)
                        for i in range(start, end):
                            writer.add_page(reader.pages[i])
                        out_path = os.path.join(save_to, f"{base_name}_chunk{c+1}.pdf")
                        with open(out_path, "wb") as f:
                            writer.write(f)
                        output_files.append(out_path)
                except ValueError:
                    PdfOperations.show_error(
                        "Invalid input", 
                        "Please enter a valid number of chunks.", 
                        parent
                    )
                    return []

            elif method == "every_n":
                try:
                    n = int(param)
                    if n < 1:
                        PdfOperations.show_error(
                            "Invalid page count", 
                            "N must be at least 1.", 
                            parent
                        )
                        return []
                    
                    # Split into parts with N pages each
                    for start in range(0, len(reader.pages), n):
                        writer = PdfWriter()
                        for i in range(start, min(start + n, len(reader.pages))):
                            writer.add_page(reader.pages[i])
                        out_path = os.path.join(save_to, f"{base_name}_part{start//n+1}.pdf")
                        with open(out_path, "wb") as f:
                            writer.write(f)
                        output_files.append(out_path)
                except ValueError:
                    PdfOperations.show_error(
                        "Invalid input", 
                        "Please enter a valid number of pages.", 
                        parent
                    )
                    return []
            else:
                PdfOperations.show_error(
                    "Invalid method", 
                    "Please select a valid split method.", 
                    parent
                )
                return []

            return output_files
            
        except Exception as e:
            PdfOperations.show_error(
                "PDF Processing Error", 
                f"An error occurred while processing the PDF: {str(e)}", 
                parent
            )
            return []
    
    @staticmethod
    def merge_pdfs(selection, parent=None) -> Optional[str]:
        """
        Merge multiple PDF files with comprehensive error handling.
        
        Args:
            selection (dict): Contains files to merge and output options
            parent: Parent widget for error dialogs
            
        Returns:
            Path to the merged PDF file if successful, None otherwise
        """
        files = selection.get("files", [])
        if not files:
            PdfOperations.show_error("No files selected", "Please select at least one PDF file to merge.", parent)
            return None

        # Validate all files exist
        for file_path in files:
            if not os.path.exists(file_path):
                PdfOperations.show_error(
                    "File not found", 
                    f"The file '{os.path.basename(file_path)}' does not exist.", 
                    parent
                )
                return None

        # Determine output folder
        output_folder = selection.get("output_folder") or os.path.dirname(files[0]) or os.getcwd()
        os.makedirs(output_folder, exist_ok=True)

        output_name = selection.get("output_name", "merged.pdf")
        if not output_name.lower().endswith('.pdf'):
            output_name += '.pdf'
            
        output_path = os.path.join(output_folder, output_name)

        # Check if file exists and overwrite is not enabled
        if os.path.exists(output_path) and not selection.get("overwrite", False):
            PdfOperations.show_error(
                "File exists", 
                f"The file '{output_name}' already exists. Please choose a different name or enable overwrite.", 
                parent
            )
            return None

        writer = PdfWriter()
        file_objs = []  # Keep track of open file objects for proper cleanup
        
        try:
            for idx, fpath in enumerate(files):
                try:
                    # Open each file for reading
                    fp = open(fpath, "rb")
                except Exception as e:
                    PdfOperations.show_error(
                        "File open error", 
                        f"Failed to open '{os.path.basename(fpath)}': {str(e)}", 
                        parent
                    )
                    # Cleanup opened files
                    for fo in file_objs:
                        try: 
                            fo.close()
                        except: 
                            pass
                    return None
                    
                file_objs.append(fp)

                try:
                    # Read the PDF
                    reader = PdfReader(fp)
                    
                    # Preserve bookmarks if requested
                    if selection.get("preserve_bookmarks", False) and reader.outline:
                        # Add bookmarks for this document
                        writer.add_outline_item(f"Document {idx+1}: {os.path.basename(fpath)}", len(writer.pages))
                    
                    # Append all pages
                    for page in reader.pages:
                        writer.add_page(page)
                        
                except Exception as e:
                    PdfOperations.show_error(
                        "PDF read error", 
                        f"Failed to read '{os.path.basename(fpath)}': {str(e)}", 
                        parent
                    )
                    # Cleanup opened files
                    for fo in file_objs:
                        try: 
                            fo.close()
                        except: 
                            pass
                    return None

                # Optionally insert a blank page between documents
                if selection.get("insert_blank", False) and idx != len(files) - 1:
                    # Try to grab the last page size from this document
                    try:
                        last_page = reader.pages[-1]
                        # Use the same page size for the blank page
                        try:
                            width = float(last_page.mediabox.width)
                            height = float(last_page.mediabox.height)
                            writer.add_blank_page(width=width, height=height)
                        except Exception:
                            writer.add_blank_page()
                    except Exception:
                        writer.add_blank_page()

            # Write the merged PDF to output file
            try:
                with open(output_path, "wb") as out_f:
                    # Optimize if requested
                    if selection.get("optimize", False):
                        writer.write(out_f)
                    else:
                        writer.write(out_f)
            except Exception as e:
                PdfOperations.show_error(
                    "Write error", 
                    f"Failed to write output file: {str(e)}", 
                    parent
                )
                return None
                
            writer.close()
            return output_path

        finally:
            # Ensure all files are properly closed
            for fo in file_objs:
                try:
                    fo.close()
                except Exception:
                    pass

    @staticmethod
    def show_error(title, message, parent=None):
        """Show an error message dialog."""
        msg = QMessageBox(parent)
        msg.setIcon(QMessageBox.Critical)
        msg.setWindowTitle(title)
        msg.setText(message)
        msg.exec()
    
    @staticmethod
    def show_success(title, message, parent=None):
        """Show a success message dialog."""
        msg = QMessageBox(parent)
        msg.setIcon(QMessageBox.Information)
        msg.setWindowTitle(title)
        msg.setText(message)
        msg.exec()