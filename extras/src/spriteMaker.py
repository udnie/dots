
import sys

from PyQt6.QtCore       import Qt, QPointF, QEvent
from PyQt6.QtGui        import QColor, QGuiApplication, QPen, QPainterPath, QCursor, QPalette                        
from PyQt6.QtWidgets    import QWidget, QApplication, QGraphicsView, QGraphicsScene, \
                                QGraphicsPathItem, QHBoxLayout,  QVBoxLayout
                       
from spriteMakerWorks       import Works
from spriteMakerLoupe       import Loupe, ViewW, ViewH
from spriteMakerPoints      import PointItem, SaveTxy, getColorStr, distance, constrainXY
from spriteMakerSliders     import ButtonsSliders
    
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
### -------------------- spriteMaker.py -------------------- 
''' I've added '-sprite.png' following the file name to the sprite 
    file to prevent overwriting the original when saving it and its 
    outline - especially if the original file is a .png file. 
    There are now three files:
        fileName + '-copy.png' which is the basis of the sprite
        fileName + '-sprite.png' as it's name suggests
        fileName + '.txy' - the point data
    After the first save and to make more edits later load the 
    '-copy.png' file which will load the '.txy' file to continue.
'''      
### --------------------------------------------------------                                                                                                                                                                                                                                                                       
class SpriteMaker(QWidget):  
### --------------------------------------------------------        
    def __init__(self):
        super().__init__()
        
        self.setUI()
        self.show()  
         
### --------------------------------------------------------             
    def init(self):
        self.fileName = ''
        self.key = ''    
        self.pts  = []
      
        self.helpMenu = None
        self.outline  = None 
        self.pixItem  = None
        
        self.btnStyle = None 
        self.loupeWidget = None   
        self.pathColorDot = None
     
        self.outlineSet = False 
        self.slidersSet = False
        self.pathClosed = False
        
        self.color = "lime"  
        self.last = QPointF() 
         
        self.npts = 0                 
        self.rotate = 0.0
        self.scale  = 1.0 
        
### --------------------- event filter ----------------------                
    def eventFilter(self, source, e):          
        if self.outlineSet:  ## used to draw outline      
            if e.type() == QEvent.Type.MouseButtonPress and \
                e.button() == Qt.MouseButton.LeftButton:
                    self.npts = 0  
                    self.addPoints(e.position())
                    self.last = constrainXY(e.position(), 1) 
                                               
            elif e.type() == QEvent.Type.MouseMove and \
                e.buttons() == Qt.MouseButton.LeftButton:
                    self.addPoints(e.position())
                    
            elif e.type() == QEvent.Type.MouseButtonRelease and \
                e.button() == Qt.MouseButton.LeftButton:
                    pt = constrainXY(e.position(), 1)     
                    if self.last != pt:  ## else too many points
                        self.last = pt   
                        self.pts.append(pt)
                    self.updateOutline()     
                              
        elif e.type() == QEvent.Type.MouseButtonDblClick and self.loupeWidget:
            self.loupe.closeLoupe()                       
        return QWidget.eventFilter(self, source, e)
    
    def mousePressEvent(self, e):  
        if e.button() == Qt.MouseButton.RightButton:
            if not self.outlineSet: 
                self.works.openHelpMenu() 
        e.accept() 

