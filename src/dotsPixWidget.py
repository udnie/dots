
import os

from PyQt6.QtCore       import Qt, QPoint, QRectF, QPointF
from PyQt6.QtGui        import QColor, QPen, QPainter
from PyQt6.QtWidgets    import QSlider, QWidget, QGroupBox, QDial, \
                               QLabel, QSlider, QHBoxLayout,  QVBoxLayout, QPushButton
   
from dotsSideGig        import getVuCtr

### -------------------- dotsPixWidget ---------------------       
class PixWidget(QWidget):  
### -------------------------------------------------------- 
    def __init__(self, parent, switch=''):
        super().__init__()
              
        self.setUI(parent, switch)
        self.show()
       
### --------------------------------------------------------              
    def paintEvent(self, e): 
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)        
        rect = QRectF(2, 2, self.WidgetW-4, self.WidgetH-4)
        painter.setPen(QPen(QColor(0,85,225), 5, Qt.PenStyle.SolidLine, 
            Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin)) 
        painter.setBrush(QColor(255,255,0,255))  ## yellow 
        painter.drawRoundedRect(rect, 15, 15)
              
    def mousePressEvent(self, e):
        self.save = e.globalPosition()  ## works the best, needs to change for PyQt6
        if self.switch != '':
            self.canvas.setKeys('N')   
        e.accept()

    def mouseMoveEvent(self, e):
        if self.switch != 'on':
            self.moveThis(e)
            e.accept()
        else:
            e.ignore()
        
    def mouseReleaseEvent(self, e):
        self.moveThis(e)
        e.accept()
            
    def moveThis(self, e):
        if self.switch != 'on':
            dif = e.globalPosition() - self.save      
            self.move(self.pos() + QPoint(int(dif.x()), int(dif.y())) )
            self.save = e.globalPosition()
            e.accept()
        else:
            e.ignore()
            
    def mouseDoubleClickEvent(self, e):
        switch = self.switch
        self.works.closeWidget(switch)
        e.accept()
     
### -------------------------------------------------------- 
    def Rotate(self, val): 
        if self.switch == '':
            self.pix.setOriginPt() 
            self.pix.setRotation(val) 
            self.pix.rotation = val    
            self.rotateValue.setText(f'{val:3}')
                     
    def Speed(self, val): 
        if self.switch == '':
            self.pix.speed = val    
            self.speedValue.setText(f'{val:3}')
  
    def Scale(self,val):
        if self.switch == '':
            self.pix.setOriginPt() 
            op = (val/100)
            self.pix.setScale(op)
            self.pix.scale = op
            self.scaleValue.setText(f'{op:.2f}')
  
    def Opacity(self, val):
        if self.switch == '':
            op = (val/100)
            if op <= 0.001:  ## necessary to animate shadows          
                op = 0.001
            self.pix.setOpacity(op)
            self.pix.alpha2 = op
            self.opacityValue.setText(f'{op:.2f}') 
   
### --------------------------------------------------------
    def setUI(self, parent, switch):           
        self.switch = switch

        self.fileName = '' 
        self.switch = switch
                        
        if self.switch == '':              
            self.pix   = parent
            self.works = self.pix.works
            self.pix.widgetOn = True 
            self.fileName = os.path.basename(self.pix.fileName)
        else:    
            self.canvas = parent
        
        self.type = 'widget' 
        self.setAccessibleName('widget')
        
        self.save = QPointF()
        self.WidgetW, self.WidgetH = 355.0, 285.0
                    
        hbox = QHBoxLayout()
        hbox.addWidget(self.sliderGroup(), Qt.AlignmentFlag.AlignBottom)
        hbox.addSpacing(2) 
        hbox.addWidget(self.buttonGroup(), Qt.AlignmentFlag.AlignBottom)
        self.setLayout(hbox)
        
        self.label.setText(self.fileName)
    
        self.setFixedHeight(int(self.WidgetH))  
        self.setStyleSheet('background-color: rgba(0,0,0,0)')
        self.setContentsMargins(0,15,0,-15) 
        
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setWindowFlags(Qt.WindowType.Window| \
            Qt.WindowType.CustomizeWindowHint| \
            Qt.WindowType.WindowStaysOnTopHint)
                                                                
        if self.switch in('on', 'all'):  ## widget pos() set by pixitem
            x, y = getVuCtr(self.canvas)  
            self.label.setText('FileName goes Here')      
            if self.switch == 'on':
                self.move(x-420,y-320)
            else:
                self.move(x-375,y-130)
                                        
