from PySide6.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QFileDialog, QComboBox, QLineEdit
from PySide6.QtCore import Qt

class BasePdfDialog(QDialog):
    """
    Base dialog class for PDF operations to reduce code duplication.
    Provides common functionality for file selection and folder browsing.
    """
    def __init__(self, title, parent=None):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.parent = parent
        self.setModal(True)  # Make dialog modal (blocks parent window)
        
    def add_file_selection(self, layout, open_files, label_text="Select PDF:"):
        """Add file selection combo box to layout with specified label."""
        layout.addWidget(QLabel(label_text))
        self.pdf_combo = QComboBox()
        self.pdf_combo.addItems(open_files)
        layout.addWidget(self.pdf_combo)
        
    def add_save_location(self, layout, label_text="Save to:"):
        """Add save location controls to layout with browse functionality."""
        save_layout = QHBoxLayout()
        self.save_to_input = QLineEdit()
        self.save_to_input.setPlaceholderText("Choose folder to save output")
        browse_btn = QPushButton("Browse…")
        browse_btn.clicked.connect(self.browse_folder)
        
        save_layout.addWidget(QLabel(label_text))
        save_layout.addWidget(self.save_to_input)
        save_layout.addWidget(browse_btn)
        layout.addLayout(save_layout)
        
    def browse_folder(self):
        """Open folder selection dialog and update the save location input."""
        folder = QFileDialog.getExistingDirectory(self, "Select Folder")
        if folder:
            self.save_to_input.setText(folder)
            
    def get_save_location(self):
        """Get the save location or return None if not set."""
        return self.save_to_input.text().strip() or None