from pathlib import Path
from PySide6.QtGui import QFont, QFontDatabase
from language_config import Language


class FontManager:
    def __init__(self):
        self.__fonts = {}

        self.__fonts[Language.PERSIAN] = self.__load_font(
            "XTitre.TTF"
        )

        self.__fonts[Language.ARABIC] = self.__fonts[Language.PERSIAN]

        self.__fonts[Language.ENGLISH] = self.__load_font(
            "Fredoka-SemiBold.ttf"
        )

    def __load_font(self, filename):
        font_path = Path(__file__).resolve().parent / "fonts" / filename

        if not font_path.is_file():
            raise FileNotFoundError(f"Font file '{filename}' not found!")

        font_id = QFontDatabase.addApplicationFont(str(font_path))

        if font_id == -1:
            raise RuntimeError(f"Failed to load font '{filename}'!")

        families = QFontDatabase.applicationFontFamilies(font_id)

        if not families:
            raise RuntimeError(f"No font family found in '{filename}'!")

        return families[0]

    def get_font(self, language, size=14):
        if not isinstance(language, Language):
            raise TypeError("Language must be a Language enum member!")

        font = QFont(self.__fonts[language], size)

        if language == Language.ENGLISH:
            font.setWeight(QFont.Weight.DemiBold)

        return font