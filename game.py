from PySide6.QtWidgets import QWidget, QPushButton, QLabel, QMessageBox
from PySide6.QtCore import Qt
from word_bank import WordBank
from hangman_engine import HangmanEngine
from hangman_drawing import HangmanDrawing


class GameWindow(QWidget):
    def __init__(self, difficulty):
        super().__init__()

        self.setWindowTitle("Hangman")
        self.setFixedSize(650, 660)
        self.setObjectName("game_window")

        self.__difficulty = difficulty
        self.__word_bank = WordBank()
        word = self.__word_bank.get_word(self.__difficulty)
        self.__engine = HangmanEngine(word)

        self.__drawing = HangmanDrawing(stage=self.__engine.error_count, parent=self)
        self.__drawing.setGeometry(175, 15, 300, 300)


        self.__btn_new = QPushButton(self)
        self.__btn_new.setGeometry(25, 25, 120, 45)
        self.__btn_new.setObjectName("btn_new")
        self.__btn_new.setText("جدید")
        self.__btn_new.setToolTip("شروع بازی جدید")

        self.__btn_help = QPushButton(self)
        self.__btn_help.setGeometry(25, 80, 120, 45)
        self.__btn_help.setObjectName("btn_help")
        self.__btn_help.setText("کمک")
        self.__btn_help.setToolTip("نمایش یک حرف درست")
        self.__btn_help.setEnabled(False)

        self.__btn_menu = QPushButton(self)
        self.__btn_menu.setGeometry(25, 135, 120, 45)
        self.__btn_menu.setObjectName("btn_menu")
        self.__btn_menu.setText("منو")
        self.__btn_menu.setToolTip("بازگشت به منوی بازی")

        print(word)

        n = len(self.__engine.masked_word)
        label_width = 45
        label_gap = 5
        total_width = (n * label_width) + (n - 1) * label_gap
        start_x = (self.width() - total_width) // 2

        self.__word_labels = []
        for i in range(n):
            x = start_x + ((n - i - 1) * (label_width + label_gap))
            label = QLabel("_", self)
            label.setGeometry(x, 330, label_width, 55)
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            label.setObjectName(f"lbl_title{i}")
            self.__word_labels.append(label)

        keyboard_rows = [
            "ضصثقفغعهخحجچ",
            "شسیبلاتنمکگ",
            "ظطژزرذدپو"
        ]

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
                x = start_x + ((n - col_index - 1) * (button_width + button_gap))
                btn = QPushButton(self)
                btn.setGeometry(x, y, button_width, button_height)
                btn.setObjectName(f"btn_char{char}")
                btn.setText(char)
                self.__letter_buttons[char] = btn
                btn.clicked.connect(lambda checked=False, letter=char: self.__guess_letter(letter))


    def __guess_letter(self, letter):
        self.__engine.guess(letter=letter)
        self.__drawing.set_stage(self.__engine.error_count)
        self.__letter_buttons[letter].setEnabled(False)
        for i, w in enumerate(self.__engine.masked_word):
            self.__word_labels[i].setText(w)
        if self.__engine.is_lost or self.__engine.is_won:
            for btn in self.__letter_buttons.values():
                btn.setEnabled(False)
            if self.__engine.is_lost:
                for i, w in enumerate(self.__engine.word):
                    self.__word_labels[i].setText(w)
                QMessageBox.warning(
                    self,
                    "آخ آخ آخ!",
                    "متاسفانه باختی!"
                )
            
            else:
                QMessageBox.information(
                    self,
                    "تبریک!",
                    "آفرین! شما برنده شدید."
                )
        


if __name__ == "__main__":
    from PySide6.QtWidgets import QApplication
    from word_bank import Difficulty

    app = QApplication([])
    window = GameWindow(Difficulty.EASY)
    window.show()
    app.exec()