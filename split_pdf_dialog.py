from PySide6.QtWidgets import (
    QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QComboBox, 
    QLineEdit, QRadioButton, QButtonGroup, QDialogButtonBox, QFileDialog
)
from base_dialog import BasePdfDialog

class SplitPdfDialog(BasePdfDialog):
    """
    Dialog for selecting PDF split options.
    Allows user to choose a PDF file and specify how to split it.
    Includes browse functionality for files not already open.
    """
    def __init__(self, open_files, parent=None):
        super().__init__("Split PDF", parent)
        self.resize(450, 300)
        
        layout = QVBoxLayout(self)
        
        # File selection with browse button
        file_layout = QHBoxLayout()
        file_layout.addWidget(QLabel("PDF to split:"))
        
        self.pdf_combo = QComboBox()
        self.pdf_combo.addItems(open_files)
        self.pdf_combo.setEditable(True)  # Allow typing path manually
        file_layout.addWidget(self.pdf_combo)
        
        browse_btn = QPushButton("Browse…")
        browse_btn.clicked.connect(self.browse_file)
        file_layout.addWidget(browse_btn)
        
        layout.addLayout(file_layout)
        
        # Split method selection
        layout.addWidget(QLabel("Choose split method:"))
        self.radio_group = QButtonGroup(self)
        
        self.after_page_radio = QRadioButton("Split after specific page")
        self.chunks_radio = QRadioButton("Split into equal chunks")
        self.every_n_pages_radio = QRadioButton("Split every N pages")
        
        self.radio_group.addButton(self.after_page_radio)
        self.radio_group.addButton(self.chunks_radio)
        self.radio_group.addButton(self.every_n_pages_radio)
        
        # Select the first option by default
        self.after_page_radio.setChecked(True)
        
        layout.addWidget(self.after_page_radio)
        layout.addWidget(self.chunks_radio)
        layout.addWidget(self.every_n_pages_radio)
        
        # Parameter input
        self.param_input = QLineEdit()
        self.param_input.setPlaceholderText("Enter parameter (e.g., page number or chunk size)")
        layout.addWidget(self.param_input)
        
        # Save location
        self.add_save_location(layout)
        
        # OK/Cancel buttons
        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)
        
    def browse_file(self):
        """Open file dialog to select a PDF file."""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select PDF File to Split",
            "",
            "PDF Files (*.pdf);;All Files (*.*)"
        )
        if file_path:
            # Add to combo box if not already there
            index = self.pdf_combo.findText(file_path)
            if index == -1:  # Not found
                self.pdf_combo.addItem(file_path)
            self.pdf_combo.setCurrentText(file_path)
        
    def get_selection(self):
        """Get the user's selection from the dialog."""
        if self.after_page_radio.isChecked():
            method = "after_page"
        elif self.chunks_radio.isChecked():
            method = "chunks"
        elif self.every_n_pages_radio.isChecked():
            method = "every_n"
        else:
            method = None

        return {
            "file": self.pdf_combo.currentText(),
            "method": method,
            "param": self.param_input.text().strip(),
            "save_to": self.get_save_location()
        }