import sys
from pathlib import Path
from PySide6.QtWidgets import QApplication
from font_manager import FontManager
from settings_manager import SettingsManager
from menu import MenuWindow


def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")

    style_path = Path(__file__).resolve().parent / "style.qss"

    with open(style_path, "r", encoding="utf-8") as file:
        app.setStyleSheet(file.read())

    font_manager = FontManager()
    settings_manager = SettingsManager()

    window = MenuWindow(font_manager, settings_manager)
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()