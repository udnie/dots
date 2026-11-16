
import os 

from PyQt6.QtCore       import QAbstractAnimation
from PyQt6.QtWidgets    import QGraphicsPolygonItem, QGraphicsPixmapItem

from dotsSideGig        import *
from dotsShowFiles      import ShowFiles
from dotsShowWorks      import ShowWorks
from dotsShared         import ControlKeys
from dotsAnimation      import Animation
from dotsTableModel     import Types

Demos = ('snakes', 'bats', 'hats')

### ---------------------- dotsShowTime --------------------
''' ShowTime: functions to run .play animations, pause, stop,
    and save them to a .play file.
    PythonQt5 can't run an animation and loop a video at the  
    same time. The video only runs once.'''           
### --------------------------------------------------------
class ShowTime:
### --------------------------------------------------------
    def __init__(self, parent):
        super().__init__()
 
        self.canvas = parent
        self.scene  = self.canvas.scene
        self.mapper = self.canvas.mapper

        self.showWorks = ShowWorks(self.canvas)
        self.showFiles = ShowFiles(self.canvas) 
        self.animation = Animation(self.canvas)
        
        self.pathMaker = self.canvas.pathMaker
   
### --------------------------------------------------------        
    def run(self):  ## runs whatever is in scene that can be animated 
        if self.canvas.control != '' or self.canvas.animationRunning:
            return  
        
        elif self.canvas.openPlayFile in Demos: 
            self.canvas.showbiz.showRunner.runThese()
            return

        for pix in self.scene.items():  ## test for non-scrollers
            if pix.type == 'bkg' and pix.tag == 'scroller':
                if not pix.isScrollable():
                    pix.bkgScrollWrks.clearBkgScrolling()
                    MsgBox('one or more backgrounds not scrollable, resave to clear')
                    return   

        self.mapper.clearMap()
        self.mapper.clearPathsandTags()  
        self.canvas.sideCar2.unSelect()
        self.canvas.sideCar.hideOutlines()
            
        if self.canvas.showbiz.tableView:
            self.canvas.showbiz.tableView.bye()    
                               
        if not self.canvas.pathList:  ## should already exist - moved from animations
            self.canvas.pathList = getPathList(True)  ## makes a list of available files
            if len(self.canvas.pathList) == 0:
                MsgBox('getPathList: No Paths Found!', 5)
                return 
                                             
        b, k, bkgflag = 0, 0, False  ## counts bats and pixitems  
        ## main loop - sets and runs animations by reading scene items
        for pix in self.scene.items(): 
            if pix.type in( 'point', 'poly') or \
                isinstance(pix, QGraphicsPolygonItem):
                    continue
           
            if pix.type in ('pix', 'bkg') and pix.tag != '':  
                ## if random, slice to length, display actual anime if paused 
                if 'Random' in pix.tag:
                    pix.tag = pix.tag[0:len('Random')]                  
                ## set the animation using the tag
                if pix.type == 'pix':
                    pix.anime = self.animation.setAnimation(          
                        pix.tag, 
                        pix) 
                    self.canvas.animationRunning = True
         
                elif pix.type == 'bkg':
                    if pix.tag == 'scroller':  ## <- determines if it scrolls  
                        if self.canvas.videoPlayer:
                            continue 
                          
                        ## --- only place setScrollPath is used - the demos have their own --- ## 
                        pix.anime = pix.setScrollerPath(pix, 'first')  ## set in bkgItem   
                        if pix.anime:
                            pix.setFlag(QGraphicsPixmapItem.GraphicsItemFlag. \
                                ItemSendsScenePositionChanges, True)
                        else:
                            return
                        
                    if pix.locked:
                        pix.setFlag(QGraphicsPixmapItem.GraphicsItemFlag. \
                            ItemIsMovable,False)   
                k += 1  ## k = number of pixitems - bats count as three
     
                if not pix.anime:  ## not animated
                    continue
                else:  ## staggering the start 
                    QTimer.singleShot(100 + (k * 35), pix.anime.start)  
                    
            elif pix.type == 'bkg' and pix.tag == '':  ## you hit the run button
                bkgflag = True
               
        if k > 0:
            self.showWorks.disablePlay()  ## sets pause/resume/stop
            file = os.path.basename(self.canvas.openPlayFile)
            
            if "play" in file:
                self.canvas.dots.statusBar.showMessage(f'{file} - Number of Pixitems: {k}')
            self.canvas.animationRunning = True
 
        if self.canvas.videoPlayer: 
            self.canvas.videoPlayer.playVideo()
            if k == 0: 
                self.showWorks.disablePlay()
                
        if bkgflag and k == 0: 
            MsgBox('background not scrollable')
            return 
                           
