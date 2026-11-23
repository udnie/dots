
from PyQt6.QtWidgets    import QAbstractItemView

from dotsSideGig        import *
from dotsTableModel     import TableWidgetSetUp, QL, QC, QH

from dotsBkgWidget      import BkgWidget
from dotsPathWidget     import PathWidget
from dotsPixWidget      import PixWidget
from dotsShadowWidget   import ShadowWidget
from dotsBkgScrollWidget    import ScrollWidget

from dotsHelpButtons    import CanvasHelp, StoryHelp
from dotsHelpMenus      import DemoHelp, ScreenHelp
from dotsHelpMonkey     import BkgHelp, PixHelp, ShadowHelp
from dotsHelpDesk       import StoryHelp2, PathHelp2

from dotsBkgMatte       import MatteHelp
from dotsFrameAndFlats  import FlatHelp
from dotsPathWorks      import PathHelp
from dotsPixWorks       import AnimationHelp

switchKeys = {  
    'buttons':  'Canvas, StoryBoard and PathMaker',     ## helpButtons and pathWorks
    'widgets':  'Widgets for Pixitems, Backgrounds...', ## helpMaker
    'demos':    'Demos, Screens and Animation Help',    ## helpMenus and pixWorks    
    'sprites':  'Sprites, Backgrounds and Shadows',     ## helpMonkey
    'flats':     'Frame, Flats and Matte Help',          ## in flat and frames and bkgMatte   
    'story':    'Sprite and StoryBoard Menus',  
    'path':     'PathMaker Widget and Menus',
    'back':     'Scrolling Background Settings',
}

SpinDrift = QColor('#73fcd6')

### -------------------- dotsHelpMaker --------------------- 
''' Home for the help menus - uses switch, either '' or 'on' '''
### --------------------------------------------------------
    ## see shared for most of the subclasses
    ## Animation Menu in pixWork
    ## Canvas and StoryBoard Menus in helpButtons
    ## Demos, Screens Menus in helpMenus 
    ## Frames and Flats Menu in frames and flats
    ## Matte Menu in bkgMatte    
    ## PathMaker Menu in pathWorks
    ## StoryHelp2 and PathHelpMenu2 in helpDesk  
    ## Sprites, Background and Shadow Menus in helpMonkey
    ## Widgets for Pixitems, Backgrounds., in helpMaker 
### --------------------------------------------------------     
class HelpMaker:  ## the help menus
### --------------------------------------------------------
    def __init__(self, parent):
        super().__init__()
 
        self.canvas = parent
   
    def menuHelp(self):
        self.canvas.sideCar.clearWidgets()
        self.canvas.bkgMaker.setBkgColor(SpinDrift) 
         
        if self.canvas.keysPanel.pathKeysSet: self.canvas.keysPanel.setStoryKeys()
        
        self.switchHelp = MainMenu(self.canvas)  ## throwaway - needs to instantiated
        self.canvas.openPlayFile = 'menu'  ## blocks helpbutton and 'H' and 'M' keys
         
