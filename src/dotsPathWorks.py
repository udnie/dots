
import os
import math

from PyQt6.QtCore       import QTimer, QPointF, QPoint, QPropertyAnimation
from PyQt6.QtGui        import QPainterPath, QColor

from dotsAnimation      import Node 
from dotsShared         import RotateKeys, paths, common, Ball

from dotsSideGig        import distance, getColorStr, getVuCtr
from dotsPathWidget     import PathWidget
from dotsTableModel     import TableWidgetSetUp, QC, QL, QH, SD
from dotsHelpDesk       import PathHelp2

ScaleRotate = ('<', '>', '+', '-')  ## sent from keyboard
ScaleUpKeys = ('>','\"','\'')
ScaleDnKeys = ('<',':',';')
SharedKeys =  ('C','E','D','N','P','R','S','T','W','X')  
  
SpinDrift = QColor('#73fcd6')
                      
pathKeys = {
    'C':    'Center Path',
    'D':    'Clears/Deletes Scene',
    'E':    'Edit Path Points', 
    'H':    'This Help Menu',
    'Menu2':    'PathMaker Help Menu 2',
    'Menus':    'Help Menus',
    'N':    'New Path and Close Path',
    'P':    'Path Chooser',
    'R':    'Reverse Path',
    'S':    'Save Path',
    'T':    'Test w/Mr.Ball',
    'W':    'Toggle WayPoints',
    'X':    'X, Q, Escape to Quit',
    'L':    '**Lasso Points**',
    'U':    ' **UnSelect Points**',   
    'del':  '**Delete a Point**',     
    'opt':  '**Add a Point**', 
    'Shift-D':  '**Deletes Selected Pts**',  
}

NS = 27  ## row height override
        
### --------------------------------------------------------     
class PathHelp:  
### --------------------------------------------------------
    def __init__(self, parent, canvas, off=0, switch=''):
        super().__init__()  
          
        self.helpButton = parent  ## canvas
        self.helpButton.pathFlag = True
          
        self.canvas = canvas
        self.switch = switch
               
        self.canvas.pathMaker.pathWorks.closeHelpMenu()
        self.canvas.pathMaker.pathWorks.closeWidget()    
                
        self.table = TableWidgetSetUp(65, 185, len(pathKeys)+6, 0, NS)
        self.table.itemClicked.connect(self.clicked)    
    
        width, height = 256, 654
        self.table.setFixedSize(width, height)
  
        self.table.setRow(0, 0, f'{" PathMaker Help Menu":<22}',QL,True, True, 2)
    
        row = 1
        for k, val in pathKeys.items():
            if row < 14:
                if k ==  'Menus':
                    self.table.setRow(row, 0, k,SD,True,True)
                    self.table.setRow(row, 1, "  " + val,SD,'',True)       
                elif k == "Menu2":
                    self.table.setRow(row, 0, k,QL,True,True)
                    self.table.setRow(row, 1, "  " + val,QL,'',True)
                         
                else:
                    self.table.setRow(row, 0, k, '', True,True)
                    self.table.setRow(row, 1, "  " + val, '', '',True)      
                row += 1
            else:
                if row == 14:
                    self.table.setRow(row, 0, f'{" These Keys Only Work when Editing ":<20}', QC,True, True, 2)  
                    self.table.setRow(row+1, 0, f'{" and Require a Mouse and Keyboard ":<12}', QC,True, True, 2) 
                    row = 16
                self.table.setRow(row, 0, k, QL,True,True)  ## highlight
                self.table.setRow(row, 1, "  " + val, QL,'','')                
                row += 1

        self.table.setRow(row,      0, f"{'Use Arrow Keys to Move Path':<12}",QC,True,True, 2)
        self.table.setRow(row + 1,  0, f'{"  Enter Key or Select From Above "}',QH,True,True, 2)
        self.table.setRow(row + 2,  0, f'{"Click Here to Close  ":<20}','',True, True, 2)
  
        x, y = getVuCtr(self.canvas)   
        if off != 0: x += off 
        
        self.table.move(int(x - (width /2)), int((y - (height /2))+15))  ## note
        self.table.show() 
              
    def clicked(self):
        if self.switch == '':
            try:
                help = self.table.item(self.table.currentRow(), 0).text().strip() 
                if help in SharedKeys:
                    self.canvas.pathMaker.pathKeys(help)    
                elif help == 'Menus': 
                    QTimer.singleShot(10, self.canvas.showbiz.helpMaker.menuHelp) 
                    self.canvas.pathMaker.pathMakerOff()
                 ## show help menus  
                elif help == 'Menu2':  ## menu2 in helpdesk
                    QTimer.singleShot(10, self.closeMenu) 
                    self.canvas.pathMaker.pathHelpMenu2 = PathHelp2(self.canvas) 
                    self.canvas.offMenuClick = self.canvas.pathMaker.pathHelpMenu2 
                self.table.close()
            except:
                None
        self.closeMenu()

    def closeMenu(self):
        self.helpButton.pathFlag = False 
        self.table.close()
        if self.switch != '':
            self.canvas.setKeys('N')
                                                                                          
