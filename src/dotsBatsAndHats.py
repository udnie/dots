
import os
import random
import sys

import asyncio
import time

from PyQt6.QtCore       import QTimer
from PyQt6.QtWidgets    import QGraphicsPixmapItem

from dotsAnimation      import Animation

from dotsSidePath       import pathLoader, pathAnimator
from dotsShared         import paths, common
from dotsSideGig        import *
from dotsBkgMaker       import BkgItem
from dotsPixItem        import PixItem
from dotsShowWorks      import ShowWorks
from dotsWings          import Wings

backGrounds = {  ## scaled up as needed - 1280.jpg and bats_vert in demo directory
     'SQH':  'montreaux.jpg', 
     '960':  'montreaux.jpg',               
    '1080':  'montreaux.jpg', 
    '1280':  'montreaux-1280.jpg',
    '108O':  'montreaux.jpg',      
    '1215':  'montreaux.jpg',  
    '1440':  'montreaux-1280.jpg',

     'SQV':  'bats_800.jpg',   ## 1X1
     '800':  'bats_800.jpg',   ## 3X4
     '900':  'bats_900.jpg',   ## 2X3
    '960V':  'bats_1066.jpg',
    '1024':  'bats_1066.jpg', 
    '1102':  'bats_1066.jpg',
}

### -------------------- dotsBatsAndHats -------------------
class Bats:    ## backGrounds only used here 
### --------------------------------------------------------
    def __init__(self, parent):
        super().__init__()
 
        self.canvas = parent
        self.scene  = self.canvas.scene
        self.mapper = self.canvas.mapper  
                                         
        self.animation = Animation(self.canvas)
        self.showWorks = ShowWorks(self.canvas)
                                                   
### --------------------------------------------------------
    def makeBats(self):  ## makes aliens and bats                             
        self.canvas.openPlayFile = 'bats'
        
        bkg = BkgItem(backGrounds[common['Screen']], self.canvas)     
        if not bkg.type:
            self.canvas.openPlayFile = ''
            MsgBox('Error on makeBats')
            return

        bkg.setFlag(QGraphicsPixmapItem.GraphicsItemFlag.ItemIsMovable, False)
        self.scene.addItem(bkg)
        
        self.batWings()       
        self.greys()
        self.run()
        self.showWorks.disablePlay()
                      
### --------------------------------------------------------
    def batWings(self):  ## these go to screen and wait to be run
        k = 0   
        bats = 3 
        apaths = getPathList()   ## from sideGig
        if apaths == []:
            MsgBox('getPathList: No Paths Found!', 5)
            QTimer.singleShot(200, self.canvas.clear)    
            return 
        while k < bats:      
            x = random.randrange(200, common['ViewW']-300)
            y = random.randrange(200, common['ViewH']-300) 
            path = getPath(apaths)                               
            Wings(self.canvas, x, y, path)   
            k += 1       
     
    def runBat(self, pix, n, t):  ## run by run
        if pix.part == 'pivot':   ## adds path to follow
            sync = random.randint(11,16) * 1000  ## sets duration 
            waypts = pathLoader(pix.tag)  ## get the path        
            pix.anime = pathAnimator(pix, sync, waypts)  ## sets a path to follow     
            QTimer.singleShot(100 + (n * t), pix.anime.start)  
            
        elif pix.part in ('left','right'): 
            pix.anime = self.animation.setAnimation(pix.tag, pix)  ## Flapper in Wings   
            QTimer.singleShot(100 + (n * t), pix.anime.start)
                   
