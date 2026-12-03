
import sys
import os
import math
import time

from pathlib            import Path

from PyQt6.QtCore       import Qt, QPointF, QTimer
from PyQt6.QtGui        import QFont
from PyQt6.QtWidgets    import QLabel, QHBoxLayout, QPushButton, QMessageBox, \
                                QFileDialog, QFrame, QGraphicsTextItem
                                
from videoPlayerHelp    import SlideShowHelp

Ext = (".tif", ".png", ".jpg", ".jpeg", ".webp")
Hpad = 60  ## padding for buttons added to height

### ------------------- slideShowWorks.py ------------------
''' classes: TextWorks and Works - overflow from slideShow '''
### --------------------------------------------------------
class TextWorks: 
### --------------------------------------------------------
    def __init__(self, parent):
        super().__init__()
    
        self.slideShow = parent
        self.works = self.slideShow.works
  
### --------------------------------------------------------       
    def addTextItem(self, fileName):   
        if self.works.textItem:
            self.slideShow.scene.removeItem(self.works.textItem)
            self.works.textItem = None  
              
        if txt := self.tagIt(fileName):
            self.works.textItem = txt
            self.works.textItem.setZValue(100) 
            self.works.textItem.setPos(self.textXY()) 
            self.slideShow.scene.addItem(self.works.textItem)
 
    def toggleText(self):   
        if self.slideShow.pixItem:    
            if not self.works.setTags:
                self.works.setTags = True
                self.addTextItem(self.slideShow.fileName)
                
            elif self.works.textItem:
                self.slideShow.scene.removeItem(self.works.textItem)
                self.works.textItem = None
                self.works.setTags = False
   
    def tagIt(self, file):   
        try:
            width, height = self.slideShow.saveW, self.slideShow.saveH   
            asp = math.floor(width/height *100)/100.0  
        except:
            self.msgbox('tagIt: problem with ' + os.path.basename(file))
            return None
      
        file = self.works.path +'/'+ file
        path = Path(file).parts[-3:]
        path = '/'+ path[0] +'/'+ path[1] +'/'+ path[2]
  
        if self.slideShow.rot in (90, 270):  ## recalc for rotation
            asp = math.floor(height/width *100)/100.0    
            tag = (f"{path}   {(height)}X{int(width)}   asp {asp}")           
        else:
            tag = (f"{path}   {int(width)}X{int(height)}   asp {asp}")  
                 
        textItem = QGraphicsTextItem(tag.strip())
        font = QFont("Arial", 14)
        textItem.setFont(font)
        return textItem
    
    def textXY(self):   
        self.slideShow.setScene()  
        W = int((self.slideShow.width() - self.works.textItem.boundingRect().width())/2)
        return QPointF(W-15, self.slideShow.view.height()-35) 
                
### --------------------------------------------------------
class Works: 
### --------------------------------------------------------
    def __init__(self, parent):
        super().__init__()
       
        self.slideShow = parent
        self.qtstring = 'PyQt6'  ## updated by scripts to reflect framework
                    
        self.init()
        
### --------------------------------------------------------
    def init(self):  ## on each new files action
        self.helpMenu   = None
        self.textItem   = None
        self.current    = 0
        self.path       = ''
        self.setTags    = True  ## toggle textItems on/off

### --------------------------------------------------------
    def openHelpMenu(self):
        if self.helpMenu:
            self.closeHelpMenu()
            self.helpMenu = None
        else:
            if self.slideShow.running:
                self.slideShow.timerStop()
            self.helpMenu = SlideShowHelp(self.slideShow)

    def closeHelpMenu(self):
        if self.helpMenu: 
            self.helpMenu.tableClose()
            self.helpMenu.close() 
                                                                                                                                                      
    def nextSlide(self):
        if length := len(self.slideShow.files):
            if length == 0:
                return   
            if length == 1 or self.current + 1 > length -1:
                self.current = 0       
            else:
                self.current += 1             
            self.slideShow.rot = 0
            self.slideShow.addPixItem(self.slideShow.files[self.current])
            
    def backOne(self):
        if length := len(self.slideShow.files):
            if length == 0:
                return
            if self.current >= 0 and self.current <= length:
                self.current -= 1   
            if self.current < 0:
                self.current = length -1         
            self.slideShow.rot = 0
            self.slideShow.addPixItem(self.slideShow.files[self.current])
     
    def removeCurrentSlide(self):
        if len(self.slideshow.files) > 0:     
            self.slideshow.files.pop(self.current)   
            time.sleep(.02)       
            if len(self.slideshow.files) == 0:
                self.sldeShow.scene.removeItem(self.slideShow.pixItem)
                if self.works.textItem:
                    self.slideShow.scene.removeItem(self.works.textItem)      
            elif len(self.slideshow.files) >= 1:
                self.nextSlide()
                time.sleep(.02) 
                
    def setOrigin(self, pix):   
        b = pix.boundingRect()
        op = QPointF(b.width()/2, b.height()/2)
        pix.setTransformOriginPoint(op)
        pix.setTransformationMode(Qt.TransformationMode.SmoothTransformation)
  
    def toggleButtons(self):
        self.slideShow.toggleFrameless()  
        if self.slideShow.buttonsVisible:
            self.slideShow.buttonsVisible = False
            self.buttonGroup.hide()
            self.slideShow.resize(self.slideShow.width(), self.slideShow.height()-Hpad)
            time.sleep(.03)    
        elif not self.slideShow.buttonsVisible:
            self.buttonGroup.show()
            self.slideShow.buttonsVisible = True
            self.slideShow.resize(self.slideShow.width(), self.slideShow.height()+Hpad)
            time.sleep(.03) 
                   
