
from functools          import partial

from PyQt6.QtCore       import QTimer
from PyQt6.QtGui        import QGuiApplication
from PyQt6.QtWidgets    import QAbstractItemView

from dotsSideGig        import MsgBox, getVuCtr, getCtr
from dotsScreens        import MaxWidth, MaxScreens, screens
from dotsTableModel     import TableWidgetSetUp, QL

from dotsSnakes         import Snakes
from dotsBatsAndHats    import Bats, Hats

demoKeys = {  
    'bats':   'Original BatWings',
    'left':   'Right to Left Scrolling',  ## scrolls in that direction
    'right':  'Left to Right Scrolling',  
    'snakes': 'Snakes Scrolling Background',    
}

# MaxWidth = 1680  ##  position dock to screen bottom for max default display width
#                  ##  on my mac with dock on left side, not on bottom
# MaxScreens = ('1440','1102')  ## requires 1920X1280 display size

### ---------------------- dotsMenus ----------------------- 
''' classes: HelpMenus, DemoHelp, ScreenHelp '''
### --------------------------------------------------------
    ## Animation Menu in pixWorks
    ## Canvas and StoryBoard Menus in helpButtons
    ## Demos, Screens Menus in helpMenus 
    ## Frames and Flats Menu in frames and flats
    ## Matte Menu in bkgMatte    
    ## PathMaker Menu in pathWorks
    ## StoryHelp2 and PathHelpMenu2 in helpDesk   
    ## Sprites, Background and Shadow Menus in helpMonkey
    ## Widgets for Pixitems, Backgrounds., in helpMaker 
### --------------------------------------------------------    
class HelpMenus:  ## demos and screens - instantiated in showbiz - always up
### --------------------------------------------------------
    def __init__(self, parent):
        super().__init__()
 
        self.canvas = parent
        self.demoHelp = None
        self.screenHelp = None

        self.snakes = Snakes(self.canvas)
        self.bats   = Bats(self.canvas)
        self.hats   = Hats(self.canvas)

### --------------------------------------------------------
    def setMenu(self, key):
        if key == 'D':
            if not self.demoHelp:
                self.demoHelp = DemoHelp(self.canvas)
                self.canvas.offMenuClick = self.demoHelp
            else: 
                self.closeMenu()
              
        elif key == 'S':
            if not self.screenHelp:
                self.screenHelp = ScreenHelp(self.canvas)  ## in screens 
                self.canvas.offMenuClick = self.screenHelp
            else:
                self.closeMenu()
                            
    def closeMenu(self):   
        if self.demoHelp:     
            self.demoHelp.closeMenu()
            self.demoHelp = None
         
        elif self.screenHelp:
            self.screenHelp.closeMenu()
            self.screenHelp = None  
                   
        self.canvas.offMenuClick = None
            
    def runDemos(self):
        if self.canvas.openPlayFile == 'snakes' and self.snakes.what != '':
            self.snakes.rerun(self.snakes.what)  
            
        elif self.canvas.openPlayFile == 'hats' and self.hats.direction != '':
            self.hats.rerunAbstract(self.hats.direction)
              
        elif self.canvas.openPlayFile == 'bats':
            self.bats.rerun()
            
        QTimer.singleShot(10, self.closeMenu)  
             
    def run(self, key):  ## from demos menu      
        if key == 'snakes':
            self.canvas.bkgMaker.newTracker.clear()
            self.runSnakes('vertical') if self.canvas.dots.Vertical else \
                self.runSnakes('left')   
                    
        elif key == 'bats':
            if not self.bats.makeBats():
                self.closeMenu() 
           
        elif key in ('left', 'right'):  ## hats and bats
            if self.canvas.dots.Vertical:     
                MsgBox('Not Implemented for Vertical Format')
                return   
            self.canvas.bkgMaker.newTracker.clear()  
              
            self.hats.makeHatsDemo('left') if key == 'left' else \
                self.hats.makeHatsDemo('right') ## left to right - direction of travel    
             
    def runSnakes(self, what): 
        if what == 'snakes': 
            self.snakes.delSnakes()  
             
        if what != '': 
            self.snakes.makeSnakes(what)
            
        elif self.openPlayFile != 'snakes' and len(self.scene.items()) > 0:
            MsgBox('The Screen Needs to be Cleared to Run Snakes', 6, getCtr(-225,-175))
            return    
         
### --------------------------------------------------------     
class DemoHelp:  
### --------------------------------------------------------
    def __init__(self, parent, off=0, switch=''):
        super().__init__()  
   
        self.canvas = parent
        self.switch = switch

        self.dots  = self.canvas.dots
        self.scene = self.canvas.scene

