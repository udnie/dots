
from PyQt6.QtCore       import Qt, QPointF      
from PyQt6.QtGui        import QColor                 
from PyQt6.QtWidgets    import QSlider, QGroupBox,  QLabel, QHBoxLayout,\
                                QVBoxLayout, QPushButton, QFrame, QGraphicsEllipseItem
                       
from spriteMakerLoupe   import ViewH

Btns = 820
Width, Height = 860, 840
  
STYLE = """
    QPushButton { 
        background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #e0e0e0, stop:1 #ffffff);
        color: black;
        font-size: 12px;
        border: 1px solid rgb(125, 125, 125);
        border-radius: 3px;
        padding: 3px;
    }
"""

### ------------------- spriteMakerSliders ----------------- 
'''  class; ButtonsSliders and slider functions '''
### --------------------------------------------------------                                                                                                                                                                                                                                                                       
class ButtonsSliders: 
### --------------------------------------------------------        
    def __init__(self, parent):
        super().__init__()
        
        self.spriteMaker = parent
        
        self.works = self.spriteMaker.works
        self.loupe = self.spriteMaker.loupe
          
        self.rotate = 0
        self.scale = 0.0
          
### --------------------------------------------------------   
    def setPathColorDot(self):  ## set path color
        if self.spriteMaker.pathColorDot: self.spriteMaker.scene.removeItem(dot)
        dot = QGraphicsEllipseItem()
        V = 15.0
        dot.setBrush(QColor(self.spriteMaker.color))      
        dot.setRect(700, 700, V, V)  ## right hand corner
        dot.setZValue(300)
        self.spriteMaker.scene.addItem(dot)
                                                      
    def finalizePixmap(self):  ## the set button in sliders
        if self.spriteMaker.pixItem:
            self.loupe.removeFrame()
            self.works.replacePixitem() 
            self.spriteMaker.sliders.setEnabled(False)
            self.setBtn.setEnabled(False)
            self.setBtn.setStyleSheet('background-color: rgb(200, 200, 200)')
            self.spriteMaker.slidersSet = True
            self.addBtn.setEnabled(True)
                                                                                             
    def enableSliders(self, bool=False): 
        self.rotationSlider.setValue(0)
        self.scaleSlider.setValue(100)
        self.spriteMaker.sliders.setEnabled(bool)
                                                         
    def resetSliders(self):
        self.rotationSlider.setValue(int(self.rotate))
        self.scaleSlider.setValue(int(self.scale*100))  
        
    def updSetBtn(self):
        self.setBtn.setStyleSheet('background: qlineargradient(x1:0, y1:0, \
                x2:0, y2:1, stop:0 #e0e0e0, stop:1 #ffffff)')
        self.setBtn.setEnabled(True)
                                                                                                                                                               
### --------------------------------------------------------          
    def setOrigin(self):  
        if self.spriteMaker.pixItem:
            b = self.spriteMaker.pixItem.boundingRect()
            op = QPointF(b.width()/2, b.height()/2)
            self.spriteMaker.pixItem.setTransformOriginPoint(op)
                                       
    def setRotation(self, val):
        self.setOrigin()
        if val < 0:
            val= 0
        self.rotate = val
        self.spriteMaker.pixItem.setRotation(val)
                                                      
    def Rotation(self, val):
        if self.spriteMaker.pixItem:
            op = (val)
            self.setRotation(op)
            self.rotationValue.setText(f"{op:.2f}") 
     
    def setScale(self, val):
        self.setOrigin()
        self.scale = val
        self.spriteMaker.pixItem.setScale(val)
                                
    def Scale(self, val):
        if self.spriteMaker.pixItem:
            op = (val/100)
            self.setScale(op)
            self.scaleValue.setText(f"{op:.2f}") 

