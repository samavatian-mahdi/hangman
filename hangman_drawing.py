from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QPen, QColor


class HangmanDrawing(QWidget):
    def __init__(self, stage=0, parent=None):
        super().__init__(parent)
        self.set_stage(stage)

    def set_stage(self, stage):
        if type(stage) is not int or stage < 0 or stage > 6:
            raise ValueError("Stage must be in the range of 0 to 6")
        self.__stage = stage
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        scale_w = self.width() / 160
        scale_h = self.height() / 160
        scale = min(scale_w, scale_h)
        painter.scale(scale, scale)

        pen = QPen(QColor("#334155"))
        pen.setWidth(4)
        painter.setPen(pen)
        painter.drawLine(10, 150, 150, 150)
        painter.drawLine(30, 150, 30, 10)
        painter.drawLine(30, 10, 120, 10)
        painter.drawLine(120, 10, 120, 30)
        painter.drawLine(30, 40, 60, 10)

        pen = QPen(QColor("#DC2626"))
        pen.setWidth(3)
        painter.setPen(pen)

        

        if self.__stage >= 1:
            painter.drawEllipse(105, 30, 30, 30)    #سر
        if self.__stage >= 2:
            painter.drawLine(120, 60, 120, 105)   #بدن
        if self.__stage >= 3:
            painter.drawLine(120, 70, 95, 90)   #دست چپ
        if self.__stage >= 4:
            painter.drawLine(120, 70, 145, 90)   #دست راست
        if self.__stage >= 5:
            painter.drawLine(120, 105, 100, 135)   #پای چپ
        if self.__stage >= 6:
            painter.drawLine(120, 105, 140, 135)   #پای راست