### --------------------------------------------------------                 
    def greys(self):  ## these go to screen and wait to be run   
        if not os.path.exists(paths['spritePath'] + 'alien.png'):
            return
        greys = 23  
        pathStr = paths['spritePath'] + 'alien.png'     
        for i in range(greys):
            pix = self.oneGrey(pathStr)
            self.scene.addItem(pix)
            
    def oneGrey(self, pathStr):
        pix = PixItem(pathStr, self.canvas.pixCount, 0, 0, self.canvas)       
        pix.x = random.randrange(200, common['ViewW']-300)
        pix.y = random.randrange(200, common['ViewH']-300)
        pix.setPos(pix.x, pix.y)     
        pix.setScale(.65)   
        
        match common['Screen']: 
            case '900':
                pix.tag = 'demo-' + '900' + '.path' 
            case 'SQV':
                pix.tag = 'demo-' + '800' + '.path' 
            case '960V':
                pix.tag = 'demo-' + '1080' + '.path'  
            case _:
                pix.tag = 'demo-' + common['Screen'] + '.path'  ## in the demo directory                   
        return pix
                                       
    def runGrey(self, pix, k, scale):
        pix.setOriginPt()
        pix.scale = scale * (67-(k*3))/100.0  ## 3 * 22 screen items 
        pix.setScale(pix.scale)  
        pix.part = ''  ## follows a demo path
        pix.anime = self.animation.setAnimation(pix.tag, pix) 
        QTimer.singleShot(100 + (k * 60), pix.anime.start)
            
### --------------------------------------------------------        
    def run(self):  
        k , n = 0, 0 
        scale = .65 
        for pix in self.scene.items():
            if pix.type =='pix': 
                if 'alien' in pix.fileName:
                    self.runGrey(pix, k,  scale)
                    k += 1  
                            
                elif pix.part in pix.part in ('pivot','left','right'):
                    t = (random.randint(13, 18) * 2) - 1  ## 25 to 35.ms            
                    self.runBat(pix, n, t)
                    n +=1 
                     
    def rerun(self):  ## no reason to delete     
        clearPaths(self)
        self.run()
        self.showWorks.disablePlay()
                                      
### --------------------------------------------------------
class Hats:  ## hats and clothesline
### --------------------------------------------------------
    def __init__(self, parent):
        super().__init__()
 
        self.canvas = parent    
        self.scene  = self.canvas.scene
        self.mapper = self.canvas.mapper
                                             
        self.animation = Animation(self.canvas)
        self.showWorks = ShowWorks(self.canvas)
   
        self.hats = 5
        self.shadows = False
        self.direction = ''
        
        self.viewW, self.viewH = common['ViewW'],common['ViewH']      
        self.scroller = None
            
### --------------------------------------------------------      
    def makeHatsDemo(self, direction):  ## run scrolling background  
        if 'cv2' not in sys.modules:
            MsgBox('No Shadows - OpenCV not Imported', 5)
            return
        self.canvas.openPlayFile = 'hats'      
                                        
        if not self.setBackGround('shadows-wrp.jpg', direction):
            return 
            
        self.setHats()    
        if self.shadows:   
            MsgBox('Adding Shadows,  please wait...', int(1 + (self.hats * .25)))
            self.addShadows()
   
        QTimer.singleShot(200, self.scroller.anime.start)  
        self.run()  
        self.showWorks.disablePlay()

