from enum import Enum
import json
from pathlib import Path
from string import Formatter


class Language(Enum):
    PERSIAN = "fa"
    ENGLISH = "en"
    ARABIC = "ar"


class LanguageConfig:
    REQUIRED_TRANSLATION_KEYS = frozenset({
        "menu_title",
        "game_title",
        "easy",
        "medium",
        "hard",
        "exit",
        "new_game",
        "new_game_tooltip",
        "help",
        "help_remaining",
        "help_tooltip",
        "menu",
        "menu_tooltip",
        "lost_title",
        "lost_message",
        "won_title",
        "won_message",
        "language_name",
        "digits"
    })
        
    CONFIGS = {
        Language.PERSIAN: {
            "allowed_letters": frozenset("آابپتثجچحخدذرزژسشصضطظعغفقکگلمنوهی"),
            "keyboard_rows": ("ضصثقفغعهخحجچ", "شسیبلآتنمکگ", "ظطژزرذدپو"),
            "rtl": True,
            "has_case": False,
            "normalization": {
                "آ": "ا",
                "ي": "ی",
                "ك": "ک"
            }
        },
        Language.ENGLISH: {
            "allowed_letters": frozenset("abcdefghijklmnopqrstuvwxyz"),
            "keyboard_rows": ("qwertyuiop", "asdfghjkl", "zxcvbnm"),
            "rtl": False,
            "has_case": True,
            "normalization": {}
        },
        Language.ARABIC: {
            "allowed_letters": frozenset("ابتثجحخدذرزسشصضطظعغفقكلمنهويءؤئة"),
            "keyboard_rows": (
                "ضصثقفغعهخحجد",
                "شسيبلتنمكط",
                "ئءؤرذاةوزظ"
            ),
            "rtl": True,
            "has_case": False,
            "normalization": {
                "أ": "ا",
                "إ": "ا",
                "آ": "ا",
                "ى": "ي",
                "ی": "ي",
                "ک": "ك"
            }
        }
    }

    def __init__(self, language=Language.PERSIAN):
        if not isinstance(language, Language):
            raise TypeError("Language is wrong!")

        self.__language = language
        self.__translations = self.__load_translations()

    def __load_translations(self):
        file_path = Path(__file__).resolve().parent / "translations" / f"{self.__language.value}.json"

        if not file_path.is_file():
            raise FileNotFoundError(f"Translation file '{file_path.name}' not found!")

        with open(file_path, "r", encoding="utf-8") as file:
            translations = json.load(file)

        if not isinstance(translations, dict):
            raise TypeError("Translations must be a dictionary!")

        if not translations:
            raise ValueError("Translations dictionary is empty!")

        for key, value in translations.items():
            if not isinstance(value, str):
                raise TypeError(f"Translation '{key}' must be a string!")

            if not value.strip():
                raise ValueError(f"Translation '{key}' is empty!")

        missing_keys = self.REQUIRED_TRANSLATION_KEYS - set(translations)
        if missing_keys:
            raise KeyError(f"Missing translation keys: {', '.join(sorted(missing_keys))}")
        
        digits = translations["digits"]

        if len(digits) != 10:
            raise ValueError("Digits must contain exactly 10 characters!")

        if not digits.isdecimal():
            raise ValueError("Digits must contain only decimal characters!")

        for index, digit in enumerate(digits):
            if int(digit) != index:
                raise ValueError("Digits must be in order from 0 to 9!")

        formatter = Formatter()

        for key in self.REQUIRED_TRANSLATION_KEYS:
            expected_fields = ["count"] if key == "help_remaining" else []

            fields = [
                field_name
                for _, field_name, _, _ in formatter.parse(translations[key])
                if field_name is not None
            ]

            if fields != expected_fields:
                raise ValueError(
                    f"Invalid placeholders in translation '{key}'!"
                )
            
        return translations


    def translate(self, key, **kwargs):
        if key not in self.__translations:
            raise KeyError(f"Translation key '{key}' not found!")
        return self.__translations[key].format(**kwargs)
    
    def format_number(self, number):
        if type(number) is not int:
            raise TypeError("Number must be an integer!")
        
        if number < 0:
            raise ValueError("Number cannot be negative!")
        
        number = str(number)
        digits = self.translate("digits")
        result = ""
        for n in number:
            result += digits[int(n)]
        return result


    def normalize(self, text):
        if self.CONFIGS[self.__language]["has_case"]:
            text = text.lower()
        normalization = self.CONFIGS[self.__language]["normalization"]
        for old, new in normalization.items():
            text = text.replace(old, new)
        return text
    
    def format_display(self, text):
        if self.CONFIGS[self.__language]["has_case"]:
            return text.upper()
        return text

    @property
    def allowed_letters(self):
        return self.CONFIGS[self.__language]["allowed_letters"]
        
    @property
    def keyboard_rows(self):
        return self.CONFIGS[self.__language]["keyboard_rows"]
        
    @property
    def rtl(self):
        return self.CONFIGS[self.__language]["rtl"]
        
    @property
    def language(self):
        return self.__language