### --------------------------------------------------------
class PathWorks:
### --------------------------------------------------------
    def __init__(self, parent):  
        super().__init__()
        
        self.pathMaker = parent
        self.canvas    = self.pathMaker.canvas
        self.scene     = self.canvas.scene
        self.sideCar   = self.canvas.sideCar
               
        self.widget = self.pathMaker.widget 
        
        self.pathHelp = None
        self.pathHelpFlag = False   
   
### -------------------------------------------------------- 
    def addWidget(self, str=''):  ## split code
        self.closeWidget()
        self.widget = PathWidget(self.pathMaker, self.sideCar, str)    
        p = common['widgetXY']
        p = self.canvas.mapToGlobal(QPoint(p[0], p[1]))       
        self.widget.save = QPointF(p.x(), p.y())                          
        self.widget.setGeometry(p.x(), p.y(), \
            int(self.widget.WidgetW), int(self.widget.WidgetH))
        if self.pathMaker.addingNewPath:
            self.pathMaker.edits.editBtn('ClosePath')
        if self.pathMaker.openPathFile:
            self.widget.label.setText(self.pathMaker.openPathFile)
        self.pathMaker.editingPts = False
        self.pathMaker.edits.deleteLasso()
        return self.widget
            
    def deleteDoodle(self, this):  ## remove doodle and path from pathChooser widget
        os.remove(this.file)
        self.pathMaker.removePath()  
        self.pathMaker.pathChooserOff()
        self.pathMaker.pathChooser()
 
    def openHelpMenu(self): ## triggered by help button
        self.pathMaker.pathChooserOff()
        self.pathHelp = PathHelp(self, self.canvas)
        self.canvas.offMenuClick = self.pathHelp
        
    def closeHelpMenu(self):    
        self.canvas.showbiz.helpButtons.closeMenus('path')
        if self.pathMaker.pathHelpMenu2:
            self.pathMaker.pathHelpMenu2.closeMenu()
            self.pathMaker.pathHelpMenu2 = None   
            self.canvas.offMenuClick = None
        if self.pathMaker.pathChooserSet:
            self.pathMaker.pathChooserOff()
        
    def closeWidget(self):
        if self.widget:
            self.widget.close()
        self.widget = None 
        
 ### --------------------------------------------------------    
    def scaleRotate(self, key, per=0, inc=0):  ## also used by pathWidget
        if len(self.pathMaker.pts) == 0: 
            return 
        p = self.pathMaker.path.sceneBoundingRect()
                                
        centerX = p.x() + p.width() /2
        centerY = p.y() + p.height() /2 
                
        ## for each pt compute distance from center
        for i in range(len(self.pathMaker.pts)):    
            dist = distance(self.pathMaker.pts[i].x(), centerX, self.pathMaker.pts[i].y(), centerY)
              
            if key == 'A':  ## it's from pathWidget, scale or rotate
                xdist, ydist = dist, dist      
                xdist = dist + (dist * per)              
                ydist = xdist
            else:  ## from keyboard
                inc, xdist, ydist = 0, dist, dist  ## initialize    
                ## scale up, scale down
                if key in ScaleUpKeys:  
                    dist = dist + ( dist * .01 )         
                elif key in ScaleDnKeys:  
                    dist = dist - ( dist * .01 )
                if key in RotateKeys: 
                    inc = RotateKeys[key]       
                ## more scale stuff
                if key in('<','>'):
                    xdist = dist                
                    ydist = dist  
                elif key in(':','\"'): ## scale X
                    xdist = dist              
                elif key in(';','\''):  ## scale Y
                    ydist = dist 
                     
            ## do the math 
            deltaX = self.pathMaker.pts[i].x() - centerX
            deltaY = self.pathMaker.pts[i].y() - centerY

            angle = math.degrees(math.atan2(deltaX, deltaY))
            angle = angle + math.ceil( angle / 360) * 360

            plotX = centerX + xdist * math.sin(math.radians(angle + inc))
            plotY = centerY + ydist * math.cos(math.radians(angle + inc))
           
            self.pathMaker.pts[i] = QPointF(plotX, plotY)
                    
        self.pathMaker.addPath()    
        self.pathMaker.pathWays.editingPtsSet() 
         
