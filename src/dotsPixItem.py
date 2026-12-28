
from PyQt6.QtCore       import Qt, QPoint, pyqtSlot, QPointF, QTimer
from PyQt6.QtGui        import QImage, QPen, QPixmap, QColor, QCursor, QTransform
from PyQt6.QtWidgets    import QGraphicsPixmapItem

from dotsShared         import common, MoveKeys, RotateKeys, ControlKeys
from dotsPixWorks       import Works
from dotsPixWidget      import PixWidget
from dotsSideGig        import MsgBox, tagBkg
from dotsHelpMonkey     import PixHelp

from dotsShadowMaker    import ShadowMaker  ## imports opencv thru Shadow
from dotsAnimation      import fin

TagKeys = ('/','enter','return') 
SharedKeys = ('F','M','T','del','tag','shift','enter','return')

### --------------------- dotsPixItem ----------------------
''' Primary dots screen object - a sprite, helpMenu in HelpMonkey '''
### --------------------------------------------------------
class PixItem(QGraphicsPixmapItem):
### --------------------------------------------------------
    def __init__(self, fileName, id, x, y, parent, mirror=False, str=''):
        super().__init__()

        self.canvas = parent
        self.scene  = self.canvas.scene
        self.mapper = self.canvas.mapper
    
        self.type = 'pix'
        self.fileName = fileName
  
        self.widgetOn = False   
        self.flopped = mirror
        self.id = int(id)  ## used by mapper

        self.x = x 
        self.y = y
        
        self.shadow = None  ## a dictionary to maintain shadow data if there is one
        self.shadowMaker = ShadowMaker(self)  ## returns isActive equals False if from shadow_dummy
        
        self.works = Works(self.canvas, self)  ## functions and PixSizes moved from here
        self.helpMenu = None
          
        img = None
        img = QImage(self.fileName)

        ## see pixSizes dictionary to make changes - moved to pixWorks
        newW, newH = self.works.setPixSizes(  
            img.width() * common["factor"],  ## from screens
            img.height() * common["factor"])
   
        ## don't change
        img = img.scaled(int(newW), int(newH),
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation)

        self.width   = img.width()
        self.height  = img.height()  
        self.imgFile = img

        del img

        self.key = ""
        self.dragCnt = 0
        
        self.part = ""  ## used by wings 
        self.sharedKeys = SharedKeys
  
        self.alpha2 = 1.0  ## alpha was already being used and opacity can be a function
        self.scale  = 1.0
        self.rotation = 0
        self.speed = 1  ## used by animation to modify duration 
             
        self.setZValue(self.id+100) if self.id < 100 else self.setZValue(self.id)
             
        self.isHidden = False  ## acts as toggle
        self.locked = False
        self.tag = ''
        
        self.anime  = None   
        self.widget = None
 
        self.dragAnchor = QPoint()
        self.offset = QPointF()  ## difference in x,y between pixitem and shadow when linked
        
        self.initX = 0
        self.initY = 0

        self.setPos(self.x, self.y)
        self.setMirrored(mirror)
        
        self.setAcceptHoverEvents(True)
        self.setFlags(True)
    
### --------------------------------------------------------
    def paint(self, painter, option, widget):  ## use paintEvent for widgets
        super().paint(painter, option, widget) ## only place this is required - why??
        if self.isSelected():
            painter.setPen(QPen(QColor("lime"), 2, Qt.PenStyle.SolidLine))
            painter.drawRect(self.boundingRect())
               
    def hoverLeaveEvent(self, e):
        if self.locked:
            self.mapper.clearTagGroup()
        if self.key in TagKeys or self.mapper.tagSet: 
            self.works.clearTag() 
        e.accept()

    def setFlags(self, bool):
        self.setFlag(QGraphicsPixmapItem.GraphicsItemFlag.ItemIsSelectable, bool)  
        self.setFlag(QGraphicsPixmapItem.GraphicsItemFlag.ItemIsMovable, bool)
        self.setFlag(QGraphicsPixmapItem.GraphicsItemFlag.ItemSendsScenePositionChanges, False)          
        self.setFlag(QGraphicsPixmapItem.GraphicsItemFlag.ItemDoesntPropagateOpacityToChildren, True)
        self.setFlag(QGraphicsPixmapItem.GraphicsItemFlag.ItemSendsGeometryChanges, False)      
        if self.locked:
            self.setFlag(QGraphicsPixmapItem.GraphicsItemFlag.ItemIsMovable, False)
                                         
