from PySide6.QtWidgets import QWidget, QPushButton, QComboBox
from hangman_drawing import HangmanDrawing
from game import GameWindow
from word_bank import Difficulty
from language_config import Language, LanguageConfig


class MenuWindow(QWidget):
    def __init__(self, font_manager, settings_manager):
        super().__init__()
        self.__font_manager = font_manager
        self.__settings_manager = settings_manager
        self.__language_config = LanguageConfig(
            self.__settings_manager.get_language()
        )
        self.setFixedSize(300, 520)
        self.setObjectName("main_window")

        self.cmb_language = QComboBox(self)
        self.cmb_language.setGeometry(65, 15, 170, 40)
        self.cmb_language.setMaxVisibleItems(3)
        self.cmb_language.setObjectName("cmb_language")

        for language in Language:
            config = LanguageConfig(language)
            self.cmb_language.addItem(
                config.translate("language_name"),
                language
            )

        index = self.cmb_language.findData(
            self.__language_config.language
        )

        if index != -1:
            self.cmb_language.setCurrentIndex(index)

        self.drawing = HangmanDrawing(6, self)
        self.drawing.setGeometry(70, 60, 160, 160)

        self.btn_easy = QPushButton(self)
        self.btn_easy.setGeometry(25, 235, 250, 48)
        self.btn_easy.setObjectName("btn_easy")
        self.btn_easy.clicked.connect(lambda: self.__start_game(Difficulty.EASY))

        self.btn_medium = QPushButton(self)
        self.btn_medium.setGeometry(25, 293, 250, 48)
        self.btn_medium.setObjectName("btn_medium")
        self.btn_medium.clicked.connect(lambda: self.__start_game(Difficulty.MEDIUM))

        self.btn_hard = QPushButton(self)
        self.btn_hard.setGeometry(25, 351, 250, 48)
        self.btn_hard.setObjectName("btn_hard")
        self.btn_hard.clicked.connect(lambda: self.__start_game(Difficulty.HARD))

        self.btn_exit = QPushButton(self)
        self.btn_exit.setGeometry(25, 440, 250, 48)
        self.btn_exit.setObjectName("btn_exit")
        self.btn_exit.clicked.connect(self.close)

        self.cmb_language.currentIndexChanged.connect(
            self.__change_language
        )

        self.__update_texts()

    def __change_language(self, index):
        language = self.cmb_language.itemData(index)

        if not isinstance(language, Language):
            return

        self.__language_config = LanguageConfig(language)
        self.__settings_manager.set_language(language)
        self.__update_texts()

    def __update_texts(self):
        config = self.__language_config
        self.setFont(self.__font_manager.get_font(config.language))

        self.setWindowTitle(config.translate("menu_title"))
        self.btn_easy.setText(config.translate("easy"))
        self.btn_medium.setText(config.translate("medium"))
        self.btn_hard.setText(config.translate("hard"))
        self.btn_exit.setText(config.translate("exit"))


    def __start_game(self, difficulty):
        self.__game_window = GameWindow(
            difficulty,
            self.__font_manager,
            self.__language_config.language
        )
        self.__game_window.return_to_menu.connect(self.__show_menu)
        self.__game_window.show()
        self.hide()

    def __show_menu(self):
        self.show()
        self.__game_window.close()