### --------------------------------------------------------                                                             
    def keyPressEvent(self, e):
        key = e.key()  
        mod = e.modifiers()   
        
        if key in (Qt.Key.Key_X, Qt.Key.Key_Q, Qt.Key.Key_Escape):
            self.bye()   
            
        elif key == Qt.Key.Key_I and mod & Qt.KeyboardModifier.AltModifier:
            self.works.aye()   
            
        elif key in (Qt.Key.Key_Backspace, Qt.Key.Key_Delete): 
            self.setKey('del')  ## delete a point   
            
        elif key == Qt.Key.Key_Alt:
            self.setKey('opt')  ## add a point  
            
        elif key in (Qt.Key.Key_Space, Qt.Key.Key_Shift):  ## lock magnifier
            self.loupe.holdIt() 
            
        elif key in (Qt.Key.Key_Up, Qt.Key.Key_Right):
            self.shared('last')
            
        elif key in (Qt.Key.Key_Down, Qt.Key.Key_Left):
            self.shared('next')  
        else:
            try:
                key = chr(key) 
            except:
                return
            self.shared(key)
                  
    def shared(self, key):  ## from helpMenu and keyboard 
        match key:
            case 'X' |'Q': 
                self.bye()   
            case 'F':
                self.works.openFiles() 
            case 'O': 
                self.addOutLine()
            case 'P': 
                self.changePathColor()    
            case 'E': 
                self.works.edit()   
            case 'B':
                self.works.background()
            case 'H':
                self.works.openHelpMenu()
            case 'C':
                self.clear()              
            case 'delete':  ## can vary
                self.setKey('del')  ## delete a point        
            case 'option':
                self.setKey('opt')  ## add a point       
            case 'shift':  ## lock magnifier
                self.loupe.holdIt()    
            case 'next' | 'last':
                if self.loupeWidget:
                    self.loupe.nextPoint(key) 
            case 'S':
                self.saveTxy.saveSprite()
            case _:
                return
        
    def setKey(self, key): 
        self.key = key
       
    def keyReleaseEvent(self,e):  
        self.key = ''
                                                         
### --------------------------------------------------------
    def addPoints(self, pt): 
        if self.npts == 0:
            self.pts.append(pt)
        self.npts += 1
        if self.npts % 5 == 0: 
            self.pointCheck(pt)  ## look for overlaping points     

    def pointCheck(self, pt):  ## make sure points don't go off the screen
        pt = constrainXY(pt, 1)  
        if distance(pt.x(), self.last.x(), pt.y(), self.last.y()) > 15.0:
            self.last = pt     
            self.pts.append(pt)
            self.updateOutline()
        elif distance(pt.x(), self.last.x(), pt.y(), self.last.y()) < 2.5:
            return
                                                                           
    def addOutLine(self):
        if self.pathClosed:
            return        
        if len(self.pts) == 0 and self.slidersSet and not self.outlineSet:
            self.outlineSet = True
            self.setCursor(QCursor(Qt.CursorShape.CrossCursor))
            self.buttonsSliders.setPathColorDot()      
            self.buttonsSliders.addBtn.setStyleSheet('background-color: rgba(0,125,255,80)')
            self.buttonsSliders.addBtn.setText("Close Outline")     
        elif self.outlineSet and not self.pathClosed: 
            self.closeOutLine()    
            self.resetAddBtn()
            
    def resetAddBtn(self):
        self.buttonsSliders.addBtn.setStyleSheet('background: qlineargradient(x1:0, y1:0, \
                x2:0, y2:1, stop:0 #e0e0e0, stop:1 #ffffff)')
        self.buttonsSliders.addBtn.setText("Outline")
            
    def closeOutLine(self):
        self.setCursor(QCursor(Qt.CursorShape.ArrowCursor))     
        self.outlineSet = False 
        self.pathClosed = True
        self.updateOutline()  ## close it         
        self.redrawPoints(True)  ## True - constrain XY at close
        self.works.editingOn = True     
        self.buttonsSliders.addBtn.setEnabled(False)
        
    def changePathColor(self):
        self.loupe.removeFrame()
        self.color = getColorStr()
        self.buttonsSliders.setPathColorDot()
        self.updateOutline()
        if self.loupeWidget:
            self.loupe.loupeit(self.loupe.idx)
            self.removePointItems()
            self.works.editingOn = False

    def updateOutline(self):  ## make a path from pathMaker pts
        self.deleteOutline()
        w = 1.5  
        if self.outlineSet:
            w = 2.5   
        self.outline = QGraphicsPathItem(self.setPaintPath(self.pathClosed))
        self.outline.setPen(QPen(QColor(self.color), w, Qt.PenStyle.SolidLine))
        self.outline.setZValue(100) 
        self.scene.addItem(self.outline)
        self.buttonsSliders.setPathColorDot()
            
    def deleteOutline(self): 
        if len(self.pts) > 0 and self.outline:
            self.scene.removeItem(self.outline)
            self.outline = None
                           
    def setPaintPath(self, bool=False): 
        path = QPainterPath()
        for pt in self.pts: 
            if not path.elementCount():
                path.moveTo(QPointF(pt))
            path.lineTo(QPointF(pt)) 
        if bool: 
            path.closeSubpath()
        return path
                                      
