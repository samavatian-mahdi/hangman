from PySide6.QtCore import QSettings
from language_config import Language


class SettingsManager:
    def __init__(self):
        self.__settings = QSettings("Samavatian", "Hangman")

    def get_language(self):
        language = self.__settings.value(
            "language",
            Language.PERSIAN.value
        )

        try:
            return Language(language)
        except ValueError:
            return Language.PERSIAN

    def set_language(self, language):
        if not isinstance(language, Language):
            raise TypeError("Language must be a Language enum member!")

        self.__settings.setValue("language", language.value)
        self.__settings.sync()