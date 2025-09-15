from PySide6.QtPdf import QPdfDocument
from PySide6.QtCore import QObject, Signal
import os

class PdfManager(QObject):
    """
    Manages PDF documents and resources with reference counting.
    Ensures proper cleanup and prevents memory leaks.
    """
    
    document_loaded = Signal(str, QPdfDocument)  # file_path, document
    document_closed = Signal(str)  # file_path
    
    def __init__(self):
        super().__init__()
        self.documents = {}  # file_path -> (document, reference_count)
        
    def load_document(self, file_path):
        """
        Load a PDF document with reference counting.
        Returns existing document if already loaded.
        """
        if file_path in self.documents:
            # Increment reference count
            doc, count = self.documents[file_path]
            self.documents[file_path] = (doc, count + 1)
            return doc
            
        # Load new document
        doc = QPdfDocument(self)
        if doc.load(file_path):
            self.documents[file_path] = (doc, 1)
            self.document_loaded.emit(file_path, doc)
            return doc
        else:
            doc.deleteLater()
            return None
            
    def release_document(self, file_path):
        """
        Release a reference to a document, closing it if no more references exist.
        """
        if file_path in self.documents:
            doc, count = self.documents[file_path]
            if count <= 1:
                doc.deleteLater()
                del self.documents[file_path]
                self.document_closed.emit(file_path)
            else:
                self.documents[file_path] = (doc, count - 1)
                
    def get_document(self, file_path):
        """Get a document without increasing reference count."""
        if file_path in self.documents:
            return self.documents[file_path][0]
        return None
        
    def cleanup(self):
        """Clean up all documents and release resources."""
        for file_path, (doc, count) in self.documents.items():
            doc.deleteLater()
        self.documents.clear()