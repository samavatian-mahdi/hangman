import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QFont
from menu import MenuWindow


def main():
    app = QApplication(sys.argv)
    app.setFont(QFont("B Titr", 14))

    window = MenuWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()