
import sys
import os
import math
import time

from PyQt6.QtCore       import Qt, QPointF, QTimer
from PyQt6.QtGui        import QImage, QPixmap, QGuiApplication, QColor, \
                                QPalette
from PyQt6.QtWidgets    import QWidget, QApplication, QGraphicsView, \
                                QGraphicsScene, QGraphicsPixmapItem, \
                                QVBoxLayout
                                
from slideShowWorks     import TextWorks, Works, Ext, Hpad

### --------------------------------------------------------
SetY = 150      ## Y position of slideShow   
CutOff = 550    ## when to stop showing text  
OneColor = False   ## sets frame same as background

Width, Height     = 1450,  900  ## opening size
ViewW, ViewH      = 1350,  825  ## starting viewport
MaxW, MaxH, MaxV  = 1150,  675, 700  ## max image size within the ViewW/H

Del = 16777219  ## delete key

### --------------------- slideShow.py ---------------------
''' Reads and displays .png, .jpg, .jpeg, .tif, .tiff, and .webp files.
    '>' ,'+', ']' scales up, '<', '_', '[', scales down retaining
    the same aspect ratio - width to height.
    In qt5 framelessWindow won't resize with mouse - use zoom keys 
    instead. The helpMenu and slideMenuKeys are in videoPlayerHelp '''
### --------------------------------------------------------
class SlideShow(QWidget): 
### --------------------------------------------------------
    def __init__(self, parent=None):
        super().__init__()
        self.setWindowTitle("SlideShow")
               
        self.setUI()     
        self.show()
         
        self.works.openHelpMenu()
             
### --------------------------------------------------------
    def init(self):  ## on each new files action
        self.files       = []   
        self.rotters    = {}
        self.fileName    = ''
        self.txtlst     = ''
        self.player     = 'slides'   ## used by helpMenu - it's shared

        self.pixItem = None 
        self.timer   = None
        self.running = False 
        
        self.buttonsVisible = True
        self.frameVisible   = True
    
        self.aspect = 0.0
        self.rot    = 0
        self.saveW  = 0
        self.saveH  = 0   
         
        self.delay  = 2200  ## slide show timer
  
### --------------------------------------------------------   
    def dragEnterEvent(self, e):  ## one-shot - can't resize
        if e.mimeData().hasUrls():
            m = e.mimeData()
            fileName = m.urls()[0].toLocalFile()       
            ext = fileName[fileName.rfind('.'):].lower()      
            if ext in Ext:  
                self.addPixItem(fileName)   
                self.files.append(fileName)
                e.setAccepted(True)
            else:
                e.ignore()

    def dragLeaveEvent(self, e):
        e.accept()

### --------------------------------------------------------
    def keyPressEvent(self, e):  
        key = e.key()
        mod = e.modifiers()  
  
        if key in (Qt.Key.Key_X, Qt.Key.Key_Q, Qt.Key.Key_Escape):
            self.slideMenuKeys('X')       
          
        elif key == Qt.Key.Key_I and mod & Qt.KeyboardModifier.AltModifier:
            self.works.aye()
          
        elif key in (Qt.Key.Key_D, Del): 
            self.slideMenuKeys('D')  

        elif key in (Qt.Key.Key_N, Qt.Key.Key_Right):
            self.slideMenuKeys('N')        
            
        elif key == Qt.Key.Key_B and mod & Qt.KeyboardModifier.ShiftModifier:
            self.toggleButtons() 
            
        elif key == Qt.Key.Key_F and mod & Qt.KeyboardModifier.ShiftModifier:
            self.toggleFrameless()  
            
        elif key == Qt.Key.Key_S and mod & Qt.KeyboardModifier.ShiftModifier:
            self.works.selectFiles()  ## can be in some other directory other than the current
            
        elif  key in (Qt.Key.Key_B, Qt.Key.Key_Left):
            self.slideMenuKeys('B')      
            
        elif key == Qt.Key.Key_Space:
            self.slideMenuKeys('Space')  
            
        elif key == Qt.Key.Key_BracketRight or mod & Qt.KeyboardModifier.ShiftModifier \
            and key in (Qt.Key.Key_Greater, Qt.Key.Key_Plus):
                self.slideMenuKeys(']')          
                
        elif key == Qt.Key.Key_BracketLeft or mod & Qt.KeyboardModifier.ShiftModifier \
            and key in (Qt.Key.Key_Less, Qt.Key.Key_Underscore):
                self.slideMenuKeys('[')                                 
        else: 
            try:
                key = chr(key) 
            except: 
                return                        
            self.slideMenuKeys(key)
            
    def slideMenuKeys(self, key):  ## also actual keys in videoPlayerHelp
        match key:   
            case 'B' | 'B, Left Arrow': 
                self.works.backOne()
            case 'C':
                self.clearScene()  
            case 'D':
                self.works.removeCurrentSlide()
            case 'F': 
                self.works.fileChooser()   
            case 'H':
                self.works.openHelpMenu()        
            case 'R':
                self.rotateThis(90)
            case 'L':
                self.rotateThis(-90)
            case 'N':
                self.works.nextSlide()      
            case 'O':
                self.openingLayout()       
            case 'S' | 'Space':
                self.slideShow()    
            case 'T':
                self.txtworks.toggleText()   
            case 'Shift-B':
                self.works.toggleButtons()
            case 'Shift-F':
                self.toggleFrameless()
            case 'Shift-S':
                self.works.selectFiles()
            case 'X' | 'Q' | 'X, Q, Escape': 
                self.clearScene();  
                self.close()  
            case ']':
                self.zoom(1.05)  
            case '[':    
                self.zoom(0.95)
            case _:
                return
                
    def mousePressEvent(self, e):
        if e.button() == Qt.MouseButton.RightButton:
            self.works.openHelpMenu()
        e.accept()