### --------------------------------------------------------   
        rows = len(demoKeys)
        if self.dots.Vertical: rows = len(demoKeys)-2

        self.table = TableWidgetSetUp(0, 215, rows+3)
        self.table.setColumnHidden(0, True) 
        
        self.table.itemClicked.connect(self.clicked)   
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers) 
        
        self.table.setRow(0, 0, f'{"Demos Menu":<60}',QL,True,True,2)  ## :<59 in qt5 <<---

        row = 1; self.demos = [] 
        for k, val in demoKeys.items():
            if self.dots.Vertical and k in ('left', 'right'):  ## wings follow pivots
                continue
            else:
                self.demos.append(k)
                self.table.setRow(row, 0, "  " + val,'',False,True, 2)
            row += 1
   
        self.table.setRow(row,      0,f'{"Select From Above":<47}',QL,True,True, 2)
        self.table.setRow(row + 1,  0,f'{"Click Here to Close Menu":<50}','',True,True, 2)
    
        x, y = getVuCtr(self.canvas)  
        if off != 0: x += off
            
        if self.dots.Vertical:
            self.table.setFixedSize(222, 156) 
        else:
            self.table.setFixedSize(222, 216)
        self.table.move(x-110, y-100)     
              
        self.table.show()

    def clicked(self):
        if self.switch == '':
            try:
                p = self.table.currentRow() - 1  ## position in list by key
                if p+1 <= len(self.demos): 
                    help = self.demos[p]
                    QTimer.singleShot(5, self.closeMenu)
                    QTimer.singleShot(10, partial(self.canvas.showbiz.helpMenus.run, help))
            except:
                None
        self.closeMenu()
        
    def closeMenu(self):
        QTimer.singleShot(10, self.canvas.showbiz.helpMenus.closeMenu) 
        self.table.close()
        if self.switch != '':
            self.canvas.setKeys('N')

### --------------------------------------------------------     
class ScreenHelp:  ## screens are from dotsScreens
### -------------------------------------------------------- 
    def __init__(self, parent, off=0, switch=''):
        super().__init__()  
   
        self.canvas = parent  
        self.switch = switch
       
  ### --------------------------------------------------------   
        self.table = TableWidgetSetUp(60, 95, 60, len(screens)+4)
        
        self.table.itemClicked.connect(self.clicked)  
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)  
        
        width, height = 222, 516
        self.table.setFixedSize(width, height)
        
        self.table.setRow(0, 0, f'{"Screen Formats":<14}',QL,True,True,3)
        
        row = 1
        for k , val in screens.items():
            if row == 8:
                self.table.setRow(row, 0,f'{"Verticals":<10}',QL,True,True, 3)
                row += 1
            self.table.setRow(row, 0, f'{k}'.rjust(7),'',True, True)
            self.table.setRow(row, 1,  f'{val[0]}'.rjust(13), '','', True)
            self.table.setRow(row, 2,  f'{val[1]}','',True, True)
            row += 1
      
        self.table.setRow(row, 0,f'{"Select From Above":<18}',QL,True,True, 3)
        self.table.setRow(row + 1, 0,f'{"Click Here to Close Menu":<22}','',True,True, 3)

        x, y = getVuCtr(self.canvas)  
        if off != 0: x += off
        
        self.table.move(int(x - (width/2)), int(y - (height/2)))
        self.table.show()
    
    def clicked(self):
        if self.switch == '':
            try:
                help = self.table.item(self.table.currentRow(), 0).text().strip()
                if help in screens: 
                    QTimer.singleShot(25, partial(self.displayChk, self.switchKey(help)))
            except:
                None
        self.closeMenu()     
 
    def closeMenu(self):
        QTimer.singleShot(10, self.canvas.showbiz.helpMenus.closeMenu) 
        self.table.close()
        if self.switch != '':
            self.canvas.setKeys('N')
      
    def switchKey(self, key):           
        if self.displayChk(key):
            self.canvas.clear()   
            self.canvas.dots.switch(key) 
        else:
            return
    
    def displayChk(self, key):  ## switch screen format
        p = QGuiApplication.primaryScreen().availableGeometry()
        if key in MaxScreens and p.width() < MaxWidth:  ## current screen width < 1680
            self.exceedsMsg() 
            return False
        else:
            return True            
        
    def exceedsMsg(self):  ## in storyBoard on start       
        MsgBox('Format Exceeds Current Display Size',5, getCtr(-200,-150)) 
      
### ---------------------- dotsMenus -----------------------              


                
