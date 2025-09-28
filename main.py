from PyQt5.QtWidgets import (
   QApplication, QWidget, QLabel, QPushButton, QListWidget, 
   QHBoxLayout, QVBoxLayout, QFileDialog
)

from PIL import Image
import os
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt
from PIL import ImageFilter
from PIL.ImageFilter import (
BLUR, CONTOUR, DETAIL, EDGE_ENHANCE, EDGE_ENHANCE_MORE,
EMBOSS, FIND_EDGES, SMOOTH, SMOOTH_MORE, SHARPEN,
GaussianBlur, UnsharpMask
)
app = QApplication([])
win = QWidget()      
win.resize(700, 500)
win.setWindowTitle('Easy Editor')

#Membuat Widget
lb_image = QLabel("Image")
btn_dir = QPushButton("Folder")
lw_files = QListWidget()\

btn_left = QPushButton("Left")
btn_right = QPushButton("Right")
btn_flip = QPushButton("Mirror")
btn_sharp = QPushButton("Sharpness")
btn_bw = QPushButton("B/W")

#Membuat Layout
row = QHBoxLayout() #Main Line
col1 = QVBoxLayout()
col2 = QVBoxLayout()

#Isi Col 1 
col1.addWidget(btn_dir) 
col1.addWidget(lw_files)

#Isi Col 2
col2.addWidget(lb_image, 95)
row_tools = QHBoxLayout() #Baris tombol
row_tools.addWidget(btn_left)
row_tools.addWidget(btn_right)
row_tools.addWidget(btn_flip)
row_tools.addWidget(btn_sharp)
row_tools.addWidget(btn_bw)
col2.addLayout (row_tools)

#gabungkan semuanya
row.addLayout(col1, 20)
row.addLayout(col2, 80)
win.setLayout(row)

workdir = ''

#Fungsi-fungsi

def chooseworkdir():
    global workdir
    workdir = QFileDialog.getExistingDirectory()
    print(workdir)

def showFilenamesList():
    chooseworkdir()
    filenames = filter(os.listdir(workdir))
    lw_files.clear()
    for filename in filenames:
        lw_files.addItem(filename)

def filter(files):
    result = []
    extensions = ['.jpg','.jpeg', '.png', '.gif', '.bmp']
    for filename in files:
        for ext in extensions:
            if filename.endswith(ext):
                result.append(filename)
    return result

#Class Image Processor

class ImageProcessor():
    def __init__(self):
        self.image = None
        self.dir = None
        self.filename = None
        self.edited_dir = 'Modified/'
    def loadImage(self, dir, filename):
        self.dir = dir
        self.filename = filename
        image_path = os.path.join(dir, filename)
        self.original = Image.open(image_path)
    def showImage(self, path):
        lb_image.hide()
        pixmap = QPixmap(path)
        w = lb_image.width()
        h = lb_image.height()
        pixmap = pixmap.scaled(w, h, Qt.KeepAspectRatio)
        lb_image.setPixmap(pixmap)
        lb_image.show()
    def do_bw(self):
        self.original = self.original.convert('L')
        self.saveimage()
        path = os.path.join(self.dir, self.edited_dir, self.filename)
        self.showImage(path)
    def saveimage(self):
        path = os.path.join(self.dir, self.edited_dir)
        if not(os.path.exists(path) or os.path.isdir(path)):
            os.mkdir(path)
        image_path = os.path.join(path, self.filename)
        self.original.save(image_path)
    def do_flip(self):
        self.original = self.original.transpose(Image.FLIP_LEFT_RIGHT)
        self.saveimage()
        image_path = os.path.join(workdir, self.edited_dir, self.filename)
        self.showImage(image_path)
    def do_left(self):
        self.original = self.original.transpose(Image.ROTATE_90)
        self.saveimage()
        image_path = os.path.join(workdir, self.edited_dir, self.filename)
        self.showImage(image_path)
    def do_right(self):
        self.original = self.original.transpose(Image.ROTATE_270)
        self.saveimage()
        image_path = os.path.join(workdir, self.edited_dir, self.filename)
        self.showImage(image_path)
    def do_sharp(self):
        self.original = self.original.filter(SHARPEN)
        self.saveimage()
        image_path = os.path.join(workdir, self.edited_dir, self.filename)
        self.showImage(image_path)


workimage = ImageProcessor()

def showChosenImage():
    if lw_files.currentRow() >= 0: 
        filename = lw_files.currentItem().text() #Ambil nama gambar yang dipilih 
        workimage.loadImage(workdir, filename) #Load gambar 
        image_path = os.path.join (workimage.dir, workimage.filename) #Buat lokasi gambar 
        workimage.showImage(image_path) #Tampilin gambar





#Koneksi tombol
btn_dir.clicked.connect(showFilenamesList)
lw_files.currentRowChanged.connect(showChosenImage)
btn_bw.clicked.connect(workimage.do_bw)
btn_flip.clicked.connect(workimage.do_flip)
btn_right.clicked.connect(workimage.do_right)
btn_left.clicked.connect(workimage.do_left)
btn_sharp.clicked.connect(workimage.do_sharp)

win.show()
app.exec()