### --------------------------------------------------------
    @pyqtSlot(str)  ## updated by storyboard directly 
    def setPixKeys(self, key):  ## the decorator is suppose to get a better response
        self.key = key    
        if self.canvas.bkgMaker.widget:  ## so the widget can use movekwys to set rates
            return                               ## handled in bkgitem as well
        elif self.isHidden or self.isSelected():
            if not self.locked:
                if key in RotateKeys:
                    self.works.rotateThis(key)
                elif key in ("<",">"):
                    self.works.scaleThis(key)  
                elif key in MoveKeys:
                    self.moveThis(MoveKeys[key])
                    
    def mousePressEvent(self, e):   
        if not self.canvas.animationRunning: ## 'resume', 'pause' - animation running
            ''' right mouse clk triggers Animation menu (context menu) on selected screen items '''
            if e.buttons() == Qt.MouseButton.RightButton:  ## left button selects pixitem
                if len(self.scene.selectedItems()) == 0:
                    self.addWidget() if not self.widget else \
                        self.works.closeWidget()  ## nothing selected - add pixWidget

                elif self.canvas.animeHelp:
                    self.canvas.sideCar.closeAnimeHelp()
                    
            elif e.buttons() == Qt.MouseButton.LeftButton:  
                if self.key in self.sharedKeys:
                    self.shared(self.key) 
                    
                elif self.canvas.animeHelp:
                    self.canvas.sideCar.closeAnimeHelp()
                
                elif self.widget:
                    self.works.closeWidget() 
                               
                elif self.helpMenu: 
                    self.closeHelpMenu()
                        
            self.initX, self.initY = self.x, self.y  
            self.dragAnchor = self.mapToScene(e.pos())
            e.accept()

    def shared(self, key):  ## with helpMenu
        if key == 'M': key = 'H'
        match key:
            case 'del':   
                self.deletePix()        
            case 'shift': 
                self.setZValue(self.zValue()-1)       
            case 'tag':   
                self.tagThis()   
            case 'enter' | 'return':            ## send to front
                self.setZValue(self.mapper.toFront(1))
            case 'T':                    ## '\' backslash
                self.lockSprite() if not self.locked else self.unlockSprite()
                self.tagThis()                        
            case 'F':                           ## flop it
                self.setMirrored(False) if self.flopped else self.setMirrored(True)  
            case 'H': 
                self.openMenu() if not self.helpMenu else self.closeHelpMenu() 
        key = ''    

    def openMenu(self):
        self.canvas.sideCar.clearWidgets()
        x, y = self.works.makeXY()  
        self.helpMenu = PixHelp(self, x, 'pix')
        self.canvas.offMenuClick = self.helpMenu
        
    def closeHelpMenu(self):
        if self.helpMenu:
            self.helpMenu.closeMenu()
            self.helpMenu = None
            self.canvas.offMenuClick = None
     
### -------------------------------------------------------
    def mouseMoveEvent(self, e):
        if 'frame' in self.fileName or self.locked:
            return
        if self.canvas.control not in ControlKeys:  ## 'resume', 'pause' - animation running
            if self.key in TagKeys or self.mapper.tagSet:
                self.works.clearTag() 
            self.works.updateXY(self.mapToScene(e.pos()))
            self.setPos(self.x, self.y)
            self.dragCnt +=1
            if self.key == 'opt' and self.dragCnt % 10 == 0:  
                self.works.cloneThis() 
            e.accept()
            
    def mouseReleaseEvent(self, e): 
        self.dragCnt = 0   
        self.works.updateXY(self.mapToScene(e.pos()))
        self.setPos(self.x, self.y)  
        self.mapper.clearTagGroup()
        e.accept()
        
    def mouseDoubleClickEvent(self, e):
        if self.canvas.control not in ControlKeys:  ## 'resume', 'pause' - animation running
            if self.canvas.key == 'noMap':   ## consumed map's dblclk need to set it back 
                self.canvas.setKeys('')      
                if not self.isHidden or self.isSelected():
                    self.setSelected(True) 
                    return           
            
            if self.key in self.sharedKeys:
                return   
            
            if self.isHidden:  ## otherwise you're stuck if others are selected as the others will become hidden
                self.setSelected(True) 
                self.isHidden = False  
                
            elif self.canvas.key not in self.sharedKeys:
                if not self.isSelected():
                    self.setSelected(True)
                      
                elif self.isSelected():
                    self.setSelected(False)
                self.isHidden = False 
                    
            self.canvas.sideCar.clearWidgets()
            e.accept()

