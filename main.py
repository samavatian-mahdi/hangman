import sys
from PySide6.QtWidgets import QApplication
from font_manager import FontManager
from menu import MenuWindow


def main():
    app = QApplication(sys.argv)

    font_manager = FontManager()

    window = MenuWindow(font_manager)
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()