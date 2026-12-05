from PySide6.QtWidgets import QWidget, QPushButton
from hangman_drawing import HangmanDrawing


class MenuWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("حدس کلمه")
        self.setFixedSize(300, 520)
        self.setObjectName("main_window")

        self.drawing = HangmanDrawing(6, self)
        self.drawing.setGeometry(70, 15, 160, 160)

        self.btn_easy = QPushButton(self)
        self.btn_easy.setText("آسان")
        self.btn_easy.setGeometry(25, 195, 250, 48)
        self.btn_easy.setObjectName("btn_easy")

        self.btn_medium = QPushButton(self)
        self.btn_medium.setText("متوسط")
        self.btn_medium.setGeometry(25, 253, 250, 48)
        self.btn_medium.setObjectName("btn_medium")

        self.btn_hard = QPushButton(self)
        self.btn_hard.setText("سخت")
        self.btn_hard.setGeometry(25, 311, 250, 48)
        self.btn_hard.setObjectName("btn_hard")

        self.btn_coustom = QPushButton(self)
        self.btn_coustom.setText("دو نفره")
        self.btn_coustom.setGeometry(25, 369, 250, 48)
        self.btn_coustom.setObjectName("btn_coustom")
        self.btn_coustom.setEnabled(False)


        self.btn_exit = QPushButton(self)
        self.btn_exit.setText("خروج")
        self.btn_exit.setGeometry(25, 440, 250, 48)
        self.btn_exit.setObjectName("btn_exit")
        self.btn_exit.clicked.connect(self.close)