### --------------------------------------------------------            
    def setBackGround(self, fileName, direction):
        self.scroller = BkgItem(fileName, self.canvas)
        if not self.scroller.type: 
            return None
    
        self.scroller.direction = direction  
        self.scroller.path = paths['demo']  
        self.scroller.tag = 'scroller'  
         
        self.scroller.mirroring = False  
        self.scroller.factor = 1.33  
        
        if common['Screen'] == 'SQH':
            self.scroller.factor = 1.75
            
        elif common['Screen'] in ('1280','108O','1215', '1440'):
            self.scroller.factor = .90
                     
        # elif common['Screen'] in ('1280','108O'):
        #     self.scroller.factor = 1.15
        
        self.canvas.bkgMaker.bkgTrackers.addTracker(self.scroller)  
        self.scroller.bkgWorks.setDirection(self.scroller.direction)
        self.scroller.anime = self.scroller.setScrollerPath(self.scroller, 'first')  
    
        if self.direction == 'right':
            self.scroller.setPos(QPointF(self.scroller.runWay, 0))  ## offset to right    
  
        self.scroller.addedScroller = False   
        self.scroller.setFlag(QGraphicsPixmapItem.GraphicsItemFlag.ItemSendsScenePositionChanges, True)        
        
        self.scene.addItem(self.scroller) 
        return True 
  
    def setHats(self): 
        apaths = getPathList()  ## from sideGig  
        if apaths == []:
            MsgBox('getPathList: No Paths Found!', 5)
            QTimer.singleShot(200, self.canvas.clear)     
            return 
        
        for i in range(self.hats):  
            path = getPath(apaths)                                           
            self.makeHats(path)
  
    def makeHats(self, path):      
        if not os.path.exists(paths['spritePath'] + 'doral.png'):
            return   
        pathStr = paths['spritePath'] + 'doral.png'
        pix = PixItem(pathStr, self.canvas.pixCount, 0, 0, self.canvas)        
        pix.x = random.randrange(200, common['ViewW']-300)
        pix.y = random.randrange(200, common['ViewH']-300)
        pix.setPos(pix.x, pix.y)  
        pix.setScale(1.05)   
        pix.tag = path   
         
        if pix.shadowMaker.isActive and pix.shadowMaker.isOpenCV:
            self.shadows = True
            pix.setOpacity(0.001) 
        self.scene.addItem(pix)
           
### --------------------------------------------------------         
    def addShadows(self):  ## add shadows after adding pixitems     
        tasks = []        
        start = time.time()
        loop  = asyncio.new_event_loop() 
        for pix in self.scene.items():
            if pix.type == 'pix' and pix.shadowMaker.isActive:  
                tasks.append(loop.create_task(self.newShadow(pix)))     
        if len(tasks) > 0:
            loop.run_until_complete(asyncio.wait(tasks))
        loop.close()  
        str = f' Number of Shadows: {len(tasks)}   seconds: {time.time() - start:.2f}'
        self.canvas.dots.statusBar.showMessage(str, 10000)
                            
    async def newShadow(self, pix): 
        pix.addShadow()
        pix.shadowMaker.shadow.setPos(self.setXY(), self.setXY())
        pix.shadowMaker.shadow.setParentItem(pix)  
          
    def setXY(self):  ## randomize x, y values
        return random.randint(-7,7)*5
           
 ## --------------------------------------------------------         
    def run(self): 
        k = 0  
        for pix in self.scene.items():
            if pix.type =='pix' and 'doral' in pix.fileName:
                sync   = random.randint(11,16) * 1000  ## duration   
                waypts = pathLoader(pix.tag)
                pix.anime = pathAnimator(pix, sync, waypts)  ## set path animation 
                QTimer.singleShot(100 + (k * 60), pix.anime.start)
                k += 1
                                                     
    def rerunAbstract(self, direction):       
        clearPaths(self)
        self.delHats() 
        self.canvas.bkgMaker.bkgTrackers.delTracker(self.scroller) 
        self.makeHatsDemo(direction) 
      
    def delHats(self):
        if len(self.scene.items()) > 0:
            for pix in self.scene.items():      
                if pix.type == 'pix' and 'doral' in pix.fileName:
                    self.scene.removeItem(pix)
                    del pix
                    
                elif pix.type == 'bkg':
                    self.scene.removeItem(pix)
                    del pix
                    
### -------------------------------------------------------- 
def clearPaths(self):  
    self.mapper.clearTagGroup()
    self.mapper.clearPaths()    
  
def getPath(apaths):
    plist  = ['twigs.path', 'demo-', 'black-forest']  ## reject these paths
    random.shuffle(apaths) 
    for p in apaths:                 
        if any(ele in p for ele in plist): 
            continue   
        return os.path.basename(p)

### -------------------- dotsBatsAndHats -------------------