### --------------------------------------------------------     
class  MainMenu:
### --------------------------------------------------------
    def __init__(self, canvas):
        super().__init__()  
   
        self.canvas = canvas  
        self.scene = self.canvas.scene
        self.sideCar = self.canvas.sideCar
        
        self.table = TableWidgetSetUp(0, 260, len(switchKeys)+3)
        self.table.setColumnHidden(0, True) 
        
        self.table.itemClicked.connect(self.clicked)      
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers) 
                                     
        self.table.setRow(0, 0, f'{"Help Menus":<60}',QL,True,True,2)  ## :<17 in qt5 <<---
        
        row = 1; self.lst = []
        for k, val in switchKeys.items():
            self.lst.append(k)
            self.table.setRow(row, 0,  f'{val:<59}','', True, True, 2)
            row += 1
   
        self.table.setRow(row, 0,f'{"Select From Above":<57}',QL,True,True, 2)   ## :<23 in qt5 <<---
        self.table.setRow(row + 1, 0,f'{"Click Here to Close":<20}','',True,True, 2)    ## :<23 in qt5 <<---
          
        self.table.setFixedSize(267, 336)
        
        x, y = getVuCtr(self.canvas)      
        if self.canvas.dots.Vertical:
            y = y - 60          
      
        self.table.move(x-135, y-210)                
        self.table.show() 
    
    def clicked(self):  
        p = self.table.currentRow() - 1  ## skip first row    
        if p in range(len(switchKeys)):  ## the reason for this is the keys are hidden   
            help = self.lst[p].strip()
            
            self.sideCar.clearWidgets()
            self.canvas.bkgMaker.setBkgColor(SpinDrift)  
            
            match help:            
                case 'buttons':
                    self.canvasHelp = CanvasHelp(self, self.canvas, -315, 'on')
                    self.storyHelp  = StoryHelp(self, self.canvas, 0, 'on')
                    self.pathHelp   = PathHelp(self, self.canvas, 315, 'on')
                    
                case 'widgets': 
                    bkg    = BkgWidget(self.canvas, None, 'on')
                    pix    = PixWidget(self.canvas, 'on')
                    path   = PathWidget(self.canvas, None, 'on')
                    shadow = ShadowWidget(self.canvas, None, 'on')
           
                case 'demos':  
                    self.demoHelp   = DemoHelp(self.canvas, -325, 'on')
                    self.screenHelp = ScreenHelp(self.canvas, 0, 'on')
                    self.animeHelp  = AnimationHelp(self.canvas, QPoint(), 'on', 225)
           
                case 'sprites': 
                    self.bkgHelp    = BkgHelp(self.canvas,0, 'on')
                    self.shadowHelp = ShadowHelp(self.canvas, 350, 'on')
                    self.pixHelp    = PixHelp(self.canvas, -350, 'on')  
                    
                case 'flats':  
                    self.flatHelp   = FlatHelp(self, self.canvas, -350, 'flat', 'on')
                    self.matteHelp = MatteHelp(self.canvas, None, 0, 'on')
                    self.frameHelp = FlatHelp(self, self.canvas, 350, 'frame', 'on')
                    
                case 'story':  
                    self.pixHelp    = PixHelp(self.canvas, -320, 'all') 
                    self.storyHelp  = StoryHelp(self, self.canvas, 0, 'on') 
                    self.storyHelp2 = StoryHelp2(self.canvas, 335, 'on')
                  
                case 'path':
                    self.pathWidget = PathWidget(self.canvas, '', 'all')
                    self.pathHelp   = PathHelp(self, self.canvas, 30, 'all')   
                    self.pathHelpMenu2  = PathHelp2(self.canvas, 365, 'all') 
                    self.canvas.keysPanel.setPathKeys()
                                
                case 'back':
                    bkg  = BkgWidget(self.canvas, 0, 'new')  ## only used here
                    self.bkgHelp = BkgHelp(self.canvas, 0, 'on')
                    self.wid = ScrollWidget(self.canvas, 0, 'new') 
                                            
                case 'bkg':   
                    bkg = BkgWidget(self.canvas, 0, 'all')
                    self.bkgHelp = BkgHelp(self.canvas, 250, 'all')
                
                case 'shadow':   
                    shadow = ShadowWidget(self.canvas, 0, 'all')
                    self.shadowHelp = ShadowHelp(self.canvas, 200, 'all')
                        
                case 'pix':  
                    self.pixWidget = PixWidget(self.canvas, 'all')
                    self.pixHelp   = PixHelp(self.canvas, 215, 'all')  
                
                case _:
                    return            
        else:
            self.closeMenu()
            
    def closeMenu(self):  
        self.table.close() 
        self.canvas.clear()
        self.canvas.openPlayFile == ''
  
### -------------------- dotsHelpMaker --------------------- 