### --------------------------------------------------------  
    def addPointItems(self, final=False):  ## final check using constraints
        idx = 200  ## Zvalues
        for i in range(0, len(self.pts)):  
            if final: self.pts[i] = constrainXY(self.pts[i],1)
            self.scene.addItem(PointItem(self.pts[i], i, idx, self))
            idx += 1
       
    def redrawPoints(self, final=False): 
        if self.works.editingOn:
            self.removePointItems()
        self.addPointItems(final)
    
    def removePointItems(self): 
        for p in self.scene.items():
            if p.zValue() >= 200 and p.type == 'pt':  ## should only be points
                self.scene.removeItem(p)
                                                                                       
### --------------------------------------------------------               
    def clear(self):
        self.scene.clear()
        self.init() 
        self.works.init()
        self.loupe.closeWidget()
        self.loupe.init()
        self.resetAddBtn()
        self.setCursor(QCursor(Qt.CursorShape.ArrowCursor)) 
  
    def bye(self):  
        QGuiApplication.restoreOverrideCursor() 
        self.works.closeHelpMenu()
        self.loupe.closeWidget()  
        self.close()

### -------------------------------------------------------- 
    def setUI(self):
        self.view = QGraphicsView(self)
        self.scene = QGraphicsScene()
        self.view.setScene(self.scene)
                      
        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Window, QColor(230,230,230))
        self.setPalette(palette)
        self.setAutoFillBackground(True)  
                                     
        ctr = QGuiApplication.primaryScreen().availableGeometry().center()
        x = int(((ctr.x() * 2 ) - Width)/2)
        self.setGeometry(x, 200,Width,Height)
        
        self.setFixedSize(Width,Height)     
        self.setWindowTitle("spriteMaker")
        
        self.scene.setSceneRect(0,0,ViewW,ViewH-2) 
     
        self.setStyleSheet("QGraphicsView {\n"
            "background-color: rgb(250,250,250);\n"
            "border: 1px solid rgb(125,125,125);\n"
            "color: rgb(125,125,125);\n"
            "}")

        self.init()     
                
        self.works = Works(self)
        self.loupe = Loupe(self)
        
        self.saveTxy = SaveTxy(self)
        self.buttonsSliders = ButtonsSliders(self)
        
        self.buttons = self.buttonsSliders.setButtons()
        self.sliders = self.buttonsSliders.setSliders()
                        
        hbox = QHBoxLayout()            
        hbox.addWidget(self.view) 
        hbox.addWidget(self.sliders) 
                 
        vbox = QVBoxLayout()
        vbox.addLayout(hbox)
        vbox.addWidget(self.buttons, Qt.AlignmentFlag.AlignHCenter)
               
        self.setLayout(vbox)
          
        self.view.viewport().installEventFilter(self)  
        self.view.viewport().setAttribute(Qt.WidgetAttribute.WA_AcceptTouchEvents, False)   
         
        self.buttonsSliders.enableSliders()  ## default false
        self.buttonsSliders.addBtn.setDisabled(True)   
    
        self.setMouseTracking(True)
        self.grabKeyboard() 
        
### -------------------------------------------------------- 
if __name__ == '__main__':
    app = QApplication(sys.argv) 
    app.setStyleSheet(STYLE)  ## for buttons
    boo = SpriteMaker()
    sys.exit(app.exec())

### ---------------------- that's all ----------------------



