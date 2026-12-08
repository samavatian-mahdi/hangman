from enum import Enum


class Language(Enum):
    PERSIAN = "fa"
    ENGLISH = "en"
    ARABIC = "ar"


class LanguageConfig:
    CONFIGS = {
        Language.PERSIAN: {
            "allowed_letters": frozenset("آابپتثجچحخدذرزژسشصضطظعغفقکگلمنوهی"),
            "keyboard_rows": ("ضصثقفغعهخحجچ", "شسیبلآتنمکگ", "ظطژزرذدپو"),
            "rtl": True,
            "normalization": {
                "آ": "ا",
                "ي": "ی",
                "ك": "ک"
            }
        },
        Language.ENGLISH: {},
        Language.ARABIC: {}
    }

    def __init__(self, language=Language.PERSIAN):
        if not isinstance(language, Language):
            raise TypeError("Language is wrong!")

        self.__language = language

    def normalize(self, text):
        normalization = self.CONFIGS[self.__language]["normalization"]
        for old, new in normalization:
            print(old, new)