### ----------------------------------------------------- 
    def setSliders(self):
        groupBox = QGroupBox()
        groupBox.setFixedSize(80, ViewH+5)
        groupBox.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        
        groupBox.setStyleSheet("QGroupBox {\n"
            "background-color: rgb(220,220,220);\n"
            "border: 1px solid rgb(125,125,125);\n"
            "}")
        
        self.scaleValue = QLabel("1.00")
        self.scaleSlider = QSlider(Qt.Orientation.Vertical,                   
            minimum=50, maximum=250, singleStep=1, value=100)
        
        self.scaleSlider.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.scaleSlider.setTickPosition(QSlider.TickPosition.TicksBothSides)
        
        self.scaleSlider.setTickInterval(10)  
        self.scaleSlider.setFixedSize(50,260)
        
        self.scaleSlider.valueChanged.connect(self.Scale)
        self.scaleSlider.setStyleSheet("QSlider {\n"
            "background-color: rgb(240,240,240);\n"
            "}")
                  
        self.rotationValue = QLabel("0")
        self.rotationSlider = QSlider(Qt.Orientation.Vertical,                   
            minimum=0, maximum=360, singleStep=1, value=0)
        
        self.rotationSlider.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.rotationSlider.setTickPosition(QSlider.TickPosition.TicksBothSides)
        
        self.rotationSlider.setTickInterval(45)  
        self.rotationSlider.setFixedSize(50,260)
        
        self.rotationSlider.valueChanged.connect(self.Rotation)
        self.rotationSlider.setStyleSheet("QSlider {\n"
            "background-color: rgb(240,240,240);\n"
            "}")
        
        sbox = QVBoxLayout()  ## scale
        sbox.addWidget(QLabel("Scale", alignment=Qt.AlignmentFlag.AlignCenter))
        sbox.addWidget(self.scaleSlider)
        
        sbox.addSpacing(15) 
        sbox.addWidget(self.scaleValue, alignment=Qt.AlignmentFlag.AlignCenter| \
            Qt.AlignmentFlag.AlignBottom) 
         
        rbox = QVBoxLayout()  ## rotation   
        rbox.addWidget(QLabel("Rotation", alignment=Qt.AlignmentFlag.AlignCenter))                  
        rbox.addWidget(self.rotationSlider)
        
        rbox.addSpacing(15) 
        rbox.addWidget(self.rotationValue, alignment=Qt.AlignmentFlag.AlignCenter| \
            Qt.AlignmentFlag.AlignBottom) 
        
        self.setBtn = QPushButton("Set")      
        self.setBtn.clicked.connect(self.finalizePixmap)    
 
        vbox = QVBoxLayout()  
        vbox.addLayout(sbox)
        vbox.addSpacing(20) 
        vbox.addLayout(rbox)
        vbox.addSpacing(10) 
        vbox.addWidget(self.setBtn)
        
        groupBox.setLayout(vbox)
        
        return groupBox
                                                                                  
### --------------------------------------------------------    
    def setButtons(self): 
        self.buttonGroup = QLabel()
        self.buttonGroup.setFixedSize(Btns,60)
        
        filesBtn = QPushButton("Files")      
        filesBtn.clicked.connect(self.works.openFiles)
          
        self.addBtn = QPushButton("Outline")
        self.addBtn.clicked.connect(self.spriteMaker.addOutLine)
    
        changeBtn = QPushButton("Path Color")
        changeBtn.clicked.connect(self.spriteMaker.changePathColor)
  
        backgroundsBtn = QPushButton("Background")
        backgroundsBtn.clicked.connect(self.works.background)

        editBtn = QPushButton("Edit")
        editBtn.clicked.connect(self.works.edit)
        
        helpBtn = QPushButton("Help")
        helpBtn.clicked.connect(self.works.openHelpMenu)
  
        clearBtn = QPushButton("Clear")
        clearBtn.clicked.connect(self.spriteMaker.clear)
     
        saveBtn = QPushButton("Save")
        saveBtn.clicked.connect(self.spriteMaker.saveTxy.saveSprite)
    
        quitBtn= QPushButton("Quit")
        quitBtn.clicked.connect(self.spriteMaker.bye)

        hbox = QHBoxLayout()
        
        hbox.addWidget(filesBtn)
        hbox.addWidget(self.addBtn)
        hbox.addWidget(changeBtn)
        hbox.addWidget(backgroundsBtn)
        hbox.addWidget(helpBtn)
        hbox.addWidget(editBtn)
        hbox.addWidget(clearBtn)   
        hbox.addWidget(saveBtn)
        hbox.addWidget(quitBtn)
            
        self.buttonGroup.setLayout(hbox)
        self.buttonGroup.setFrameStyle(QFrame.Shape.Box|QFrame.Shadow.Plain)
        self.buttonGroup.setLineWidth(1)
        
        return self.buttonGroup
              
### ---------------------- that's all ---------------------- 



