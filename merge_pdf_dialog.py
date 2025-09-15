from PySide6.QtWidgets import (
    QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QListWidget, QLineEdit, QCheckBox, QDialogButtonBox,
    QListWidgetItem, QFileDialog, QGroupBox
)
from PySide6.QtCore import Qt
from base_dialog import BasePdfDialog

class MergePdfDialog(BasePdfDialog):
    """
    Dialog for selecting PDF merge options.
    Allows user to choose multiple PDF files and specify merge options.
    Includes functionality to add, remove, and reorder files.
    """
    def __init__(self, open_files, parent=None):
        super().__init__("Merge PDFs", parent)
        self.resize(500, 500)
        
        layout = QVBoxLayout(self)
        
        # File selection section
        file_group = QGroupBox("PDFs to merge (drag to reorder):")
        file_layout = QVBoxLayout(file_group)
        
        self.file_list = QListWidget()
        self.file_list.setSelectionMode(QListWidget.ExtendedSelection)
        self.file_list.setDragDropMode(QListWidget.InternalMove)  # Allow reordering
        
        # Add currently open files to the list
        for file_path in open_files:
            item = QListWidgetItem(file_path)
            item.setCheckState(Qt.Checked)
            self.file_list.addItem(item)
            
        file_layout.addWidget(self.file_list)
        
        # File manipulation buttons
        button_layout = QHBoxLayout()
        self.add_button = QPushButton("Add Files...")
        self.remove_button = QPushButton("Remove Selected")
        self.clear_button = QPushButton("Clear All")
        
        self.add_button.clicked.connect(self.add_files)
        self.remove_button.clicked.connect(self.remove_selected)
        self.clear_button.clicked.connect(self.clear_all)
        
        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.remove_button)
        button_layout.addWidget(self.clear_button)
        file_layout.addLayout(button_layout)
        
        layout.addWidget(file_group)
        
        # Output options section
        output_group = QGroupBox("Output Options")
        output_layout = QVBoxLayout(output_group)
        
        # Output filename
        name_layout = QHBoxLayout()
        name_layout.addWidget(QLabel("Output filename:"))
        self.output_name = QLineEdit("merged.pdf")
        name_layout.addWidget(self.output_name)
        output_layout.addLayout(name_layout)
        
        # Save location
        self.add_save_location(output_layout)
        
        # Merge options
        self.insert_blank = QCheckBox("Insert blank page between documents")
        self.preserve_bookmarks = QCheckBox("Preserve bookmarks/outlines")
        self.overwrite = QCheckBox("Overwrite if file exists")
        self.optimize = QCheckBox("Optimize for smaller size")
        
        output_layout.addWidget(self.insert_blank)
        output_layout.addWidget(self.preserve_bookmarks)
        output_layout.addWidget(self.overwrite)
        output_layout.addWidget(self.optimize)
        
        layout.addWidget(output_group)
        
        # OK/Cancel buttons
        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)
        
    def add_files(self):
        """Add additional PDF files to the merge list."""
        file_paths, _ = QFileDialog.getOpenFileNames(
            self,
            "Select PDF Files to Add",
            "",
            "PDF Files (*.pdf);;All Files (*.*)"
        )
        
        for file_path in file_paths:
            # Check if file is already in the list
            existing = False
            for i in range(self.file_list.count()):
                if self.file_list.item(i).text() == file_path:
                    existing = True
                    break
                    
            if not existing:
                item = QListWidgetItem(file_path)
                item.setCheckState(Qt.Checked)
                self.file_list.addItem(item)
    
    def remove_selected(self):
        """Remove selected files from the list."""
        for item in self.file_list.selectedItems():
            row = self.file_list.row(item)
            self.file_list.takeItem(row)
    
    def clear_all(self):
        """Clear all files from the list."""
        self.file_list.clear()
    
    def browse_folder(self):
        """Open folder selection dialog."""
        folder = QFileDialog.getExistingDirectory(self, "Select Folder")
        if folder:
            self.save_to_input.setText(folder)
            
    def get_selection(self):
        """Get the user's selection from the dialog."""
        # Get selected files in the order they appear in the list
        files = []
        for i in range(self.file_list.count()):
            item = self.file_list.item(i)
            if item.checkState() == Qt.Checked:
                files.append(item.text())
                
        return {
            "files": files,
            "output_name": self.output_name.text().strip(),
            "output_folder": self.save_to_input.text().strip() or None,
            "insert_blank": self.insert_blank.isChecked(),
            "preserve_bookmarks": self.preserve_bookmarks.isChecked(),
            "overwrite": self.overwrite.isChecked(),
            "optimize": self.optimize.isChecked()
        }