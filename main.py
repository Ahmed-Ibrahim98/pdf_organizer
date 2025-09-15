# Import necessary components we need from PySide6
from PySide6.QtWidgets import QApplication
# The sys module is used to handle command line arguments
import sys 
from app import App

if __name__ == "__main__":
    # Create an instance of QApplication - the main application object for Qt
    app = QApplication(sys.argv)

    # Create an instance of our main window
    main_window = App()

    # Show the main window
    main_window.show()

    # Start the event loop and exit when the application is closed
    sys.exit(app.exec())