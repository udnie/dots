
import os
import os.path
import random
import subprocess
import time

from pathlib import Path

from PyQt6.QtCore       import QAbstractAnimation, QPoint, QSize, \
                                QRect, QPointF
from PyQt6.QtWidgets    import QFileDialog, QGraphicsPixmapItem
                                                    
from dotsShared         import common, paths
from dotsSideGig        import MsgBox
from dotsMapMaker       import MapMaker
from dotsBkgItem        import BkgItem

### --------------------- dotsSideCar2 ---------------------
''' no class: snapShot,dumptrackers, addBkgLabels, setMirroredBtnText,
    tagBkg and files from storyboard - no connection to pathMaker '''   
### --------------------------------------------------------
class SideCar2:
### --------------------------------------------------------
    def __init__(self, parent):
        super().__init__()
 
        self.canvas = parent
        self.scene  = self.canvas.scene
        self.mapper = MapMaker(self.canvas)
        
        self.qtstring = 'PyQt6'  ## updated by scripts to reflect framework

### --------------------------------------------------------      
    def snapShot(self, pathMaker):  ## screen capture
        if self.hasBackGrounds() > 0 or self.scene.items():
            self.unSelect()  ## turn off any select borders
            if not self.canvas.pathMakerOn:
                if self.mapper.isMapSet():
                    self.mapper.removeMap()
                    
            if self.canvas.openPlayFile == '':
                snap = 'dots_' + self.snapTag() + '.jpg'
            else:
                snap = os.path.basename(self.canvas.openPlayFile)
                snap = snap[:-5] + '.jpg'
                
            if snap[:4] != 'dots':  ## always ask unless                      
                Q = QFileDialog()
                Q.Option.DontUseNativeDialog
                Q.setDirectory(paths['snapShot'])
                f = Q.getSaveFileName(self.canvas, paths['snapShot'],
                    paths['snapShot'] + snap)
                Q.accept()
                
                if not f[0]:
                    return
                elif not f[0].lower().endswith('.jpg'):
                    MsgBox("Wrong file extention - use '.jpg'", 5)
                    return
                snap = os.path.basename(f[0])
                
            pix = self.canvas.view.grab(QRect(QPoint(0,0), QSize()))
            pix.save(paths['snapShot'] + snap, format='jpg',
                quality=100)        
            MsgBox('Saved as ' + snap, 3)
                           
    def snapTag(self):
        return str(random.randrange(1000,9999)) + chr(random.randrange(65,90))
                         
### --------------------------------------------------------
    def gotFlats(self):
        for itm in self.scene.items():  ## used in showbiz
            if itm.type == 'flat':
                return True
        return False
    
    def hasBackGrounds(self): 
        return sum(pix.type == 'bkg' for pix in self.scene.items())
                   
    def bkgStuff(self):
        if self.gotFlats() or len(self.canvas.bkgMaker.newTracker) > 0:
            self.sendPixKeys('B')
        elif self.hasBackGrounds() == 0:
            self.canvas.bkgMaker.openBkgFiles()
                    
    def mirrorBkg(self, switch):  ## either 1 mirrored default or -1, flip it and mirrored
        if self.hasBackGrounds() and self.canvas.openPlayFile == '':  ## only a background
            bkgtmp = None
            for bkg in self.scene.items():  
                if bkg.type == 'bkg':
                    bkgtmp = bkg
                    break  
            if bkgtmp == None: 
                return   
            bkg.setMirrored(bkg.flopped, switch)      
            x = int(common['ViewW']/2- bkg.width)  ## starts off screen - left
            bkg.setPos(x , 0)   
     
            akg = BkgItem(bkgtmp.fileName, self.canvas, common['bkgZ'], bkgtmp.imgFile)
            if akg == None:  
                return      
             
            self.scene.addItem(akg)      
            akg.setPos(int(common['ViewW']/2), 0)  ## start center screen  
            if switch < 2:         
                akg.setMirrored(True, switch) if not bkg.flopped else akg.setMirrored(False, switch) 
            else:
                akg.setMirrored(False, switch) 
        self.delDupes()
      
    def addWrptoScene(self, fileName):  ## dnd for wrp files from backgrounds
        self.canvas.bkgMaker.addBkg(fileName)
                    
    def delDupes(self):  ## otherwise they can build up
        if self.hasBackGrounds() >= 3:
            i = 0
            for bkg in self.canvas.scene.items():  
                if bkg.type == 'bkg':
                    i += 1 
                    if i >= 3:
                        self.canvas.scene.removeItem(bkg)
                                
    def typedesc(self):  ## run it directly from dots when switching from pyqt to pyside or back
        if len(self.canvas.scene.items()) == 0:    
            str = './plays-type-desc.sh' if self.qtstring == 'PySide6' else \
                './plays-desc-type.sh'
            try:  
                subprocess.run(["sh", str])             
            except:
                MsgBox("./plays failed")
                return
            MsgBox("./plays updating...")
            
    def aye(self):   
        path = Path.cwd()
        fileName = '' 
        if self.canvas.videoPlayer:
            fileName = self.canvas.videoPlayer.fileName 
        else:
            for bkg in self.scene.items():  
                if bkg.type == 'bkg':
                    fileName = bkg.fileName
                    break
        if fileName == '':   
            path = f'/{path.parent.name}/{path.name}'  ## cwd()
        else:    
            path = paths['bkgPath'] + fileName  ## dots only looks in /backgrounds or /demo
            
        MsgBox(f'{self.qtstring}\n{path}')
  
  ### --------------------------------------------------------  
    def scrollingUpdates(self, bkg):  ## replace the current background with 
        fileName   = bkg.fileName       ## updated version
        direction = bkg.direction   
        factor    = bkg.factor

        bkg.bkgScrollWrks.closeScrollWidget() 
        if self.canvas.control == 'resume' or self.canvas.animationRunning: 
            self.canvas.showbiz.keysInPlay('S')  ## stop whatever is running
            time.sleep(.05)     
            
        self.canvas.bkgMaker.deleteBkg(bkg)       
        self.setBackGround(fileName, direction, factor)  
                  
    def setBackGround(self, fileName, direction, factor):  ## from bats and hats
        self.scroller = BkgItem(fileName, self.canvas)
        if self.scroller.type == None: 
            return None
        
        self.scroller.direction = direction  
        self.scroller.factor = factor    
        
        self.scroller.tag = 'scroller'
        self.scroller.mirroring = False   
       
        self.canvas.bkgMaker.bkgTrackers.addTracker(self.scroller)  
        self.scroller.bkgWorks.setDirection(self.scroller.direction)
        self.scroller.anime = self.scroller.setScrollerPath(self.scroller, 'first')  
        
        if self.scroller.direction == 'right':
            self.scroller.setPos(QPointF(self.scroller.runWay, 0))  ## offset to right 
           
        self.scroller.addedScroller = False   
        self.scroller.setFlag(QGraphicsPixmapItem.GraphicsItemFlag.ItemSendsScenePositionChanges, True)  
                   
        self.scene.addItem(self.scroller)    
                 