### -------------------------------------------------------- 
    def sliderGroup(self):
        groupBox = QGroupBox('Rotate     Scale   Opacity ')   
        groupBox.setFixedWidth(185)
        groupBox.setAlignment(Qt.AlignmentFlag.AlignCenter)  
        groupBox.setStyleSheet('background: rgb(240, 240, 240)')
   
        self.rotateValue = QLabel('0', alignment=Qt.AlignmentFlag.AlignCenter)
        self.rotaryDial = QDial()
        self.rotaryDial.setMinimum(0)
        self.rotaryDial.setMaximum(360)
        self.rotaryDial.setSingleStep(5)
        self.rotaryDial.setValue(5)
        self.rotaryDial.setFixedHeight(55)
        self.rotaryDial.setWrapping(False)
        self.rotaryDial.setNotchesVisible(True)
        self.rotaryDial.setNotchTarget(6.0)
        self.rotaryDial.valueChanged.connect(self.Rotate)
        
        self.speedValue = QLabel('1', alignment=Qt.AlignmentFlag.AlignCenter)
        self.speedDial = QDial()
        self.speedDial.setMinimum(1)
        self.speedDial.setMaximum(5)
        self.speedDial.setSingleStep(1)
        self.speedDial.setValue(0)
        self.speedDial.setFixedHeight(50)
        self.speedDial.setWrapping(False)
        self.speedDial.setNotchesVisible(True)
        self.speedDial.valueChanged.connect(self.Speed)   
 
        self.scaleValue = QLabel('1.00', alignment=Qt.AlignmentFlag.AlignRight)
        self.scaleSlider = QSlider(Qt.Orientation.Vertical)
        self.scaleSlider.setMinimum(25)
        self.scaleSlider.setMaximum(225)
        self.scaleSlider.setSingleStep(1)
        self.scaleSlider.setValue(100)
        self.scaleSlider.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.scaleSlider.setTickPosition(QSlider.TickPosition.TicksBothSides)
        self.scaleSlider.setTickInterval(25)  
        self.scaleSlider.valueChanged.connect(self.Scale)   
        
        self.opacityValue = QLabel('1.00', alignment=Qt.AlignmentFlag.AlignRight)
        self.opacitySlider = QSlider(Qt.Orientation.Vertical)
        self.opacitySlider.setMinimum(0)
        self.opacitySlider.setMaximum(100)
        self.opacitySlider.setSingleStep(1)
        self.opacitySlider.setValue(100)
        self.opacitySlider.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.opacitySlider.setTickPosition(QSlider.TickPosition.TicksBothSides)
        self.opacitySlider.setTickInterval(16)  
        self.opacitySlider.valueChanged.connect(self.Opacity)
      
        abox = QVBoxLayout()  
        abox.addSpacing(-5)    
        abox.addWidget(self.rotaryDial)  
        abox.addSpacing(5) 
        abox.addWidget(self.rotateValue)         
        abox.addSpacing(0) 
        abox.addWidget(QLabel('Speed', alignment=Qt.AlignmentFlag.AlignCenter))
        abox.addWidget(self.speedDial)  
   
        sbox = QHBoxLayout()  ## sliders 
        sbox.addSpacing(-10)         
        sbox.addLayout(abox)
        sbox.addSpacing(10)       
        sbox.addWidget(self.scaleSlider) 
        sbox.addSpacing(10)                
        sbox.addWidget(self.opacitySlider) 
        
        vabox = QHBoxLayout()  ## values
        vabox.addSpacing(0) 
        vabox.addWidget(self.speedValue)  
        vabox.addSpacing(0) 
        vabox.addWidget(self.scaleValue)     
        vabox.addSpacing(0) 
        vabox.addWidget(self.opacityValue)  
        vabox.setAlignment(Qt.AlignmentFlag.AlignBottom)
         
        vbox = QVBoxLayout()  
        vbox.addLayout(sbox)
        vbox.addLayout(vabox)
        
        fbox = QHBoxLayout()  
        self.label = QLabel('file name goes here', alignment=Qt.AlignmentFlag.AlignCenter)
        fbox.addWidget(self.label)
        
        vbox.addLayout(fbox)
                   
        groupBox.setLayout(vbox)
        return groupBox
    
### -------------------------------------------------------- 
    def buttonGroup(self):
        groupBox = QGroupBox('Pixitems  ')
        groupBox.setAlignment(Qt.AlignmentFlag.AlignCenter) 
        groupBox.setFixedWidth(115)        
        groupBox.setStyleSheet(
            'background: r rgb(245, 245, 245);\n'
            'font-size: 14pt;\n'
            'font-family: Arial;'
            ) 
        
        shadowBtn = QPushButton('Shadow')
        flopBtn    = QPushButton('Flop')
        cloneBtn  = QPushButton('Clone')
        animeBtn  = QPushButton('Animations')
        delBtn    = QPushButton('Delete')
        helpBtn   = QPushButton('Help')
        self.lockBtn = QPushButton('Un/Lock')
        quitBtn   = QPushButton('Close')
    
        if self.switch == '':
            shadowBtn.clicked.connect(self.pix.addShadow)
            helpBtn.clicked.connect(self.pix.openMenu)
            flopBtn.clicked.connect(lambda: self.pix.shared('F'))
            cloneBtn.clicked.connect(self.works.cloneThis)
            animeBtn.clicked.connect(self.works.animeMenu)
            delBtn.clicked.connect(self.pix.deletePix)
            self.lockBtn.clicked.connect(lambda: self.pix.shared('T'))
            quitBtn.clicked.connect(self.works.closeWidget)
        else: 
            quitBtn.clicked.connect(lambda: self.canvas.setKeys('N'))
                
        vbox = QVBoxLayout(self)
        
        vbox.addWidget(helpBtn)
        vbox.addWidget(shadowBtn)
        vbox.addWidget(self.lockBtn)
        vbox.addWidget(flopBtn)
        vbox.addWidget(cloneBtn)
        vbox.addWidget(delBtn)
        vbox.addWidget(animeBtn)
        vbox.addWidget(quitBtn)
                
        groupBox.setLayout(vbox)
        return groupBox
                                                                                                         
### -------------------- dotsPixWidget ---------------------



