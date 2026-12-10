from PySide6.QtWidgets import QWidget, QPushButton, QLabel, QMessageBox
from PySide6.QtCore import Qt, Signal
from word_bank import WordBank
from hangman_engine import HangmanEngine
from hangman_drawing import HangmanDrawing
from language_config import Language, LanguageConfig


class GameWindow(QWidget):
    return_to_menu = Signal()
    def __init__(self, difficulty, font_manager, language=Language.PERSIAN):
        super().__init__()
        self.__font_manager = font_manager

        self.setFixedSize(650, 660)
        self.setObjectName("game_window")

        self.__difficulty = difficulty
        self.__language_config = LanguageConfig(language)
        self.setFont(self.__font_manager.get_font(language))
        self.setWindowTitle(self.__language_config.translate("game_title"))
        self.__word_bank = WordBank(self.__language_config.language)
        word = self.__word_bank.get_word(self.__difficulty)
        self.__engine = HangmanEngine(word, self.__language_config.language)

        self.__drawing = HangmanDrawing(stage=self.__engine.error_count, parent=self)
        self.__drawing.setGeometry(175, 15, 300, 300)


        self.__btn_new = QPushButton(self)
        self.__btn_new.setGeometry(25, 25, 120, 45)
        self.__btn_new.setObjectName("btn_new")
        self.__btn_new.setText(self.__language_config.translate("new_game"))
        self.__btn_new.setToolTip(self.__language_config.translate("new_game_tooltip"))
        self.__btn_new.clicked.connect(self.__new_game)

        self.__btn_help = QPushButton(self)
        self.__btn_help.setGeometry(25, 80, 120, 45)
        self.__btn_help.setObjectName("btn_help")
        self.__btn_help.setText(self.__language_config.translate("help"))
        self.__btn_help.setToolTip(self.__language_config.translate("help_tooltip"))
        self.__btn_help.clicked.connect(self.__use_help)

        self.__btn_menu = QPushButton(self)
        self.__btn_menu.setGeometry(25, 135, 120, 45)
        self.__btn_menu.setObjectName("btn_menu")
        self.__btn_menu.setText(self.__language_config.translate("menu"))
        self.__btn_menu.setToolTip(self.__language_config.translate("menu_tooltip"))
        self.__btn_menu.clicked.connect(self.return_to_menu.emit)

        self.__create_word_labels()

        keyboard_rows = self.__language_config.keyboard_rows

        self.__letter_buttons = {}
        button_width = 45
        button_height = 55
        button_gap = 5

        for row_index, row in enumerate(keyboard_rows):
            n = len(row)
            total_width = (n * button_width) + (n - 1) * button_gap
            start_x = (self.width() - total_width) // 2
            y = (row_index * (button_height + button_gap)) + 420
            for col_index, char in enumerate(row):
                x = start_x + (col_index * (button_width + button_gap))
                btn = QPushButton(self)
                btn.setGeometry(x, y, button_width, button_height)
                btn.setObjectName(f"btn_char{char}")
                btn.setProperty("role", "letter")
                btn.setProperty("state", "normal")
                btn.setText(self.__language_config.format_display(char))
                self.__letter_buttons[char] = btn
                btn.clicked.connect(lambda checked=False, letter=char: self.__guess_letter(letter))
        self.__update_help_button()

    def __set_widget_state(self, widget, state):
        widget.setProperty("state", state)
        widget.style().unpolish(widget)
        widget.style().polish(widget)
        widget.update()

    def __new_game(self):
        word = self.__word_bank.get_word(self.__difficulty)
        self.__engine = HangmanEngine(word, self.__language_config.language)
        self.__drawing.set_stage(self.__engine.error_count)
        self.__clear_word_labels()
        self.__create_word_labels()
        for btn in self.__letter_buttons.values():
            btn.setEnabled(True)
            self.__set_widget_state(btn, "normal")
        self.__update_help_button()
    
    def __update_help_button(self):
        remaining = self.__engine.remaining_helps
        self.__btn_help.setEnabled(self.__engine.can_help)

        if remaining > 0:
            count = self.__language_config.format_number(remaining)
            self.__btn_help.setText(
                self.__language_config.translate("help_remaining", count=count)
            )
        else:
            self.__btn_help.setText(
                self.__language_config.translate("help")
            )


    def __use_help(self):
        letter = self.__engine.help()

        if letter is None:
            return

        btn = self.__letter_buttons[letter]
        btn.setEnabled(False)
        self.__set_widget_state(btn, "eliminated")

        self.__update_help_button()

    def __clear_word_labels(self):
        for lbl in self.__word_labels:
            lbl.deleteLater()
        self.__word_labels.clear()


    def __create_word_labels(self):
        n = len(self.__engine.masked_word)
        label_width = 45
        label_gap = 5
        total_width = (n * label_width) + (n - 1) * label_gap
        start_x = (self.width() - total_width) // 2

        self.__word_labels = []
        for i in range(n):
            if self.__language_config.rtl:
                x = start_x + ((n - i - 1) * (label_width + label_gap))
            else:
                x = start_x + (i * (label_width + label_gap))
            label = QLabel("_", self)
            label.setGeometry(x, 330, label_width, 55)
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            label.setObjectName(f"lbl_title{i}")
            label.setProperty("role", "word_cell")
            label.setProperty("state", "normal")
            label.show()
            self.__word_labels.append(label)

    def __guess_letter(self, letter):
        self.__engine.guess(letter=letter)

        self.__update_help_button()
        self.__drawing.set_stage(self.__engine.error_count)

        normalized_letter = self.__language_config.normalize(letter)

        btn = self.__letter_buttons[letter]
        btn.setEnabled(False)

        if normalized_letter in self.__engine.correct_letters:
            self.__set_widget_state(btn, "correct")
        else:
            self.__set_widget_state(btn, "wrong")

        for i, w in enumerate(self.__engine.masked_word):
            label = self.__word_labels[i]
            label.setText(self.__language_config.format_display(w))

            if w != "_":
                self.__set_widget_state(label, "correct")

        if self.__engine.is_lost or self.__engine.is_won:
            for btn in self.__letter_buttons.values():
                btn.setEnabled(False)

            if self.__engine.is_lost:
                for i, w in enumerate(self.__engine.word):
                    label = self.__word_labels[i]
                    label.setText(
                        self.__language_config.format_display(w)
                    )

                    normalized = self.__language_config.normalize(w)

                    if normalized not in self.__engine.correct_letters:
                        self.__set_widget_state(label, "missed")

                QMessageBox.warning(
                    self,
                    self.__language_config.translate("lost_title"),
                    self.__language_config.translate("lost_message")
                )

            else:
                QMessageBox.information(
                    self,
                    self.__language_config.translate("won_title"),
                    self.__language_config.translate("won_message")
                )