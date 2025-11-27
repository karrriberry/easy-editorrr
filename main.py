#создай тут фоторедактор Easy Editor!
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout , QListWidget , QHBoxLayout , QFileDialog , QMessageBox
from PyQt5.QtGui import QPixmap 
import os
from PIL import Image , ImageOps , ImageFilter

#для работы с изображением
class ImageProcessor():
    def __init__(self):
        self.filename = None
        self.image = None
        self.save_dir = 'Modified/'
    
    def loadImage(self, filename):
        self.filename = filename
        image_path = os.path.join(workdir, filename)
        self.image = Image.open(image_path)

    def showImage(self, path):
        pixmapimage = QPixmap(path)
        label_width, label_height = (photo_widget.width(), photo_widget.height())
        scaled_pixmap = pixmapimage.scaled(label_width, label_height, Qt.KeepAspectRatio)
        photo_widget.setPixmap(scaled_pixmap)
        photo_widget.setVisible(True)

    def saveImage(self):
        path = os.path.join(workdir, self.save_dir)
        if not (os.path.exists(path) or os.path.isdir(path)):
            os.mkdir(path)
        image_path =os.path.join(path, self.filename)

        self.image.save(image_path)

    def do_bw(self):
        try:
            self.image = ImageOps.grayscale(self.image)
            self.saveImage()
            path = os.path.join(workdir , self.save_dir, self.filename)
            self.showImage(path)
        except:
            win = QMessageBox()
            win.setText('Ошибка! Возможно вы не выбррали файл(((((')
            win.exec()

    def do_mirror(self):
        try:
            self.image = ImageOps.mirror(self.image)
            self.saveImage()
            path = os.path.join(workdir , self.save_dir, self.filename)
            self.showImage(path)
        except:
            win = QMessageBox()
            win.setText('Ошибка! Возможно вы не выбррали файл(((((')
            win.exec()


    def do_sharpen(self):
        try:
            self.image = self.image.filter(ImageFilter.SHARPEN)
            self.saveImage()
            path = os.path.join(workdir , self.save_dir, self.filename)
            self.showImage(path)
        except:
            win = QMessageBox()
            win.setText('Ошибка! Возможно вы не выбррали файл(((((')
            win.exec()


    def do_left(self):
        try:
            self.image = self.image.rotate(90)
            self.saveImage()
            path = os.path.join(workdir , self.save_dir, self.filename)
            self.showImage(path)
        except:
            win = QMessageBox()
            win.setText('Ошибка! Возможно вы не выбррали файл(((((')
            win.exec()


    def do_right(self):
        try:
            self.image = self.image.rotate(270)
            self.saveImage()
            path = os.path.join(workdir , self.save_dir, self.filename)
            self.showImage(path)
        except:
            win = QMessageBox()
            win.setText('Ошибка! Возможно вы не выбррали файл(((((')
            win.exec()


    def do_blur(self):
        try:
            self.image = self.image.filter(ImageFilter.BLUR)
            self.saveImage()
            path = os.path.join(workdir , self.save_dir, self.filename)
            self.showImage(path)
        except:
            win = QMessageBox()
            win.setText('Ошибка! Возможно вы не выбррали файл(((((')
            win.exec()

    

#образец картинки
workimage = ImageProcessor()


#функция показывает выбранную картинку
def showChoosenImage():
    filename = file_list.currentItem().text()
    print(filename)
    workimage.loadImage(filename)
    image_path = os.path.join(workdir, filename)
    workimage.showImage(image_path)



workdir = ''

#функция открытия выбор папки
def cooseWorkdir():
    global workdir
    workdir = QFileDialog.getExistingDirectory()

#функция фильтра
def filter(files, extensions):
    result = []
    for filename in files:
        for extension in extensions:
            if filename.endswith(extension):
                result.append(filename)
    return result

#функция показа списка с названиями
def showFilenamesList():
    cooseWorkdir()
    extensions = ['.png', '.jpg', '.jpeg', '.gif' , '.jfif' , '.bmp']
    files = os.listdir(workdir)
    files = filter(files, extensions)
    file_list.clear()
    file_list.addItems(files)



#Окно
app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle('Изи эдитор') 

#кнопки
button_left = QPushButton('Лево')
button_right = QPushButton("право")
button_BW = QPushButton("Ч\Б")
button_mirrow = QPushButton("Зеркало")
button_sharpen = QPushButton("Резкость")
button_Blur = QPushButton("размытие")

button_file = QPushButton("Папка")

#список
file_list = QListWidget()

photo_widget = QLabel('Фото')

#линии вертикаль
v_line_1 = QVBoxLayout()
v_line_2 = QVBoxLayout()

#линии горизонталь
h_line_mein = QHBoxLayout()
h_line_1 = QHBoxLayout()

#линии (прикрепление)
h_line_1.addWidget(button_left)
h_line_1.addWidget(button_right)
h_line_1.addWidget(button_BW)
h_line_1.addWidget(button_mirrow)
h_line_1.addWidget(button_sharpen)
h_line_1.addWidget(button_Blur)

v_line_1.addWidget(button_file)
v_line_1.addWidget(file_list)

v_line_2.addWidget(photo_widget)

v_line_2.addLayout(h_line_1)

#главная вертикаль (прикрепление)
h_line_mein.addLayout(v_line_1)
h_line_mein.addLayout(v_line_2)

main_win.setLayout(h_line_mein)

#подключение кнопок
button_file.clicked.connect(showFilenamesList)

file_list.currentRowChanged.connect(showChoosenImage)

button_BW.clicked.connect(workimage.do_bw)
button_mirrow.clicked.connect(workimage.do_mirror)
button_sharpen.clicked.connect(workimage.do_sharpen)
button_left.clicked.connect(workimage.do_left)
button_right.clicked.connect(workimage.do_right)
button_Blur.clicked.connect(workimage.do_blur)



main_win.show()
app.exec_()