### --------------------------------------------------------
    def itemChange(self, change, value):  ## continue to updatePath when animated
        if self.shadowMaker and self.shadowMaker.isActive and self.shadowMaker.linked:
            if change == QGraphicsPixmapItem.GraphicsItemChange.ItemScenePositionHasChanged: 
                self.shadowMaker.shadow.setPos(self.pos()+ self.offset)      
        return super(QGraphicsPixmapItem, self).itemChange(change, value)

### --------------------------------------------------------
    def addWidget(self):  ## won't work in works 
        # self.works.closeWidget()
        self.canvas.sideCar.clearWidgets()
        self.widget = PixWidget(self)   
         
        x, y = self.works.makeXY()  ## uses maptoGlobal   
        
        x = x - int(self.widget.WidgetW + 15)
        y = y - int(self.widget.WidgetH*.20)
   
        self.widget.save = QPointF(x,y)
        self.widget.move(x,y)
        
        self.works.resetSliders()
        # self.setLockBtnText()    ### testing - not needed for next widget

    def addShadow(self):  ## from pixwidget 
        if self.shadowMaker and self.shadowMaker.isActive:
            if 'bat-pivot' in self.fileName:
                self.works.closeWidget()
                MsgBox("No Shadows for BatWings", 4)
                return 
            elif not self.shadowMaker.shadow and self.shadowMaker.isOpenCV:
                self.shadowMaker.works.cleanUpShadow()
                self.shadowMaker.init()  ## this holds much of the shadows state   
                self.shadowMaker.addShadow(self.x, self.y, common["ViewW"],common["ViewH"])
                self.works.closeWidget()   
                self.shadow = self.shadowMaker.shadow 
                                                    
    def setMirrored(self, bool): 
        self.flopped = bool   
        transform = QTransform().scale(-1,1) if self.flopped \
            else QTransform().scale(1,1)
        pix = QPixmap.fromImage(self.imgFile)
        self.setPixmap(pix.transformed(transform))
        self.setTransformationMode(Qt.TransformationMode.SmoothTransformation)
        
    def tagThis(self):
        p = QCursor.pos()
        self.canvas.mapper.clearTagGroup()
        tagBkg(self, self.canvas.mapFromGlobal(QPoint(p.x(), p.y()-20))) 

### --------------------------------------------------------       
    def moveThis(self, key):
        self.setOriginPt()  ## updates width and height also
        self.x += key[0]
        self.y += key[1]
        self.x = self.works.constrainX(self.x)
        self.y = self.works.constrainY(self.y)
        self.setPos(self.x, self.y) 
 
    def setOriginPt(self):    
        b = self.boundingRect()
        op = QPointF(b.width()/2, b.height()/2)
        self.setTransformOriginPoint(op)
        self.setTransformationMode(Qt.TransformationMode.SmoothTransformation)
     
    def setLockBtnText(self):
        if self.widget:
            self.widget.lockBtn.setText('Lock') if not self.locked else \
                self.widget.lockBtn.setText('UnLock')    
        
    def lockSprite(self):
        self.locked = True     
        self.setFlag(QGraphicsPixmapItem.GraphicsItemFlag.ItemIsMovable, False)
        
    def unlockSprite(self):
        self.locked = False
        self.setFlag(QGraphicsPixmapItem.GraphicsItemFlag.ItemIsMovable, True) 
   
    def deletePix(self):
        if self.shadowMaker and self.shadowMaker.isActive:
            self.shadowMaker.works.deleteShadow()
        self.works.closeWidget()
        self.anime 
        self.anime = fin(self)
        self.anime.start()
        self.anime.finished.connect(self.works.removeThis)
                
### -------------------- dotsPixItem -----------------------

         
