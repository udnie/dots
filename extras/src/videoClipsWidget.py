

from PyQt6.QtCore       import Qt, QRectF
from PyQt6.QtGui        import QColor, QPen, QPainter, QFont                 
from PyQt6.QtWidgets    import QWidget, QHBoxLayout, QGroupBox, QLabel,QSlider,\
                                QPushButton, QVBoxLayout
               
### ------------------ videoClipsWidget.py -----------------
''' global Keys, format settings and clipsWidget Settings '''
### --------------------------------------------------------

Keys  = {
    'A': (1.33, 698,  525,  960,  720),  ##  4:3 apple horizontal    
    'F': (1.50, 788,  525, 1080,  720),  ##  3:2 horizontal   
    'H': (1.77, 929,  525, 1280,  720),  ## 16:9 horizontal
    'S': (1.00, 525,  525,  720,  720),  ##  1:1 square   
    'U': (0.75, 525,  698,  720,  960),  ##  3:4 digital-camera/iphone vertical  
    'T': (0.66, 525,  788,  720, 1080),  ##  2:3 vertical   
    'V': (0.56, 525,  929,  720, 1280),  ## 9:16 vertical
}

AspKeys = list(Keys.keys())

### --------------------------------------------------------        
class Settings(QWidget):  ## settings for clipsMaker and autoAspect
### -------------------------------------------------------- 
    def __init__(self, parent, switch='', off=0): 
        super().__init__()

        self.setUI(parent, switch, off)                                                                  
        self.show()

