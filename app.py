from PySide6.QtWidgets import QMainWindow
from PySide6.QtGui import QIcon
from menu_bar import MenuBar
from pdf_tab_widget import PdfTabWidget
from pdf_operations import PdfOperations
import os

class App(QMainWindow):
    """
    Main application window that serves as the central component
    of the PDF Organizer application. Coordinates all UI components
    and delegates operations to specialized classes.
    """
    def __init__(self):
        super().__init__()
        # Set window properties
        self.setWindowTitle("PDF Organizer")
        self.setGeometry(650, 230, 800, 600)  # x, y, width, height
        self.setWindowIcon(QIcon("images/logo.png"))

        # Create and set the menu bar
        self.menu_bar = MenuBar(self)
        self.setMenuBar(self.menu_bar)

        # Create central tab widget for displaying PDFs
        self.tab_widget = PdfTabWidget()
        self.setCentralWidget(self.tab_widget)

        # PDF operations handler - contains core PDF manipulation logic
        self.pdf_ops = PdfOperations()

    def update_file_path(self, file_path):
        """Handle single file selection from the menu by opening it in a tab"""
        self.tab_widget.open_pdf(file_path)

    def update_multiple_file_paths(self, file_paths):
        """Handle multiple file selection from the menu by opening them in tabs"""
        for path in file_paths:
            self.tab_widget.open_pdf(path)
            
    def split_pdf(self, selection):
        """
        Delegate PDF splitting operation to PdfOperations class.
        Returns the list of created files without handling UI decisions.
        """
        result = self.pdf_ops.split_pdf(selection, self)
        return result
    
    def merge_pdfs(self, selection):
        """
        Delegate PDF merging operation to PdfOperations class.
        Returns the path to the created file without handling UI decisions.
        """
        result = self.pdf_ops.merge_pdfs(selection, self)
        return result
    
    def get_open_files(self):
        """Return a list of all currently open PDF file paths."""
        return self.tab_widget.get_open_files()