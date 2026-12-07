import sys
from pathlib import Path
from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QFont, QFontDatabase
from menu import MenuWindow


def main():
    app = QApplication(sys.argv)

    font_path = Path(__file__).resolve().parent / "fonts" / "XTitre.TTF"
    font_id = QFontDatabase.addApplicationFont(str(font_path))
    if font_id == -1:
        print("Font Not Found!")
    else:
        font_family = QFontDatabase.applicationFontFamilies(font_id)[0]
        app.setFont(QFont(font_family, 14))

    window = MenuWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()