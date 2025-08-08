from PyQt5 import uic
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
import sys
import random

class DialogCaptcha(QDialog):
    data_sent = pyqtSignal(bool)
    def __init__(self):
        super().__init__()
        uic.loadUi("UI/Captcha.ui", self)
        self.setWindowTitle("Капча")

        self.sliderX = self.findChild(QSlider, "horizontalSlider")
        self.sliderY = self.findChild(QSlider, "verticalSlider")
        self.imageinwidget = self.findChild(QLabel, "label_3")
        self.widget = self.findChild(QWidget, "widget")
        self.btn = self.findChild(QPushButton, "pushButton")
        self.background_img = self.findChild(QLabel, "label_2")
        self.square_white = self.findChild(QWidget, "widget_2")

        self.sliderX.valueChanged.connect(self.func_slider)
        self.sliderY.valueChanged.connect(self.func_slider)

        self.btn.clicked.connect(self.func_btn)

        self.list_img = ['UI/img1.jpg', 'UI/img2.jpg', 'UI/img3.jpg', 'UI/img4.jpg']
        self.img = random.choice(self.list_img)
        pixmap1 = QPixmap(self.img)
        self.background_img.setPixmap(pixmap1.scaled(481, 201, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        self.imageinwidget.setPixmap(pixmap1.scaled(481, 201, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        

        self.imageX = random.randrange(-425, 0)
        self.imageY = random.randrange(-145, 0)

        self.imageinwidget.move(self.imageX, self.imageY)
        self.square_white.move(self.imageX * -1 + 20, self.imageY * -1 + 50)

    def func_slider(self):
        x = self.sliderX.value()
        y = self.sliderY.value()
        self.widget.move(x*5, y*2)
    
    def func_btn(self):
        x = self.sliderX.value()
        y = self.sliderY.value()

        if (x*5 - (self.imageX * -1 + 20))*-1 <= 10 and (y*2 - (self.imageY * -1 + 50))*-1 <= 10:
            self.data_sent.emit(True) 
            self.close()
        else:
            self.data_sent.emit(False)
            self.close()
            


        
        

if __name__ == "__main__":
    app = QApplication(sys.argv)
    game = DialogCaptcha()
    game.show()
    sys.exit(app.exec_())