### --------------------------------------------------------       
    def addPixItem(self, file):  ## the scene is cleared each new file  
        if self.pixItem:
            self.scene.removeItem(self.pixItem)
            del self.pixItem
            
        if self.works.helpMenu: self.works.closeHelpMenu()  ## close help menu   
        if self.works.path == '':  self.works.path = os.getcwd()
   
        self.fileName = file
     
        try:
            img = QImage(self.fileName) 
        except:
            self.works.msgbox('addPixItem: problem with ' +   self.fileName)
            return
      
        self.scaleW = self.view.width()/ViewW  ## how width and height vary from ViewW/H
        self.scaleH = self.view.height()/ViewH   
     
        self.saveW, self.saveH = img.width(), img.height()
        self.aspect = math.floor((img.width()/img.height()) * 100)/100.0
      
        self.pixItem = QGraphicsPixmapItem()          
        self.pixItem.setPixmap(QPixmap(self.addImage(img))) 

        self.pixItem.setZValue(0)
        
        self.setScene()                                                                                                                                                                  
        x = int((self.view.width() - self.pixItem.boundingRect().width())/2)
        y = int((self.view.height() - self.pixItem.boundingRect().height())/2)
        
        self.pixItem.setPos(QPointF(x, y-5)) if self.works.setTags \
            else self.pixItem.setPos(QPointF(x, y))  ## center it
     
        self.works.setOrigin(self.pixItem)             
        self.pixItem.setRotation(self.rot) 
        
        self.pixItem.setScale(1.0) 
        self.scene.addItem(self.pixItem)
        
        if self.works.setTags and self.view.height() > CutOff:   
            self.txtworks.addTextItem(self.fileName)    
                 
        del img
            
        self.update()   
        
### --------------------------------------------------------
    def addImage(self, img):
        maxH = MaxH   
        if rot := self.rotters.get(self.fileName): 
            self.rot = rot     
                          
        if self.rot in (90, 270) and abs(img.width() - img.height()) > 5:
            img = img.scaled(
                int(MaxV * self.scaleW), 
                int(MaxH * self.scaleH),
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation) 
            
        else:
            if img.height() > img.width() and abs(img.width() - img.height()) > 5:
                maxH = MaxV   ## swap width to height for rotation
            img = img.scaled(
                int(MaxW * self.scaleW), 
                int(maxH * self.scaleH),
                Qt.AspectRatioMode.KeepAspectRatio,       
                Qt.TransformationMode.SmoothTransformation)    
        return img 

    def centerPixItem(self):  ## center within view which can change
        self.setScene()                                                                                                                                                                       
        x = int((self.view.width() - self.pixItem.boundingRect().width())/2)
        y = int((self.view.height() - self.pixItem.boundingRect().height())/2)           
        return QPointF(x-5, y)

    def setScene(self):
        self.scene.setSceneRect(0, 0, self.view.width(), self.view.height())
        
    def zoom(self, zoom):
        if self.pixItem:           
            if self.width() *zoom > 1920 or self.height() * zoom < 350:
                return    
            # self.setScene()     
            p, width = self.pos(), self.width()        
            self.resize(int(self.width() * zoom), int(self.height() * zoom)) 
            dif = int((self.width() - width)/2) 
            self.move(p.x()-dif, self.getY(p))

    def getY(self, p): 
        hgt = int((self.hgt - self.height())/2)    
        return int(SetY*.40) if hgt < 135 else p.y()
    
    def resizeEvent(self, e):  
        if self.pixItem:  
            self.pixItem.setScale(self.scaleW)  
            self.addPixItem(self.files[self.works.current])   
        e.accept()       
           
    def openingLayout(self):  ## refresh to start
        if self.pixItem:
            # self.setScene() 
            x, H = int(self.ctr.x() - (Width)/2), Height
            if self.buttonsVisible: H = Height + Hpad
            self.setGeometry(x, SetY, Width, H) 
            self.addPixItem(self.files[self.works.current])  ## refresh  
        