### -------------------------------------------------------                                 
    def pause(self):
        self.mapper.clearPathsandTags()  
        if self.canvas.control == 'resume':
           self.resume()
        else:          
            for pix in self.scene.items(): 
                if pix.type in( 'point', 'poly', 'flat', 'frame') or \
                    isinstance(pix, QGraphicsPolygonItem):
                        continue   
                         
                elif pix.type in ('pix', 'snake', 'bkg'):  
                    if pix.anime and pix.anime.state() == \
                        QAbstractAnimation.State.Running:  ## running
                            pix.anime.pause() 
                        
            self.showWorks.setPauseKey()
            if self.canvas.videoPlayer:
                self.canvas.videoPlayer.playVideo()  ## toggles pause and play
            
    def resume(self):   
        for pix in self.scene.items():  
            if pix.type in( 'point', 'poly', 'flat', 'frame') or \
                isinstance(pix, QGraphicsPolygonItem):
                    continue   
            
            elif pix.type in ('pix', 'snake', 'bkg'):
                if pix.anime and pix.anime.state() == \
                    QAbstractAnimation.State.Paused:
                        pix.anime.resume() 
                                      
        self.showWorks.setPauseKey()  
        if self.canvas.videoPlayer:  ## toggles pause and play
            self.canvas.videoPlayer.playVideo()
        
### --------------------------------------------------------
    def stop(self, action=''):  ## action used by clear               
        self.mapper.clearPathsandTags()     
        scrolling = []  ## used by tracker to remove the 'next' bkg 
   
        if self.canvas.videoPlayer: 
            self.canvas.videoPlayer.loopSet = False  ## handle both video and animation
            self.canvas.btnLoop.setText('Loop')
            self.canvas.videoPlayer.stopVideo()
            
        self.canvas.control = ''  ## 'pause/resume'
            
        for pix in self.scene.items():      
            if pix.type in( 'point', 'poly', 'flat', 'frame') or \
                isinstance(pix, QGraphicsPolygonItem):
                    continue                                   
     
            elif pix.type in ('pix', 'snake', 'bkg'):                   
                if pix.anime and pix.anime.state() != \
                    QAbstractAnimation.State.Stopped:       
                    pix.anime.stop()   
                                             
                    if pix.tag == 'scroller':  ## can be more than one
                        if self.canvas.videoPlayer:
                            continue      
                        pix.anime = None
                        scrolling.append(pix.tag)  
                                                      
                if pix.type == 'pix' and pix.opacity() < .2:  ## just in case  
                    if self.canvas.openPlayFile != 'hats':            
                        pix.setOpacity(1.0) 
                        pix.alpha2 = pix.opacity()  ## opacity can't be a varibale name   
                                                                                                    
                if pix.type in ('pix', 'snake'):
                    if pix.part in ('left','right'):  
                        continue  ## these stop when pivot stops                  
                    if action != 'clear':
                        if pix.type == 'pix':
                            pix.works.reprise()  ## moved         
                        elif pix.type == 'snake':
                            pix.reprise()
                      
        if len(scrolling) > 0:  ## used by tracker to remove the 'next' bkg 
            self.showWorks.cleanUpScrollers(self.canvas.scene)
            
        self.canvas.animationRunning = False
        self.showWorks.enablePlay() 
        self.canvas.btnPause.setText( 'Pause' )
        del scrolling  
                                
### --------------------------------------------------------
    def savePlay(self):  ## there's an animation running - needs to be stopped first
        if self.canvas.control in ControlKeys or self.canvas.animationRunning:
            return 
        
        if self.canvas.openPlayFile in Demos:
            self.showWorks.enablePlay()
            demo = self.canvas.openPlayFile 
            MsgBox("Can't Save " + demo + " as a Play File", 5)  ## seconds
            return   
                      
        if self.canvas.pathMakerOn:  ## using load in pathMaker
            self.pathMaker.pathWays.savePath()
            return     
                      
        if len(self.scene.items()) == 0:
            MsgBox("Nothing on Screen to Save", 5)
            return  
        
        self.reallySaveIt()
            
    def reallySaveIt(self):                                    
        dlist = self.updlist()                                                                      
        if dlist:                    
            try:
                self.showWorks.saveToPlays(dlist)
            except Exception:
                MsgBox('Error saving file...', 5)         
        del dlist
        if self.showFiles.errorOnShadows:
            MsgBox('Error on Saving Some Shadows...', 5)
                            
    def updlist(self):  ## saves to play file
        dlist = []
        for pix in self.scene.items():  ## bag what's left     
            if pix.type in Types:  ## let 'pivot' thru
                if pix.type == 'pix' and pix.part in ('left','right'): 
                    continue 
                match pix.type:
                    case 'pix':                 
                        dlist.append(self.showFiles.savePix(pix))    
                    case 'bkg':    
                        dlist.append(self.showFiles.saveBkgnd(pix)) 
                    case 'frame': 
                        dlist.append(self.showFiles.saveFrame(pix))       
                    case 'flat': 
                        dlist.append(self.showFiles.saveFlat(pix))
                    case 'video':
                        if self.canvas.videoPlayer:
                            dlist.append(self.canvas.videoPlayer.saveVideo())
        return dlist           

### ---------------------- dotsShowTime --------------------

    ### --->> optional drop shadow <<-- ###
    # shadow = QGraphicsDropShadowEffect(blurRadius=11, xOffset=8, yOffset=8)
    # pix.setGraphicsEffect(shadow)