### -------------------------------------------------------- 
    def fileChooser(self):  ## from button or menu
        if path := self.selectDirectory():  ## only
            self.path = path
            self.openFiles(path)
            
    def selectDirectory(self):
        path = QFileDialog.getExistingDirectory(self.slideShow, '') 
        if not path or path == '':
            return 
        os.chdir(path)
        return os.getcwd()                      
                                    
    def openFiles(self, path=''):  ## default - calls self.init()  
        self.startUp(path)  
        if list := self.getPathList():   
            files = self.getFileNames(list)  ##  makes sure they're image files
            self.setImageFiles(files)
    
    def setImageFiles(self, files):
        if files:
            self.slideShow.files = sorted(files)
            self.slideShow.addPixItem(self.slideShow.files[0]) 
            if len(self.slideShow.files) == 1:
                self.msgbox('openFiles: Only One Matching File') 
   
    def startUp(self, path=''):
        self.slideShow.clearScene()  
        if path != '':  
            os.chdir(path);  self.path = os.getcwd()

    def getPathList(self):
        if len(sys.argv) > 1:  ## set starting directory
            self.path = sys.argv[1]
        elif self.path == '':
            self.path = os.getcwd()  
        else:
            files = os.listdir(self.path)  
            return files 
   
    def getFileNames(self, files):  ## make sure it's viewable  
        filenames = []   
        for file in files: 
            path = os.path.join(self.path, file)
            if os.path.isdir(path):  ## ignore directories
                continue  
            file = file.lower();     
            if file[file.rfind('.'):] in Ext:  ## image file               
                filenames.append(file)       
        if len(filenames) == 0:
            self.msgbox('getFileNames: No Files Found')
            return None
        return filenames
               
    def selectFiles(self):  ## keeps the path attached as it might not be the cwd
        self.startUp()
        dialog = QFileDialog(self.slideShow)
        dialog.setFileMode(QFileDialog.FileMode.ExistingFiles) 
        if dialog.exec() == QFileDialog.DialogCode.Accepted:
            filenames = dialog.selectedFiles()
            if filenames:
                files = self.getFileNames(filenames) 
                self.setImageFiles(files)       
     
    def msgbox(self, str, intv=7):
        msg = QMessageBox()
        msg.setStyleSheet('background-color: rgb(250,250,250);')
        msg.setText(str)
        timer = QTimer(msg)
        timer.setSingleShot(True)
        timer.setInterval(intv*1000)
        timer.timeout.connect(msg.close)
        timer.start()
        msg.exec() 
         
    def aye(self):   
        path = Path.cwd()
        aspect = f'{self.slideShow.aspect:.2f}' if self.slideShow.aspect > 0 \
            else ''                  
        if self.slideShow.fileName != '':
            file = self.path +'/'+ self.slideShow.fileName
            path = Path(file).parts[-3:]
            paths = '/'+ path[0] +'/'+ path[1] +'/'+ path[2]
            paths = paths + '    ' + aspect   
        else:
            paths = f'/{path.parent.name}/{path.name}' 
        self.msgbox(f'{self.qtstring}    {self.slideShow.player}\n{paths}')
                                               
### -------------------------------------------------------- 
    def setButtons(self): 
        self.buttonGroup = QLabel()
        self.buttonGroup.setFixedHeight(50)
  
        self.buttonGroup.setStyleSheet("QPushButton {\n"               
            "max-width:   200px;\n"
            "max-height:   40px;\n"  ## 30 must be the default
            "font-size:    13px;\n"
            "}")   
        
        filesBtn = QPushButton("Files") 
        self.showBtn = QPushButton("Slide Show") 
        helpBtn = QPushButton("Help")
        clearBtn = QPushButton("Clear")
        quitBtn = QPushButton("Quit")        
          
        filesBtn.clicked.connect(self.fileChooser)
        helpBtn.clicked.connect(lambda: self.slideShow.slideMenuKeys('H'))
        self.showBtn.clicked.connect(lambda: self.slideShow.slideMenuKeys('S'))
        clearBtn.clicked.connect(self.slideShow.clearScene)
        quitBtn.clicked.connect(lambda: self.slideShow.slideMenuKeys('X'))
        
        hbox = QHBoxLayout()
        
        hbox.addSpacing(50)       
        hbox.addWidget(filesBtn)
        hbox.addSpacing(50)   
        hbox.addWidget(self.showBtn)
        hbox.addSpacing(50)      
        hbox.addWidget(helpBtn)
        hbox.addSpacing(50)       
        hbox.addWidget(clearBtn)
        hbox.addSpacing(50)
        hbox.addWidget(quitBtn)
            
        self.buttonGroup.setLayout(hbox)
        self.buttonGroup.setFrameStyle(QFrame.Shape.Box|QFrame.Shadow.Plain)
        self.buttonGroup.setLineWidth(1)
  
        return self.buttonGroup

### ---------------------- that's all ----------------------





