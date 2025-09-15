from PySide6.QtWidgets import QFileDialog, QMenuBar, QDialog, QMessageBox
from PySide6.QtGui import QAction
from split_pdf_dialog import SplitPdfDialog
from merge_pdf_dialog import MergePdfDialog
import os
import subprocess
import platform

class MenuBar(QMenuBar):
    """
    Custom menu bar for the PDF Organizer application.
    Handles file operations and provides access to PDF manipulation features.
    Now always enabled for better user experience.
    """
    def __init__(self, main_window, parent=None):
        super().__init__(parent or main_window)
        self.main_window = main_window

        # Create menus
        self.file_menu = self.addMenu("File")
        self.edit_menu = self.addMenu("Edit")

        # Initialize UI components
        self.initUI()

    def initUI(self):
        """Initialize the menu items and their connections."""
        # File menu actions
        select_single_pdf_action = self.file_menu.addAction("Select PDF File")
        select_single_pdf_action.triggered.connect(self.select_single_pdf)

        select_multiple_pdfs_action = self.file_menu.addAction("Select Multiple PDF Files")
        select_multiple_pdfs_action.triggered.connect(self.select_multiple_pdf)  

        quit_action = self.file_menu.addAction("Quit")
        quit_action.triggered.connect(self.quit)

        # Edit menu actions - ALWAYS ENABLED for better UX
        self.merge_pdfs_action = QAction("Merge PDFs", self)
        self.split_pdf_action = QAction("Split PDF", self)

        self.edit_menu.addAction(self.merge_pdfs_action)
        self.edit_menu.addAction(self.split_pdf_action)

        # Connect actions to their handlers
        self.merge_pdfs_action.triggered.connect(self.open_merge_dialog)
        self.split_pdf_action.triggered.connect(self.open_split_dialog)

    def select_single_pdf(self):
        """Open a dialog to select a single PDF file."""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select PDF File",
            "",  # Default directory
            "PDF Files (*.pdf);;All Files (*.*)"
        )
        if file_path:
            # Pass the selected file to the main window
            self.main_window.update_file_path(file_path)
        else:
            print("No file selected")
    
    def select_multiple_pdf(self):
        """Open a dialog to select multiple PDF files."""
        file_paths, _ = QFileDialog.getOpenFileNames(
            self,
            "Select Multiple PDF Files",
            "",  # Default directory
            "PDF Files (*.pdf);;All Files (*.*)"
        )
        if file_paths:
            # Pass the selected files to the main window
            self.main_window.update_multiple_file_paths(file_paths)
        else:
            print("No files selected")
    
    def quit(self):
        """Close the application."""
        self.main_window.close()

    def open_split_dialog(self):
        """Open the dialog for splitting a PDF file."""
        # Get currently open files to pre-populate the dialog
        open_files = self.main_window.get_open_files()
        
        # Create and show the split dialog
        dialog = SplitPdfDialog(open_files, self)
        if dialog.exec() == QDialog.Accepted:
            # Get user selection and perform the split operation
            selection = dialog.get_selection()
            result_files = self.main_window.split_pdf(selection)
            
            # Ask user if they want to open the results
            if result_files:
                self.ask_to_open_files(result_files, "split")

    def open_merge_dialog(self):
        """Open the dialog for merging PDF files."""
        # Get currently open files to pre-populate the dialog
        open_files = self.main_window.get_open_files()
        
        # Create and show the merge dialog
        dialog = MergePdfDialog(open_files, self)
        if dialog.exec() == QDialog.Accepted:
            # Get user selection and perform the merge operation
            selection = dialog.get_selection()
            
            # Validate that we have at least 2 files selected
            if len(selection.get("files", [])) < 2:
                QMessageBox.warning(
                    self, 
                    "Not enough files", 
                    "You need to select at least 2 PDF files to merge."
                )
                return
                
            result_file = self.main_window.merge_pdfs(selection)
            
            # Ask user if they want to open the result
            if result_file:
                self.ask_to_open_files([result_file], "merged")

    def ask_to_open_files(self, files, operation_type):
        """
        Ask user what they want to do with the resulting files after an operation.
        Provides options to open files, open folder, or do nothing.
        """
        from PySide6.QtWidgets import QMessageBox, QPushButton
        
        msg = QMessageBox(self)
        msg.setIcon(QMessageBox.Question)
        
        if len(files) == 1:
            msg.setWindowTitle(f"{operation_type.capitalize()} Complete")
            msg.setText(f"Successfully created {os.path.basename(files[0])}")
            msg.setInformativeText("Would you like to open this file?")
        else:
            msg.setWindowTitle(f"{operation_type.capitalize()} Complete")
            msg.setText(f"Successfully created {len(files)} files")
            msg.setInformativeText("Would you like to open the first file?")
        
        # Create action buttons based on the number of files
        open_btn = QPushButton("Open File" if len(files) == 1 else "Open First File")
        open_all_btn = QPushButton("Open All Files") if len(files) > 1 else None
        open_folder_btn = QPushButton("Open Folder")
        cancel_btn = QPushButton("Cancel")
        
        # Add buttons to message box
        msg.addButton(open_btn, QMessageBox.ActionRole)
        if open_all_btn:
            msg.addButton(open_all_btn, QMessageBox.ActionRole)
        msg.addButton(open_folder_btn, QMessageBox.ActionRole)
        msg.addButton(cancel_btn, QMessageBox.RejectRole)
        
        # Show the dialog and get user response
        response = msg.exec()
        clicked_button = msg.clickedButton()
        
        # Handle user's choice
        if clicked_button == open_btn:
            self.main_window.tab_widget.open_pdf(files[0])
        elif open_all_btn and clicked_button == open_all_btn:
            for file_path in files:
                self.main_window.tab_widget.open_pdf(file_path)
        elif clicked_button == open_folder_btn:
            self.open_file_explorer(os.path.dirname(files[0]))

    def open_file_explorer(self, folder_path):
        """Open the specified folder in the system's file explorer."""
        try:
            if platform.system() == "Windows":
                subprocess.Popen(f'explorer "{folder_path}"')
            elif platform.system() == "Darwin":  # macOS
                subprocess.Popen(["open", folder_path])
            else:  # Linux
                subprocess.Popen(["xdg-open", folder_path])
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Could not open folder: {str(e)}")