### --------------------------------------------------------                  
    def rotateThis(self, r=0):
        if self.pixItem:  
            r = r + self.rot
            if r > 270: r = 0
            self.rot = r
            self.rotters[self.fileName] = self.rot  ## seems to work
            self.addPixItem(self.files[self.works.current])  ## refresh  
            
    def toggleFrameless(self):  ## from a google prompt
        p = self.pos()
        if not self.frameVisible:  ## make it visible 
            self.setWindowFlags(self.windowFlags() & ~Qt.WindowType.FramelessWindowHint | Qt.WindowType.Window)
            self.frameVisible = True
            self.move(p.x(), p.y()-28) 
            self.resize(self.width(), self.height())
            time.sleep(.03) 
        else:
            self.setWindowFlags(self.windowFlags() | Qt.WindowType.FramelessWindowHint)
            self.frameVisible = False
            self.move(p.x(), p.y()+28)  ## keep the frame stationary
            self.resize(self.width(), self.height())
            time.sleep(.03) 
        self.show()
                                 
### --------------------------------------------------------                                                                                                                                                                        
    def slideShow(self):     
        self.showtime() if not self.running else self.timerStop()
      
    def showtime(self):
        self.running = True
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.works.nextSlide)
        self.timer.start(self.delay)
        self.works.showBtn.setText('End Slide Show')
  
    def timerStop(self):
        if self.timer:
            self.timer.stop()
        self.running = False
        self.works.showBtn.setText('Slide Show')
  
    def clearScene(self):
        self.works.closeHelpMenu()
        self.scene.clear()  
        self.timerStop()
        hold = self.frameVisible
        self.init() 
        self.works.init()
        self.frameVisible = hold                               
                                                                                               
### -------------------------------------------------------- 
    def setUI(self):      
        self.view = QGraphicsView(self)
        self.scene = QGraphicsScene(0, 0, ViewW, ViewH)
        
        self.setMinimumHeight(350);   self.setMinimumWidth(350)
        self.setMaximumHeight(1200);  self.setMaximumWidth(1850)

        self.view.setScene(self.scene)                 

        self.view.viewport().setAttribute(Qt.WidgetAttribute.WA_AcceptTouchEvents, False)     
        self.view.setCacheMode(QGraphicsView.CacheModeFlag.CacheBackground)
        
        self.view.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.view.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
             
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus);  self.setFocus()

        if OneColor:   ##  makes widget one color
            self.setStyleSheet("QWidget {\n" 
                "background-color: rgb(250,250,250);\n"
                "border: 1px solid rgb(250,250,250);\n"
                "color: rgb(250,250,250);\n"      
                "}")
               
        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Window, QColor(230,230,230))
        self.setPalette(palette)
        self.setAutoFillBackground(True)  
        
        self.init()
        
        self.ctr = QGuiApplication.primaryScreen().availableGeometry().center() 
        self.hgt = QGuiApplication.primaryScreen().availableGeometry().height()
         
        x = self.ctr.x() - int(Width/2)
        self.move(x,SetY)
 
        self.works = Works(self)
        self.txtworks = TextWorks(self)
        
        vbox = QVBoxLayout()      
        vbox.addWidget(self.view)           ## default - if True adds setButtons to layout
        vbox.addWidget(self.works.setButtons()) 
       
        self.setLayout(vbox)
        
        self.grabKeyboard()           
        self.setMouseTracking(True)
        self.setAcceptDrops(True)
  
### -------------------------------------------------------- 
if __name__ == '__main__':
    app = QApplication(sys.argv)
    slides = SlideShow()
    sys.exit(app.exec())

### ---------------------- that's all ----------------------