### --------------------------------------------------------
    def paintEvent(self, e):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)   
        rect = QRectF(2, 2, self.WidgetW-4, self.WidgetH-4)                   
        painter.setPen(QPen(QColor(0, 80, 255), 5, Qt.PenStyle.SolidLine,            
            Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
        painter.setBrush(QColor(225, 100, 30, 255))
        painter.drawRoundedRect(rect, 15, 15)
  
    def setFpsVal(self, val):
        self.clips.Fps = val
        self.fpsValue.setText(f'{val:5}')
        
    def setMaxVal(self, val):
        v = int(val/25); val = v * 25
        self.clips.Max = val
        self.maxValue.setText(f'{val:5}')
        
    def setWaitVal(self, val):
        self.clips.Wpr = val
        self.waitValue.setText(f'{val:5}')
        
    def setRnfVal(self, val):
        if self.clips.SkipFrames and val < 1: 
            self.parent.shared.msgbox("Must be between 1 and 30")
            return
        self.clips.Rnf = val
        self.rnfValue.setText(f'{val:5}')
    
### --------------------------------------------------------     
    def setUI(self, parent, switch, off): ## 'ClipsMaker Settings'
        
        self.parent = parent
        self.switch = switch
              
        self.clips  = self.parent.clips
        self.WidgetW, self.WidgetH = 525.0, 320.0
                 
        label = QLabel('ClipsMaker Settings', alignment=Qt.AlignmentFlag.AlignHCenter)
        label.setFont(QFont("Arial", 15))
        
        vbox = QVBoxLayout()
        vbox.addSpacing(20) 
        vbox.addWidget(label)
        vbox.addSpacing(5) 
        vbox.addWidget(self.sliderGroup(), alignment=Qt.AlignmentFlag.AlignVCenter)
        vbox.addSpacing(80) 
     
        hbox = QHBoxLayout()    
        hbox.addLayout(vbox)
        hbox.addWidget(self.buttonGroup(), alignment=Qt.AlignmentFlag.AlignVCenter)
        hbox.addSpacing(10)   
      
        self.setLayout(hbox)
    
        self.setFixedHeight(int(self.WidgetH))  
        self.setStyleSheet('background-color: transparent')
      
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setWindowFlags(Qt.WindowType.Window| \
            Qt.WindowType.CustomizeWindowHint| \
            Qt.WindowType.WindowStaysOnTopHint)
              
        p = self.parent.pos()
        x = int(p.x() + (self.parent.width()/2)) - int(self.WidgetW/2)
        y = int(p.y() + (self.parent.height()/2)) - int(self.WidgetH/2)   
        
        self.move(x+off, y)

### --------------------------------------------------------      
    def sliderGroup(self):
        groupBox = QGroupBox()   
        groupBox.setFixedHeight(165)         
        groupBox.setFixedWidth(int(300))
        groupBox.setStyleSheet('background: rgb(245, 245, 245)')
        
        style = """ QSlider::handle:horizontal {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                stop:0 #e4e4e4, stop:1 #4f4f4f);
            border: 1px solid rgb(115,115,115);
            width: 11px;
            margin: -7px 0;
            border-radius: 3px;} """
            
        self.fpslabel = QLabel('FPS')  ## write n'frames per second 
        self.fpslabel.setFixedWidth(40)
        self.fpsValue = QLabel(str(self.clips.Fps), alignment=Qt.AlignmentFlag.AlignRight)       
            
        self.fpsSlider =  QSlider(Qt.Orientation.Horizontal)    
        self.fpsSlider.setMinimum(5)  ## below 5 or some combinations of fps/wpr produces garbage
        self.fpsSlider.setMaximum(30) 
        
        self.fpsSlider.setSingleStep(1)
        self.fpsSlider.setTickInterval(5) 
        self.fpsSlider.setValue(self.clips.Fps)
        self.fpsSlider.setFixedWidth(180)
        self.fpsSlider.setTickPosition(QSlider.TickPosition.TicksBelow)
        self.fpsSlider.valueChanged.connect(self.setFpsVal)
        self.fpsSlider.setStyleSheet(style)
            
        self.maxlabel = QLabel('MAX')  ## max number to read and write
        self.maxlabel.setFixedWidth(40)  
        self.maxValue = QLabel(str(self.clips.Max), alignment=Qt.AlignmentFlag.AlignRight) 
        
        self.maxSlider = QSlider(Qt.Orientation.Horizontal)  
        self.maxSlider.setMinimum(25)
        self.maxSlider.setMaximum(650) 
        
        self.maxSlider.setSingleStep(25)
        self.maxSlider.setTickInterval(50)  
        self.maxSlider.setValue(self.clips.Max)
        self.maxSlider.setFixedWidth(180)
        self.maxSlider.setTickPosition(QSlider.TickPosition.TicksBelow)
        self.maxSlider.valueChanged.connect(self.setMaxVal)
        self.maxSlider.setStyleSheet(style)
 
        self.waitlabel = QLabel('WPR')   ## writes per read
        self.waitlabel.setFixedWidth(40)
        self.waitValue = QLabel(str(self.clips.Wpr), alignment=Qt.AlignmentFlag.AlignRight) 
        
        self.waitSlider = QSlider(Qt.Orientation.Horizontal)   
        self.waitSlider.setMinimum(1)
        self.waitSlider.setMaximum(7)  
        
        self.waitSlider.setSingleStep(1)  
        self.waitSlider.setTickInterval(1) 
        self.waitSlider.setValue(int(self.clips.Wpr))
        self.waitSlider.setFixedWidth(180)
        self.waitSlider.setTickPosition(QSlider.TickPosition.TicksBelow)
        self.waitSlider.valueChanged.connect(self.setWaitVal)
        self.waitSlider.setStyleSheet(style)
        
        self.rnflabel = QLabel("RNF")  ## read Nth frame
        self.rnflabel.setFixedWidth(40)
        self.rnfValue = QLabel(str(self.clips.Rnf), alignment=Qt.AlignmentFlag.AlignRight) 
        
        self.rnfSlider = QSlider(Qt.Orientation.Horizontal)   
        self.rnfSlider.setMinimum(0)  
        self.rnfSlider.setMaximum(30) 
        
        self.rnfSlider.setSingleStep(5)          
        self.rnfSlider.setTickInterval(5)    
        self.rnfSlider.setValue(int(self.clips.Rnf))
        self.rnfSlider.setFixedWidth(180)
        self.rnfSlider.setTickPosition(QSlider.TickPosition.TicksBelow)
        self.rnfSlider.valueChanged.connect(self.setRnfVal)
        self.rnfSlider.setStyleSheet(style)
         
        fhbox = QHBoxLayout()  
        fhbox.addWidget(self.fpslabel)
        fhbox.addWidget(self.fpsSlider) 
        fhbox.addWidget(self.fpsValue)
         
        mhbox = QHBoxLayout()
        mhbox.addWidget(self.maxlabel)    
        mhbox.addWidget(self.maxSlider) 
        mhbox.addWidget(self.maxValue)
       
        whbox = QHBoxLayout()
        whbox.addWidget(self.waitlabel)    
        whbox.addWidget(self.waitSlider) 
        whbox.addWidget(self.waitValue)
         
        nhbox = QHBoxLayout()
        nhbox.addWidget(self.rnflabel)    
        nhbox.addWidget(self.rnfSlider) 
        nhbox.addWidget(self.rnfValue)
        
        vbox = QVBoxLayout()
        vbox.addSpacing(5)       
        vbox.addLayout(fhbox) 
        vbox.addSpacing(5)  
        vbox.addLayout(mhbox) 
        vbox.addSpacing(5)  
        vbox.addLayout(whbox) 
        vbox.addSpacing(5)  
        vbox.addLayout(nhbox) 
        
        groupBox.setLayout(vbox)
        return groupBox     
    
### -------------------------------------------------------- 
    def buttonGroup(self):
        groupBox = QGroupBox()
        groupBox.setAlignment(Qt.AlignmentFlag.AlignCenter) 
        groupBox.setFixedWidth(170)
   
        groupBox.setFixedHeight(270)
        groupBox.setStyleSheet('background: rgb(245, 245, 245)')
      
        self.aspBtn = QPushButton('AutoAspect')   ## buttons true/false set in clipsmaker
        if self.clips.AutoAspect: 
            self.aspBtn.setText('AutoAspectOn')
        
        self.clpsBtn = QPushButton('MakeClipsOff') 
        if self.clips.MakeClips:
            self.clpsBtn.setText('MakeClipsOn')
            
        self.skipBtn = QPushButton("Nth'Frame") 
        if self.clips.SkipFrames:
            self.skipBtn.setText("Nth'FrameOn")
            
        self.firstBtn = QPushButton('FirstFrame') 
        if self.clips.FirstFrame:
            self.firstBtn.setText('FirstFrameOn')
            
        self.filterBtn = QPushButton('Filter') 
        if self.clips.FilterOn:
            self.filterBtn.setText('FilterOn')
                        
        self.playBtn = QPushButton('PlayVideo')
        if self.clips.PlayVideo:
            self.playBtn.setText('PlayVideoOn')
        
        self.nameBtn = QPushButton('FileName')
        if self.clips.AddFileName:
            self.nameBtn.setText('FileNameOn')
            
        self.makeClipsBtn = QPushButton('Make a Clip')  
        self.makeClipsSelectBtn = QPushButton('Make a Clip - Select')  
        
        self.quitBtn = QPushButton('Close')
        
        if self.switch == '':
            self.aspBtn.clicked.connect(lambda: self.clips.setWidgetButtons("asp"))
            self.clpsBtn.clicked.connect(lambda: self.clips.setWidgetButtons("clips"))
            self.firstBtn.clicked.connect(lambda: self.clips.setWidgetButtons("first"))
            self.skipBtn.clicked.connect(lambda: self.clips.setWidgetButtons("skip"))
            self.filterBtn.clicked.connect(lambda: self.clips.setWidgetButtons("filter"))
            self.playBtn.clicked.connect(lambda: self.clips.setWidgetButtons("play"))
            self.makeClipsBtn.clicked.connect(self.parent.clips.makingClips)
            self.makeClipsSelectBtn.clicked.connect(self.parent.clips.readSelect)
            self.nameBtn.clicked.connect(lambda: self.clips.setWidgetButtons("name"))
            self.quitBtn.clicked.connect(self.clips.closeSettings)
        else:
             self.quitBtn.clicked.connect(self.parent.shared.closeVideoSlideMenus)
  
        hbox = QVBoxLayout(self)
              
        hbox.addWidget(self.aspBtn)
        hbox.addWidget(self.clpsBtn) 
        hbox.addWidget(self.firstBtn)
        hbox.addWidget(self.skipBtn)
        hbox.addWidget(self.filterBtn) 
        hbox.addWidget(self.nameBtn)   
        hbox.addWidget(self.playBtn) 
        hbox.addWidget(self.makeClipsBtn)  
        hbox.addWidget(self.makeClipsSelectBtn) 
        hbox.addWidget(self.quitBtn)
        hbox.addSpacing(10) 
  
        groupBox.setLayout(hbox)
        return groupBox

### ---------------------- that's all ---------------------- 

    
    