### --------------------------------------------------------  
    def deleteSelections(self):  ## selected with lasso
        if len(self.pathMaker.selections) > 0: 
            sel = sorted(self.pathMaker.selections, reverse=True)  
            try:
                for i in sel:   
                    self.pathMaker.pts.pop(i)  
                del sel   
            except:
                pass      
            self.pathMaker.selections = []
            self.pathMaker.edits.redrawPoints()

    def setPaintPath(self, bool=False):  ## used for animation and newPath
        path = QPainterPath()       
        for pt in self.pathMaker.pts:  ## pts on the screen 
            if path.elementCount() == 0:  ## first point always moveto
                path.moveTo(QPointF(pt))
            path.lineTo(QPointF(pt)) 
        if bool: path.closeSubpath()
        return path
                          
### ---------------------- pathTest ------------------------
    def pathTest(self):
        if len(self.pathMaker.pts) > 0 and self.pathMaker.path:
            if not self.pathMaker.pathTestSet:
                self.ball = Ball(paths['imagePath'] + 'ball.png', self.canvas)
                self.node = Node(self.ball)
                self.ball.setZValue(self.findTop()+10)
       
                self.pathTestNode = QPropertyAnimation(self.node, b'pos') 
                self.pathTestNode.setDuration(self.pathMaker.seconds * 1000)

                path = self.setPaintPath(True)  ## close subpath, uses    
                b = self.ball.boundingRect() 
                pt = QPointF(b.width()/2, b.height()/2)
           
                self.pathTestNode.setStartValue(path.pointAtPercent(0.0)-pt)
                for i in range(1, 99):   
                    self.pathTestNode.setKeyValueAt(
                        i/100.0, 
                        path.pointAtPercent(i/100.0)-pt
                        )
                self.pathTestNode.setEndValue(path.pointAtPercent(1.0)-pt) 
                self.pathTestNode.setLoopCount(-1) 
                del path
                self.startPathTest()
            else:
                self.stopPathTest()

    def startPathTest(self):
        self.scene.addItem(self.ball)
        self.pathTestNode.start()
        self.pathMaker.pathTestSet = True

    def stopPathTest(self): 
        if self.pathMaker.pathTestSet:  
            self.pathTestNode.stop()
            self.scene.removeItem(self.ball)
            self.ball = None
            self.pathTestNode = None
            self.pathMaker.pathTestSet = False
            if self.pathMaker.edits.ifpointItemsSet():
                self.pathMaker.edits.redrawPoints()
           
### --------------------------------------------------------
    def changePathColor(self):
        self.pathMaker.color = getColorStr()
        if self.pathMaker.addingNewPath:
            self.pathMaker.updateNewPath()
        else:
            self.pathMaker.addPath()

    def removePoly(self):
        if self.pathMaker.poly:
            self.scene.removeItem(self.pathMaker.poly)
        self.pathMaker.poly = None
           
    def turnGreen(self):
        self.canvas.btnPathMaker.setText('PathMaker')
        self.canvas.btnPathMaker.setStyleSheet(
            'background-color: rgba(115,252,214,125);\n'
            'border:  1px solid white; \n'
            'border-width: 1px; \n'
            'font-size: 13px;')      
        self.canvas.showWorks.disablePlay()
         
    def turnBlue(self):  ## editing
        self.canvas.btnPathMaker.setStyleSheet(
            'background-color: rgba(0,125,255,125);\n'
            'border:  1px solid white; \n'
            'border-width: 1px; \n'
            'font-size: 13px; \n'
            'color:  white;')
                                       
    def findTop(self):
        ## save
        #  self.setZValue(self.parent.scene.items()[0].zValue() + 1)    
        for itm in self.scene.items():
            return itm.zValue()
        return 0
                                                                                                                                  
### -------------------- dotsPathWorks ---------------------                                                                                                                                      



                                                           