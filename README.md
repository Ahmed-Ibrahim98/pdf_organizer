# 📄 PDF Organizer - Desktop Application

A comprehensive desktop application built with **Python** and **PySide6** for organizing, viewing, splitting, and merging PDF files with an intuitive graphical interface.


## ✨ Features

### 📂 File Management

- **Multi-tab PDF Viewer:** Open and view multiple PDF files simultaneously in separate tabs
- **Flexible File Selection:** Choose files directly from dialogs without needing to open them first
- **Smart Navigation:** Previous/Next page buttons with real-time page counter
- **Zoom Controls:** Zoom in/out functionality for better document viewing
- **Clean All Tab Clearance:** Close All Tabs confirms that user wants to close all opened tabs before closing them

### 🔧 PDF Operations

- **PDF Splitting** — Three split methods:
  - **Split after specific page:** Divide at a specific page number
  - **Split into equal chunks:** Divide into equal parts
  - **Split every N pages:** Create new files every N pages

- **PDF Merging** — Advanced merging options:
  - **Drag & drop reordering:** Arrange files in desired order
  - **Blank page insertion:** Add blank pages between documents
  - **Bookmark preservation:** Maintain original document outlines
  - **File optimization:** Reduce file size option
  - **Overwrite protection:** Prevent accidental file overwrites

### 🎯 User Experience

- **Always-available actions:** Split and merge always accessible from menu
- **Post-operation choices:** Decide whether to open results, open folder, or just complete
- **Comprehensive error handling:** User-friendly error messages with guidance
- **System integration:** Open result folders in system file explorer

---

## 🛠️ Technology Stack

- `Python 3.8+` — Core programming language
- `PySide6` — Qt-based GUI framework for native-looking interfaces
- `pypdf` — PDF manipulation library for splitting/merging operations
- `QtPdf` — Native PDF rendering capabilities for high-quality viewing

---

## 📁 Project Structure

```text
pdf-organizer/
├── main.py                 # Application entry point
├── app.py                  # Main application window and coordinator
├── menu_bar.py             # Menu system with action handlers
├── pdf_tab_widget.py       # Tab management and PDF viewing
├── pdf_operations.py       # Core PDF manipulation logic
├── pdf_manager.py          # Resource management with reference counting
├── base_dialog.py          # Base class for dialog boxes
├── split_pdf_dialog.py     # Split options dialog with browse functionality
├── merge_pdf_dialog.py     # Merge options dialog with file management
└── images/
    └── logo.png            # Application icon
```

---

## 🚀 Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation Steps

1. **Clone or download the project files**

    ```bash
    git clone https://github.com/Ahmed-Ibrahim98/pdf_organizer
    cd pdf-organizer
    ```

2. **Install required dependencies**

    ```bash
    pip install -r requirements.txt
    ```

3. **Run the application**

    ```bash
    python main.py
    ```

---

## 🎮 Usage Guide

### 📖 Opening PDF Files

- Use **File → Select PDF File** for single files
- Use **File → Select Multiple PDF Files** for multiple files
- Files open in separate tabs with navigation controls

### ✂️ Splitting PDFs

1. Select **Edit → Split PDF**
2. Choose file (browse if not already open)
3. Select split method:
    - **After page:** Enter page number to split after
    - **Equal chunks:** Enter number of chunks
    - **Every N pages:** Enter page interval
4. Choose output location
5. Click OK and choose what to do with results

### 🔗 Merging PDFs

1. Select **Edit → Merge PDFs**
2. Add files using:
    - Pre-loaded open files (checked by default)
    - **Add Files...** button for additional files
3. Drag to reorder files as needed
4. Set output filename and location
5. Configure options:
    - Insert blank pages between documents
    - Preserve bookmarks/outlines
    - Overwrite existing files
    - Optimize for smaller size
6. Click OK and choose what to do with result

---

## 🏗️ Architecture Overview

### 📈 Code Flow

```text
Application Start → main.py → App Window → Menu System
User Action → Menu Bar → Dialog → PDF Operations → Results → User Choice
```

### 🧩 Key Design Patterns

- **Separation of Concerns:** UI, business logic, and dialogs are separate
- **Delegation Pattern:** App delegates to specialized operation classes
- **Observer Pattern:** Components communicate through signals/slots
- **Factory Pattern:** Dialogs create specialized UI components

### 🏢 Component Responsibilities

- **App:** Main coordinator and window management
- **MenuBar:** User action handling and dialog launching
- **PdfTabWidget:** Tab management and PDF rendering
- **PdfOperations:** Core PDF manipulation logic
- **Dialogs:** User input collection and validation

---

## 🔧 Extension & Customization

### ➕ Adding New Features

**New PDF Operations:**
- Extend `PdfOperations` class
- Add menu items in `MenuBar.initUI()`
- Create corresponding dialog if needed
- Connect actions to handlers

**UI Modifications:**
- Modify dialog classes for different layouts
- Extend `PdfTabWidget` for enhanced viewing features
- Add new toolbar components

**File Format Support:**
- Extend `PdfOperations` for new formats
- Update file dialogs with new extensions
- Modify viewers for different formats

---

## ⚠️ Error Handling

The application includes comprehensive error handling for:

- **File operations:** Missing files, permission issues
- **PDF processing:** Corrupted or invalid PDF files
- **User input:** Invalid parameters and selections
- **Resource management:** Memory and file handle leaks

All errors are presented with user-friendly messages and guidance for resolution.

---

## 🚀 Performance Considerations

- **Large PDF handling:** Stream processing where possible
- **Memory management:** Reference counting prevents leaks
- **On-demand loading:** Documents load only when viewed
- **Responsive UI:** Operations don't block the interface

For very large operations, consider:
- Adding progress indicators
- Implementing background threading
- Adding cancellation support

---

## 🌟 Future Enhancements

### 📝 Planned Features

- Batch processing operations
- PDF compression with quality settings
- Password protection/encryption
- Watermark addition functionality
- OCR integration for text extraction
- PDF form field manipulation
- Dark theme/Light theme switching
- Plugin system for extensibility

### 🛠️ Technical Improvements

- Unit test coverage
- Automated builds and packaging
- Multi-language support
- Accessibility improvements
- Performance profiling and optimization

---

## 🤝 Contributing

We welcome contributions! Please follow these guidelines:

### 🧑‍💻 Code Standards

- Follow existing architecture patterns
- Maintain separation of concerns
- Add comprehensive error handling
- Include user feedback mechanisms
- Update documentation for new features

### 🛠️ Development Process

1. Fork the repository
2. Create a feature branch
3. Make changes with proper testing
4. Update documentation
5. Submit a pull request

### 🧪 Testing

- Test with various PDF types and sizes
- Verify error handling edge cases
- Test cross-platform compatibility
- Check memory usage with large operations

---

## 📝 License

This project is open source and available under the **MIT License**.

---

## 🆘 Support

For issues and questions:

- Check the error messages and documentation
- Ensure all dependencies are properly installed
- Verify file permissions and paths
- Test with different PDF files

---

## 📊 System Requirements

- **Operating System:** Windows 7+, macOS 10.12+, or Linux with Qt support
- **Memory:** 4GB RAM minimum (8GB recommended for large PDFs)
- **Storage:** 100MB free space for application and temporary files
- **Python:** Version 3.8 or higher

---