### --------------------------------------------------------
    def sendPixKeys(self, key):
        if self.canvas.bkgMaker.trackerWidget != None and \
            key in ('up', 'down'):  ## to trackers
                self.canvas.bkgMaker.trackerWidget.setPixKeys(key) 
                return
            
        elif self.canvas.bkgMaker.widget != None and key in ('up', 'down','right','left'):
            self.canvas.bkgMaker.widget.setKeys(key)  ## to bkgWidget
            return
        ## update pixitems and bkgItems thru setPixKeys
        for itm in self.scene.items():  ## used with lasso to move selections
            if itm.type == 'pt' or itm.type == 'pix' and \
                itm.part not in ('pivot','left','right'):  
                itm.setPixKeys(key)
                
            elif itm.type in ('bkg', 'frame', 'flat', 'shadow'):   
                itm.setPixKeys(key)  
                
        if self.mapper.isMapSet(): 
            self.mapper.updateMap()

    def selectAll(self):
        if len(self.scene.items()) == 0:  ## if 'A' 
            self.canvas.bkgMaker.openBkgFiles() 
            return
        for pix in self.scene.items():
            if pix.type in ('pix', 'shadow'):
                pix.setSelected(True)
                pix.isHidden = False
            elif pix.zValue() <= common['pathZ']:
                break
                 
    def deleteSelected(self):  ## self.pathMakerOn equals false   
        if len(self.scene.items()) == 0:
            self.canvas.setKeys('D')
        else:
            self.mapper.clearMap()
            self.mapper.clearTagGroup()
            k = 0
            for pix in self.scene.selectedItems():      
                if pix.type == 'pix':  ## could be something else
                    if pix.anime != None and \
                        pix.anime.state() == QAbstractAnimation.State.Running:
                        pix.anime.stop()  
                    pix.setSelected(False)
                    pix.deletePix()  ## deletes shadow as well 
                    del pix
                    k += 1
            if k > 0: self.canvas.showWorks.enablePlay()  ## stop it - otherwise it's hung
  
    def unSelect(self):
        for pix in self.scene.selectedItems():  
            if pix.type == 'pix':       
                pix.setSelected(False) 
            
    def unlockAll(self):
        for itm in self.scene.items():  
            if itm.type == 'pix':
                itm.unlockSprite()            
            elif itm.type == 'bkg':
                self.canvas.bkgMaker.unlockBkg(itm)
        
    def flopSelected(self):    
        if not self.canvas.pathMakerOn:
            if len(self.scene.selectedItems()) > 0:
                for pix in self.scene.items():
                    if pix.type == 'pix':
                        if pix.isSelected() or pix.isHidden:
                            pix.setMirrored(False) if pix.flopped else pix.setMirrored(True)   
                    elif pix.zValue() <= common['pathZ']:
                        break
            else:
                self.canvas.setKeys('F')

### --------------------- dotsSideCar2 ---------------------


