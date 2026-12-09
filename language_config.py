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
        for old, new in normalization.items():
            text = text.replace(old, new)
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





lang = LanguageConfig()
print(lang.language)