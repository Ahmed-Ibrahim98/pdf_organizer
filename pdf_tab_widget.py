from PySide6.QtWidgets import QTabWidget, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QMessageBox
from PySide6.QtPdf import QPdfDocument
from PySide6.QtPdfWidgets import QPdfView
from PySide6.QtCore import QPointF

class PdfTabWidget(QTabWidget):
    """
    Tab widget for displaying multiple PDF files with navigation controls.
    Each tab contains a PDF viewer with toolbar for navigation and zooming.
    """
    def __init__(self, parent=None):
        super().__init__(parent)

        # Enable close buttons on tabs
        self.setTabsClosable(True)
        self.tabCloseRequested.connect(self.close_tab)

        # Store opened PDFs {file_path: (QPdfDocument, tab_index)}
        self.pdf_files = {}

    def open_pdf(self, file_path: str):
        """
        Open a PDF file in a new tab.
        
        Args:
            file_path (str): Path to the PDF file to open
        """
        # If PDF is already open, switch to its tab
        if file_path in self.pdf_files:
            _, tab_index = self.pdf_files[file_path]
            self.setCurrentIndex(tab_index)
            return

        # Load the PDF document
        pdf_doc = QPdfDocument(self)
        load_status = pdf_doc.load(file_path)
        
        if not load_status:
            print(f"Failed to load PDF: {file_path}")
            return

        # Create PDF viewer and set document
        pdf_view = QPdfView()
        pdf_view.setDocument(pdf_doc)
        pdf_view.setPageMode(QPdfView.PageMode.MultiPage)
        pdf_view.setZoomMode(QPdfView.ZoomMode.Custom)
        pdf_view.setZoomFactor(1.0)  # Default zoom level

        # Create toolbar with navigation controls
        toolbar = QHBoxLayout()
        btn_prev = QPushButton("◀ Prev")
        btn_next = QPushButton("Next ▶")
        btn_zoom_in = QPushButton("Zoom +")
        btn_zoom_out = QPushButton("Zoom -")
        close_all_tabs_btn = QPushButton("Close All Tabs")
        page_label = QLabel("Page 1 of {}".format(pdf_doc.pageCount()))

        # Add widgets to toolbar
        toolbar.addWidget(btn_prev)
        toolbar.addWidget(btn_next)
        toolbar.addWidget(btn_zoom_out)
        toolbar.addWidget(btn_zoom_in)
        toolbar.addWidget(close_all_tabs_btn)
        toolbar.addStretch()  # Add spacing
        toolbar.addWidget(page_label)

        # Connect navigation signals
        navigator = pdf_view.pageNavigator()
        
        # Connect navigation buttons
        btn_prev.clicked.connect(lambda: navigator.jump(max(0, navigator.currentPage() - 1), QPointF(0, 0)))
        btn_next.clicked.connect(
            lambda: navigator.jump(min(pdf_doc.pageCount() - 1,
                                    navigator.currentPage() + 1), QPointF(0, 0))
        )

        # Connect zoom buttons
        btn_zoom_in.clicked.connect(lambda: pdf_view.setZoomFactor(pdf_view.zoomFactor() * 1.2))
        btn_zoom_out.clicked.connect(lambda: pdf_view.setZoomFactor(pdf_view.zoomFactor() / 1.2))
        close_all_tabs_btn.clicked.connect(self.confirm_clear_all_tabs)

        def update_label(page):
            """Update the page label when navigation occurs."""
            page_label.setText(f"Page {page + 1} of {pdf_doc.pageCount()}")

        # Connect page change signal to update label
        navigator.currentPageChanged.connect(update_label)

        # Create container widget for the tab
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.addLayout(toolbar)
        layout.addWidget(pdf_view)

        # Add tab with filename as title
        tab_index = self.addTab(container, file_path.split("/")[-1])
        self.setCurrentIndex(tab_index)

        # Store reference to the PDF document and tab index
        self.pdf_files[file_path] = (pdf_doc, tab_index)

    def close_tab(self, index: int):
        """
        Remove a tab and clean up its resources.
        
        Args:
            index (int): Index of the tab to close
        """
        widget = self.widget(index)
        file_path = None

        # Find which file_path belongs to this tab
        for path, (doc, tab_index) in list(self.pdf_files.items()):
            if tab_index == index:
                file_path = path
                # Clean up the document
                doc.deleteLater()
                # Remove from our tracking dictionary
                del self.pdf_files[path]
                break

        # Remove the tab and delete the widget
        self.removeTab(index)
        if widget:
            widget.deleteLater()
        
        # Update all remaining tab indices since they may have shifted
        self.update_tab_indices()

    def update_tab_indices(self):
        """Update the tab indices in our tracking dictionary after tabs are removed."""
        # Create a new dictionary with updated indices
        new_pdf_files = {}
        for file_path, (doc, old_index) in self.pdf_files.items():
            # Find the new index by checking which tab contains this document
            for i in range(self.count()):
                if self.widget(i).findChild(QPdfView).document() == doc:
                    new_pdf_files[file_path] = (doc, i)
                    break
        
        self.pdf_files = new_pdf_files
    
    def get_open_files(self):
        """Return a list of all currently open PDF file paths."""
        return list(self.pdf_files.keys())
    
    def clear(self):
        """Close all tabs and clean up resources."""
        # Close tabs from last to first to avoid index shifting issues
        for i in range(self.count() - 1, -1, -1):
            self.close_tab(i)
    
    def confirm_clear_all_tabs(self):
        """
        Show a confirmation dialog before closing all tabs.
        Prevents accidental loss of many open documents.
        """
        if self.count() == 0:
            return  # No tabs to close
            
        # Create confirmation dialog
        msg = QMessageBox(self)
        msg.setIcon(QMessageBox.Question)
        msg.setWindowTitle("Close All Tabs")
        msg.setText(f"Are you sure you want to close all {self.count()} tabs?")
        msg.setInformativeText("This action cannot be undone.")
        
        # Add custom buttons
        close_all_btn = msg.addButton("Close All", QMessageBox.AcceptRole)
        cancel_btn = msg.addButton("Cancel", QMessageBox.RejectRole)
        
        msg.setDefaultButton(cancel_btn)
        msg.exec()
        
        # Check which button was clicked
        if msg.clickedButton() == close_all_btn:
            self.clear()