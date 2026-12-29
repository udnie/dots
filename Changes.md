## Changes: 

See **Start Here** for converting **Dots** from **PyQt6** to **PyQt5** or **PySide6**. Additional changes:  running a conversion script in **dots** will run the same named script in **dots/extras/src**.  The scripts and apps in **extras** can be run without needing **dots** to be installed. 

---
           
Before all else I'd like to thank those individuals who were kind enough to award me a star.  I'm sorry for being so late in acknowledging you. It means a lot to know that my efforts have found a home somewhere.  Your stars are very nice early birthday present.  Thank you once again.  

---
**December 29 2026**  
Additional fixes for closing the PixItem Animation menu.
  
**December 27 2026**  
Updated the widgets for PixItems (Sprites) and Shadows along with Background to open and close when responding to a right-mouse click, and close on a single-click. Open the PixItem and Shadows Help menus by pressing the 'M' key and clicking on same or selecting the help menu from its widget. The Background widget and help menu were covered earlier along with Storyboard.

Flats and Frames and the Background Matte help menus all respond to directly to single and right-mouse clicks and have no widgets. PixItems and Shadows are a bit different as they have assigned keyboard responses which require a small change in procedure. A right-mouse click on PixItem or Shadow will toggle their widget on and off and single click to the Sprite or Shadow will close the widget. Additionally a double-click on a Sprite toggles selecting it on and off and on a Shadow it toggles the Shadows outline on and off.

Almost there. A right-mouse click on a Sprite that's been selected, one that's surrounded by a green box, will call up the Animation menu - also callable from the Sprite menu. Either a single or right-mouse click to the Sprite will close the Animation menu, assuming you made no selection, and unselect it. A single-click to the Background will do the same.  
 
You may need to make a change to the vertical scrolling demo, the bubbles, using the Scrolling Background Settings widget. I needed to after I updated my mac and its OS.  I slowed the bubbles down a bit as it was gapping.  If you find it necessary to make any changes or you just want to experiment first copy the "-wrp" files from the 'demo' directory to the 'background' directory otherwise you won't be able to make any adjustments as that's where they must be in order to run them and make any settings. Once updated the demo should no longer gap.

Very last, there's now only one menu or widget on the screen at a time and all in all it's not much different from before - only now what to expect when clicking on something has become more predictable.

This entry and the December 20th entry have entered into **StartHere.md** under **Help and Stuff**. 

**December 20 2026**  
Updated help so the help menus belonging to the canvas, storyboard and pathMaker screens respond to 'H' from the keyboard as well as clicking the help button. The screens also now respond to both single and right-mouse clicks in an attempt make the interface more consistent.  In canvas either will toggle the help menu on and off and in storyboard the right-mouse click toggles the background widget and a single click the background help menu - provided there's a background, both of which will close the other or the storyboard help menu if having been opened by entering 'H' or using the help button which in turn will close either the widget or the background help menu if present on opening.  

Storyboard doesn't have a widget and there's almost always a background present which explains the background widget and help menu. PathMaker has a widget and a help menu and both work in a fashion similar to having a background in storyboard with the pathMaker menu opening or closing on a single click and its widget opening and closing with a right-mouse click.  An open video will also respond to a single or right mouse click to open the storyboard helpMenu with which you can delete the video.

---
Also some work on the background matte help menu to open and close on a single mouse or right-mouse click and a few small bug fixes along the way.

**December 2 2026**  
Edits mainly to docstrings in **Extras**.  

---

**November 22 2026**  
A bunch of small edits and a few bug fixes.  Biggest change is to **PathMaker** - when adding or editing a new path or existing one you can now close the path or quit the edit by clicking on the highlighted button displaying **"Close Path"** or **"Edit Off"** - whichever best fits.


**November 15 2026**  
Got a new Mac along with it **MacOS Golden Gate** which seems not to like the manner in which  **PyQt6** handles the background color of widgets and other  properties such as slider ticks.  I made changes where I could to add back what was left out and decided while at it to make the buttons less flat.

Some bug fixes, redistributing code and my continuing effort to replace **'if something !=' None'** with **'if something'**  and **'if something == None'** with **'if not something'**.

The **Loop/LoopOn** button should now be in sync with the stop button. Either will stop a video and an animation if running. In **SpriteMaker** the saved .png file name now includes **'-sprite'** as in **'fileName-sprite.png'** to prevent it from overwriting the original file if it's a .png.
The docstring in **spriteMaker** should explain it. 

---
**October 24 20226**  
Added a "throwaway filter10"" to wrapper. It's there as a functioning placeholder for you to add your own creation and experiment with. I was debating whether to post it but decided I could use it for future investigations.  The filter blurs the image using a function based on the 
**'bokeh effect'** and is wired-up to the **'Edges'** slider. 

Seems I somehow missed sending **SlideShow** with the change I made a few days back.  Had made some additional edits which most probably accounts for holding it over.
   
---
**October 14 20226**  
Some small edits to **extras**.  In **videoClipsWidget** I made sure the **Nth** slider would not accept **0** if the **Nth** button were pressed to **on** and in **videoClipsMaker** I replaced the code I used to scale images to fit with a more compact solution from **google a.i.**.

I added some magic numbers to **videoPlayerOne** to insure the enclosing widgets framing would appear correctly. When scaling the display the right side wouldn't maintain the expected width.

Changed the startup of **SlideShow** so the help menu will appear when it opens. The empty screen started to bother me and now both open file choices are immediately available.

---
**October 9 2026**   
Changes to August 5th's work on scrolling backgrounds. There's now a **Scrolling Backgrounds Settings Widget** which makes it easier to make adjustments to any of the three variables mentioned in the video posted in August which covered the updates to scrolling backgrounds.  The **settings.json** file in the **plays** directory serves to replace the three variables mentioned in **BkgWorks.py**.  The **BackUp** data and the functions to support the widget with a provision to create a backup should the file not exist are in **BkgScrollWrks.py** - as in the original scrolling version but with a smaller profile.  

Added **Select Files**, rather than selecting the entire directory, to **ClipsMaker** - similar to what I added to **SlideSHow** and also what I call **zoom keys** to **VideoPlayerTwo**.  

I traded my M1 Mac in on a M5 with the idea that it might help with the stuttering video issues - seems that's a known problem. I'll need to look into trying something else other than Quicktime for video capture. Current settings that seemed to help; turned off true tone, selected Apple DR Display (P3-1600 nits) and chose ProMotion. And don't run the scrolling background at the maximum factor speed .50 if doing a video capture.

Last, an apology for a dumb bug - the left/right scrolling backgrounds demos weren't able to locate the background.  My fault entirely - it's been fixed.

New video:  <https://youtu.be/8uOhS7vb6D4>


---
**September 5 2026**  
Added a table of contents to **StartHere.md** and a new file to **extras** named **Changes-Extras.md**, a collection of references to the **extras** apps from **Changes.md** by name, date and a video-link if there was video during the month it was written up.  No guarantees the app will be included in the video.  A table of contents added to this file as well. Another google gemini effort. 

---
**August 31 2026**   
More work on **videoPlayer** - added some additional code to **ctrOnBackground** and **assembler**.  I wanted to make sure I was deleting an existing file if its name matched the new output file. I'm pretty sure writing a new file in opencv will always replace the existing file when the names match. I wanted to test that assumption as I uncovered an interesting problem with **QVideoWidget** not updating a same name file if the number of reads had changed when making a new clip immediately after the making the first clip.

I first created a clip with five frames - viewed the playback and then changed the number of reads to 25 which read from the same directory. The playback still showed five though that file would have been deleted and replaced with a clip of 25 frames. This won't happen in **videoPlayerTwo** as it uses a **QGraphicsVideoItem** rather than the **QVideoWidget** used by **videoPlayerOne**.

Also created a new **videoPlayerWorks.py** file made up of **MediaPLayer, setSlider, setButtons and getMetaData** from **videoPlayerShared** to make **videoPlayerShared** less difficult to navigate. Last, some work in **ctrOnBackground** in an attempt to head off further screen playback sizing issues.
 

**August 26 2026**  
A bug fix to **videoPlayer**. There was a problem if the image width was less than the screen width - it wouldn't fill the screen properly. I finally saw it.  Also revisited an earlier decision to turn off auto-detect if **clipsMaker** was on. In HD format and running **clipsMaker** if you tried in the past to read the file you just made it wouldn't fill the screen. It still won't but I've added a **'Shift-O'** to open files and set **clipsMaker** off. That allows the auto-detect to work and the video runs as it was originally viewed. It's on the help menu and works from the keyboard.    

---
**August 23 2026**   
A bit of an update to **README.md**, **StartHere.md** and to the version numbers I posted the other day after a 'pip3 list' today to be sure. 

**August 21 2026**   
Updated **dotsAnimation** to run **pySide6 6.11.2** along with the usual suspects, **PyQt6** and **PyQt5**.  More fun with menus and widgets.

**August 15 2026**  
Found an interesting bug having to do with **clipsMaker**. It looks like a bit of code I thought was working wasn't. **ClipsMaker** stopped using the name of the directory plus .mov as the output file name when reading all the files but worked correctly if reading the **Nth** frame. It was dropping the directory name and leaving the .mov file which would be invisible on a mac's screen.

I looked through my recent time machine backups to see if I could find any .mov files and to check the modify dates on any files I may have created using **clipsMaker**. No .mov's and the most recent date was the end of June for one file. Sorry for the problem - wish I had caught it earlier.

Added a left-mouse-click to close an open help menu in **dots** by clicking anywhere on the screen and a clear screen button to **videoPlayerTwo**.

Lastly, I've updated to **python 3.14.7**, **pyqt6 6.11.0** and **opencv 4.12.0.88**.  I wasn't able to include  **pyside6 6.11** in the update as currently I haven't been able to get it to run animations in **dots** using **pyside6 6.11**. There's no problem however running **pyside6 6.10** in the current mix.

---
**August 5 2026**  
Updates to **wrapper** and **dots scrolling backgrounds**.  Added to **wrapper**, what I am calling **filters**, functions that can modify the **blendedImage** using the sliders. They're located in **wrapperFilters.py** - each filter has a description of proposed intent as provided by **google gemini**, the source behind the function's **opencv** code. The **edges** slider can also work on non-filtered backgrounds.  The only other noticeable change to **wrapper**, now that the sliders actually do something, are the **guides** appearing when you're ready to save the **blendedImage** - if they're not already visible. A reminder that they're there rather than popping them up at the start.

The biggest change is to **dots scrolling backgrounds** having done away with the need to manually set the **rate** for each screen format and demo by hand and repetition. The **rate** is used in determining the time a background requires to scroll itself across a screen. **Gemini** was able to replace two **.json** files and possibly 70-100 lines of code that made it all work before with just four lines of code.  In addition are three variables that may require some adjustment, also in **bkgWorks**.  The **ShowTime** constant  which triggers the **next** background and two variables, **RWY** and **VT5**, used by the **"first"** background if it's **"vertical"**.  That's it.  Seems to work...

**Google Gemini Pro 3.1** is also responsible for the blue background with bubbles used in the vertical scrolling snakes demo and a **opencv** script I used to create a transparent .png, just the bubbles, from a white bubbles background.  The work on **wrapper**, **scrolling background** and **bubbles** were each the result of separate chats which I think made sense to me as I saw no reason they needed to share what the other A.I was doing and helped me and the A.I to focus on a singular effort.

Also added a delete to **slideShow** incase you need it and a key to the **storyBoard.menu** to add a flat, a colored background, to a vertical. **SlideShow** and **wrapper** are located in the **dots/extras/src** directory. 

New video:  <https://youtu.be/HGU-3Ia_nm8?si=WxEdQ61a61Pf699G>

  
---
**June 2026**  
Moved all the non-dots apps to the **extras** directory which leaves only **dots.py** files and four script files in the **dots/src** directory. Some minor changes moving code around and the usual menu updates and fixes.  In **dots/extras/src** I've updated the files originally there to make sure they'll run in **PyQt5** and **PySide6**.  There are included scripts to handle that - see above. 

Also and most important - the training wheels are off wherever **opencv** is required. The import statement is no longer commented out.  If you haven't installed **opencv-python 4.12+** by now you will most probably experience what happens if it isn't found.

I've a new app **wrapper** which makes a wrap-around photo for use as a continuous scrolling background by blending the opposite ends of the photo together and providing an alternate cropping method to make it easier to retouch if necessary. Another **opencv** project with assists from **Gemini Pro** and **Claude** and a new **opencv** function, through google prompts,  to replace one originally written in **pygame** for use in **outline.py**. The only reason **pygame** was referenced. Also added drag and drop to **slideShow** and **wrapper**.

There's more. The two scrolling demos have a new background with it's own **screenrates** dictionary/json file accessed through the it's background widget.  The json **demorates** file along with the background photo are in the **demo** directory.  You may need to make adjustments to the screen rates as the values are based on what works on my mac. It's a clothesline with shadows if you look close enough.
 
New video:  <https://youtu.be/fhKTW_m-gaI?si=TBuxp1mpwGIiFpGI>
 
---

**March 21 2026**   
Fixed a bug with the speed attribute when loading the .play file. The default should be 1 and not 0 as from the original setup and a small fix to the **demoMenu** resetting it to None when running a demo.  Also cosmetic updates to widgets, pathMaker, keysPanel and menus.

---

**March 15 2026**  
Many things starting with the **Shift-B** in **SlideShow** now hides both the button and title bar. The **Shift-S** I used in the video players to toggle the slider now includes toggling the buttons and title bar as one. In **dots** a right-mouse click in **canvas** will trigger the help menu which now has a highlighted row to access all the help menus. Added a new attribute to sprites and consequently updated the json/play file viewer, **TableMaker**, along with a number of small additions. 

In **Sprites/PixItems**  aded a **speed** dial to the **PixItem** widget to introduce a bit more variation to the **stage-left** and **stage-right** animations.  The speed value applies a multiplier to the duration which increases the time it takes a sprite to cross the screen.   

Work on **BkgMatte** to ignore any mouse clicks outside of the the matte and a right mouse click to toggle the menu - selections now work with either keys or mouse clicks.  Updated **screen formats** and its menu and how screen heights are set, see **DotQty** and **Screens**, as well as further work on menus and tags.  Fixed a long standing issue with **VHX**'s cursor. 

New Video:  <https://youtu.be/fW8V4639t5w>

---
**February 10 2026**    
Another look into how and where scrollable was being set.  There's only one source now, isScrollable sets scrollable - done. Added hide the window title bar, **Shift-F frameless hint toggle**, to **videoPlayerTwo** and moved some code to now a function.  

---
**February 3 2026**    
A dumb bug fix on scrollable.

---
**February 2 2026**  
A round of bug fixes for **scrolling backgrounds** and the **json/play file viewer**. I found a problem with non-scrolling backgrounds where a background could be marked as scrollable even if it wasn't. This became noticeable as I continued testing last weeks changes just to make sure I hadn't missed anything.  I had relied on a boolean variable that should have been a function and up until last week hadn't experienced many noticeable issues as the backgrounds I mostly worked with had no problems scrolling.  The main issue with the non-scrolling backgrounds was their **tag** property could be set to **'scroller'**, what I use as a trigger to inform **dots** to run it as a scrolling background. This could cause a problem - as in not having a way to stop a running animation and forcing you clear the screen or exit entirely.

With this round of changes you may get some messages after opening a **.play** file alerting you to the photo being non-scrollable and recommending you to save the play file. That should reset the tag and any data surrounding it.  

The **file viewer** had a problem with matching the correct header to its data. That can happen sometimes when you cut and paste a line or two of code.  The bug was right there on the screen but it took a long while to finally see it.

Last, clicking on the direction buttons as a suggestion from January 27 won't work unless it's actually scrollable.  And also from that post, worse case - delete and reload the background or sprite.

****Happy Groundhog's Day****

---
**January 27 2026**   
Added an action to **SlideShow** to move it closer to the top of the screen if its height goes over 1000 pixels. Added a **'Make a Clip' button** to **ClipsMaker Settings** eliminating having to close the widget, do a right-mouse click to open the help menu and then click on **Make a Clip**.  Did, what I guess you'd call, some refactoring and found an interesting bug resulting from my switch to a single dictionary used in scrolling backgrounds.  

I had the **json/play file viewer** crash because I hadn't updated a dictionary used to set the table width as there was one less column and no corresponding value. That was fixed in the last update and I added some additional code in this update now that I knew what to look for. It worked on the one scrolling play file in **dots** download without an issue - I had also tested it beforehand against 20 plus files. I found in very few cases where the background widget appeared not to have been updated. If that's the issue clicking on a direction button may help to refresh the sliders and dial data. Worse case, delete the background and re-enter the scrolling data.

---
**January 19 2026**   
Added **'Select Files'**, meaning individual files, to **SlideShow** triggered by a **'Shift-S'**  or selected from its help menu. Fixed a few bugs having to do mostly with menus. **BkgMatte's**  menu is now operational - no longer silent.  I'm not sure why I had disabled it other than to prevent accidentally moving scene items around??.  I would suggest reading over the November and December entries as they should fill in whatever I may have left out in the video.  

New Video:  <https://youtu.be/W2OrZz24YAM>

---

**December 25 2025**  
Made a change to the **FramelessWindowHint** toggle in **slideshow** so it no longer jumps up or down depending if it's set to visible or not. Updated **python** to **3.13.10** and **PyQt6** and **PySide6** to **6.10.1**. Fixed a bug in **clipsMaker** if running 'Nth' frame.    

---

**December 19 2025**    
Added **'Menus'** to the **videoPlayers** helpMenus to display both videoPlayer and slideShow help plus the clipsMaker settings widget in a single layout much like in **dots**.  Not implemented in slideShow's helpMenu.  Fixed a few menu bugs - **rotate** nows works in either direction in slideShow as does **opening layout**.

---
**December 15 2025**   
Added **VideoPlayerHelp** which uses the **TableWidgetSetUp** class copied over from **dots** as it made making the helpMenus easier and provided more display options while removing any dependancies having to do with **dots**. There is only one menu for videoPlayers as they're actually the same. Some functions don't work in **videoPlayerTwo** and they're clearly noted. The helpMenus for the **videoPlayers** and **slideShow** are both to be found here. 

Last, was able to move the MediaPlayer class originally in both **videoPlayerOne** and **Two** to **videoPlayerShared** and move all the one-player-use code in **Shared** back to their original locations - **getMetaData** still resides there.

--- 

**December 10 2025**  
Added a few lines to both videoPlayers to hide the slider on open as an option by uncommenting the line following **'self.show()'**.  It was easier than doing a rewrite.  It also won't update the slider, move the handle, which may need a boost to get it running if the you made the slider visible.  Loading a file with a different screen format should unstick it,  alternating between 'play/run' and 'stop' might work as well.

---
**December 9 2025**   
Not long after my last post I started thinking about how much work would it be to merge **videoClipsMaker** and **videoClipsWidget** into **videoPlayerTwo**. There are some differences and also a far amount of code in common and out of that came **videoPlayerShared**.
The function **getMetaData** now resides there plus a few non-shared functions that seemed to fit. I've completely reworked both videoPlayers and **videoClipsMaker** in the process.   

No new video as little has changed from the last other then now a right-mouse-click in **videoPlayerTwo** will bring up the same  help menu as in **videoPlayerOne**. Setting the **zoom keys** or the **aspect button** won't work but the **loop button** will for **PyQt6, PyQt5** and **PySide6**.

---

**December 1 2025**  
Looping a video no longer blips in  **VideoPlayerOne** when using either **PyQt6** or **PySide6**. I added a line of code to the MediaPlayer class in  **VideoPlayerOne** that ends with 'setLoops(-1)' - loop forever, and the blip went away. **PyQt5** as mentioned earlier has no 'setLoops()' and uses my looping solution which runs no differently than if I had been able to 'setLoops()' - strange, but grateful.  The loop button now only has an effect in **PyQt5**, otherwise you're on auto-pilot.

---

**November 29 2025**   
Using a **Shift-B** hides or shows the **slideShow** button group while a **Shift-F** toggles the window title bar off and on. See the July 5th entry for adjusting the look of slideShow.  Loops will work in **dotsVideoPlayer** and **PyQt5** as long as shadows aren't present.  **VideoPlayerOne** now can be resized by simply dragging down or up from the bottom of the app or from the bottom corners - the top and its corners have not been touched - they'll do something. A **Shift-S** will toggle the slider off and on (visible).

**VideoPlayerTwo** came about as a way to try things out without causing undue harm and is a mix of **dotsVideoPlayer** and **VideoPlayerOne**. It differs in that it uses a **GraphicsVideoItem** rather than a **VideoWidget** used by **videoPlayerOne**. All three videoPlayers now share a common **MediaPlayer** class and have been overhauled to eliminate a range of no-longer needed comments having to do with maintaining the differences between a PyQt5 mediaPlayer and one for PyQt6.  There are now only seven lines of PyQt6 and five lines of PyQt5 that may be affected when converting one to the other.
 
New video:  <https://youtu.be/ydgb43BSDv8>

---

**September 12 2025**  
I've added another square screen, this one runs horizontal scrolling backgrounds and along with it an added label to mark the differences, **'SQH'** for horizontal and **'SQV'** for vertical - renamed from **'SQR'**, plus changes and retesting of screens and demos.  


**September 3 2025**  
**VideoPlayerOne** now has some company as I've added **videoClipsMaker** and **videoClipsWidget** to the mix. ClipsMaker came about as a result of finding some video I had made a few years earlier which was based on reading a directory of photos and assembling them into a stop-motion video.  I had read somewhere that the app I had used to make the videos was no longer being updated and I wondered if I could replicate it using openCV.  

ClipsMaker started out as a stand-alone app and it soon became apparent that it needed an easy way to display its output and so it made sense to use what was already in videoPlayerOne and not create another version of it in clipsMaker. Its output is a '.mov' file to the working directory as directory name '.mov' and appears in the window title bar as a reminder as well. 
  

As I state in the video, you'll need openCV version 4.12 or better to run clipsMaker and get full use of its openCV functions. If you're on a Mac you can use the apple 'mdls' command in 'getVideoWidthHeight' to read metadata but you still need to install openCV and uncomment the import statement in clipsMaker in order for clipsMaker to run.  Also, read the docstrings in each of the modules for further information and the July 5th entry below for more on videoPlayerOne and my obsession with aspect-ratios.

There are actually three separate video functions in clipsMaker - the first which does what I describe above. Next in widget button order the function to read the first frame of a video followed by the function to read every 'nth frame.  I guess four if you count adding the fileName.

All of the openCV code used by clipsMaker was a direct result of some simple queries to google search in my FireFox browser - no dedicated A.I., Claude, Copilot or chat-bot was used. Of course it's still Gemini and this isn't the only time I've used it.  

And last, added two 4:3 screens, one 3:4, one square and another 9:16 to **dots** - also added three video formats to **videPlayerOne** and a fix in tableMaker.  You'll need to run one of the scripts to convert the pyQt6 code to  pyQt5  or
pyside6 or just to clean up the Qt5 if running pyQt6.

New video:  <<https://youtu.be/DPYu2mdDE7E>>

---
**July 10 2025**  
Moved the sprite menu in the help Menu selection, 'Sprite and StoryBoard Menus', to the center as it's acted upon by both storyboard menus - pretty much their main job. Made sure the pop-up menu in slideShow closed and reopened correctly and set a default to display the current directory on open if no buttons have been set. The help menu for shadows is now offset and no longer centers directly over it and renamed pathItems to pointItems in PathEdits and renamed dotsPathItems to dotsPathPointItem to remove any ambiguity.


**July 5 2025**  
Updates to **slideShow** and **videoPlayerOne**.  Added three global variables to slideshow to configure hiding the buttons, hiding the title bar or filling the frame with a background color or all three at once. Also changes to remember which photos were rotated and redisplay them rotated throughout the session with their corrected width, height and aspect ratio if the textitem is showing.  Also added, a right-mouse click to pop-up the slideShow help menu and wired up its selections to run when clicked.

VideoPlayerOne has been overhauled to auto-resize and display videos correctly on a Mac regardless of their aspect ratio.  I was curious as to why videoPlayerOne displayed vertical videos, the ones I had cropped, in a horizontal format rather than a in vertical format as the Mac **quicktime player** did. Both **opencv**, which I have been using to generate an aspect ratio, and the **QMediaMetaData** class I was testing, defaulted to a 3:2 format, centering the video within a horizontal format with black sidebars. I eventually found the Mac/Unix command, **mdls**, that returned the same width and height as did **'Get Info'** and was able to run it from videoPlayerOne using the python **subprocess** module. 

The function **getVideoWidthHeight** in videoPlayerOne is where the function that uses **mdls** resides and there you'll also find two other commented out **try blocks** - one based on **ffprobe** and the other based on **opencv** which was in the initial release. I have provided a work around if not using any of the three code blocks by adding an **Aspect** button to set the aspect ratio once you've resized and formatted the video display. This should only be needed for non 9:16 vertical formats as horizontal formats should  be auto-displayed correctly. **FFprobe** runs well in vscode but fails on the desktop as an automator app.  The video and what you cropped it with will determine how it's displayed.

Also added two global variables to videoPlayerOne. **PlayVideo** to play the video as soon as it's loaded and **AspectRationOn** that tells videoPlayer goto **getVideoWidthHeight** to set the aspect ratio - otherwise the only aspect ratios it knows about are the four I originally programmed it with.


Dots has been reworked as I replaced most of the **elif** structures with **match case** ones.  It's cleaner-looking and easier to read.

New Video:  <<https://youtu.be/9hMyVmDN-UA>>
    
---

**May 20 2025**   
Added additional keyboard commands used for zoom/scaling,  to include the **greater** and **less** keys, **'<,>'**, and the **plus** and **underscore** keys, **'+,_'**.  In **vhx.py**, **videoPlayerOne.py**, **slideShow.py** and **BkgMatte.py**.  Square **brackets, '[,]'** are still supported - updated docstrings reflecting changes. One more update to **vhx.py** allowing the user to anchor an end and have the ruler expand or collapse in one direction, to the right or down, rather than both.  Added an additional blur to **shadows** using the **DropShadowEffect** to soften their edges a bit more.  Rotating a photo in **slideShow.py** now stays rotated throughout the session, and as a reminder - typing the letter **'O'** resets to the opening display.  You can also use the mouse to zoom/scale as well and the zoom keys will work accordingly.

**May 13 2025**  
Added additional comments to BkgTrackers.  Limited widget movement in Help Menus.  Reviewed usage of dots.Vertical and dots.statusBar.  

**May 6 2025**  
A bug fix to **BkgTrackers** - not always displaying properly or erroring out.  Added an **option-B** command to **Backgrounds** to both mirror and flip a background.  As before, will only work if the background is the only scene item and not from a play file.

**May 4 2025**  
A bug fix to **Snakes**.  Missed a call to delete from trackers if re-running the scrolling background demo.  Also rolled back the **google A.I.** code in **DoodleMaker** as that wasn't the fix - more a catalyst. The issue was that **pyside** needed a stronger reference to DoodleMaker's **self.where** in **Doodle**, a change which I had just added. Up until then I was using only **self** as the reference which had worked from the beginning.
 
---

**April 30 2025**  
Discovered and fixed a bug if in **pyside6** and selecting a path from the **animation menu** or selecting a path in **pathMaker**.  After two selections it would crash with a segmentation fault error.  I was able to get some help from **google A.I.** again with an example that showed how **pyside6** might handle combining a grid-layout and scrollbars.  It's a little bit different from how it worked in **pyqt** but enough to make a difference.

**April 22-25 2025**   
Added a tag(s) to display the animation or path selected from the Animation Menu.

A bug fix for selecting Paths from the Animation Menu, another thing that used to work stopped working.  It may be the result of the combination of Python 13.2, PyQt6.8 and Apple Sequoia or something I moved? It appeared that scene.selectedItems() wasn't being referenced nor the sprite it was supposed to include in-order to trigger the PathChooser. 

I also made a small change to the shadows outline and repositioned it so it floats above the sprite making it easier to grab and move the outline point handles.

**April 18 2025**       
Bug fix to TableMaker.  The delete function for missing files died and needed to be replaced - possibly fallout from transitioning to PySide.

---
**March 25-28 2025**  
This is a major update to the **QTableWidget**, **Trackers**, in **dotsBkgTrackers.py**, which is used to display background tracking data if scrolling and still does. I've added some methods to **Trackers** that can now arrange the order of how backgrounds are displayed from the closest appearing to the furthest - best appreciated when using backgrounds with overlapping transparent sections.

These methods were the direct result of me typing into a google search query, **pyqt qtablewidget row move up or down** and later, **pyqt swap qtablewidget cells in table**.  As I say in the video, 'I got a bunch of code I could plug in and wire up' and it all worked. This was the first time this happened and to this degree. I now had the cell data required to actually swap the **'ZValues'** of two background items and effect how they would appear, front to back or back to front, as the selected row moved up or down.  

I typed the first query in a few days later and got something different from the first code example and decided to pass as I already had a solution.

I sound like I have a cold.  <https://youtu.be/GplA0Wil1qY>



**March 14 2025**  
As far I can tell, everything that works in **dots**, either in **PyQt6** or **PyQt5**, now works in **PySide6** as well. See **February 6** for more detail on replacing the **type** class attribute.

There's a video:  <https://youtu.be/EC-n4nJF7YQ>

Added a small app, **three-paths.py**, used to get animations in **dots** running in **PySide6** as they weren't - just dead in the water.  It's a scaled down version of the **scene/view** setup from **Storyboard** with a **QGraphicsPixmapItem** as the **sprite** written to replace the examples I never found. **Three-paths.py** should be run in the **dots** source directory as it imports both the **path** and the **sprite** from their respective directories.


**March 2 2025**  
Added a first frame display to videoPlayerOne but without the screen capture.  The flash against a black background is less noticeable.  Relocated what I think of as the **pyside6** sub-class types to **Shared** as there's less chance of any conflicts. 

---

**February 19-24 2025**   
I've made a change to **dotsVideoPlayer** and now the first frame of the video appears when adding it to a scene, it should also appear when the video ends as well. Previously there was nothing to see until the video started playing. Drag and drop works as before and will play the video automatically. In my first attempt to generate a frame I could see a flash, the white screen, when the video stopped playing and if I displayed the first frame immediately after.  To get around this I decided to capture the frame and use it as a back drop, positioning it behind the videoWidget, giving the appearance of ready to play after the video stops while eliminating the flash. 

My solution is a bit of a sleight of a hand as I make the videoWidget the topmost scene item to isolate and capture the first frame. Once I've made a copy of the frame I reset the videoWidget's **zValue()** moving it to the where background usually sits. No guarantees on how it will run on other hardware as it's somewhat time sensitive. 

I've used **QTimer.singleShot** and **time.sleep()** to slow things down particularly around and after calling the videoPlayer **stop** function as more time is necessary for it to clean up after itself and not collide with the next statement that otherwise might be attempting to execute. At least that's how it appears to behave and when it does you get beachballs. That and changes to the clear function to avoid **dots** from crashing.

If you get a white screen after loading the video or after the video has stopped you probably need to make adjustments to the **QTimer.singleshot** calls in **addVideo** and **setFrame** as well as bumping up the **sleep** settings that bracket **videoPlayer.stopVideo()** and **clear()**.

There are no changes to **videoPlayerOne** and **16:9** videos can sometimes appear upside down in **dotsVideoPlayer** especially if running in **PyQt5**.

Lastly I discovered that **snapshots** weren't going where I thought they were and made a change to **Shared** to direct them to the **src** directory.  Originally they were sent to the Desktop but that only worked for me.  

New Video:  <https://youtu.be/DvUYF5I5CH8>

---

**February 7-9 2025**  
Bug fix to dotsVideoPlayer.  Edits to **Changes** and **Start Here**. 

**February 6 2025**  
Some changes to Backgrounds in order to get the **'B'** key to multi-task better. **Shift-B** now does the mirror routine that used to be run by typing in just **'B'**.  **'B'** with nothing on the screen triggers the background file dialog just as if you had typed in **'A'** and typing **'B'** with a **mouse-press** on a background pops up the **Tracker** tableWidget.  The background help menu has been updated as well.

I've run into an interesting issue with **'type'** as it's used in **dots**.  I did some experimenting a few weeks back to see if I was able to run **dots** in **PySide6**. After getting my three small desktop apps to run with no work other then to change **PyQt6** to **PySide6** I decided to see if I could get further along from my last attempt. 

I tried this a few years ago and all I got was a **Type Error** and no idea where to look. This time I got a similar error but with a little more added verbiage with no traceback. Finally after a few hours of getting nowhere, it came to me that my use of **'type'**  may be the problem as **PySide6** must see it as a **function/keyword**.  I changed **'type'** to something else and was able to run to the next **Type Error**.  I use **'type'** as a class variable/property throughout **dots** to help manage screen/scene items and to replace it is a non-trivial matter.

From my perspective it appears that **PyQt6** treats **'type'** very differently from **PySide6**. As I started to replace **'type'** in **PyQt6** with **desc** I also found I needed to sub-class a number of scene items to add **self.desc = <something>** as there never a **'type'**  to be found in the first place. I do many for-loops based on types and up until now it didn't throw an exception in **PyQt6** or **PyQt5** if a screen item didn't have one, it was just ignored - now it crashes if one's not found.

Last, animation doesn't work in **dots** using **PySide6** and there's a problem with **TableModels** - and I'm still finding things to sub-class. I've added some of the changes such as the sub-class code other changes to help down the road when I try this again.  Much testing.  Using sed commands really helps.

---
**January 27 2025**  
A bug fix to the **'RubberBand'** selector.  An update to **VHX** that anchors the beginning of the ruler when holding down the '**command**' key on a Mac while adjusting the ruler's length using the square bracket keys.

The three small desktop apps, **VHX, slideShow** and **videoPlayerOne** all run in **PySide6**. Change **PyQt6** to **PySide6**, that's it.

**January 16 2025**   
Another fix for f-strings used in menus by tableWidgets displaying only centered text.  Added a square format for slide shows.

New video:  <https://youtu.be/7CWd5Z7IfK4>

**January 15 2025**  
**Dots** is now running on **Apple Silicon** in **PyQt6** and **PyQt5**. So far the only issue I've encountered is with some of the **f-strings** in my help menus not following the padding carried over from **PyQt6**.  Some of the padding in **PyQt6** going from **Rosetta** to **arm** changed as well.  I've whittled it down to two help files and added them to **script-qt5.py** to make the changes needed to work on my mac. 

**Script-qt5.py** has also been updated to produce a **PyQt5** file without any of the little extras I made to comment and uncomment lines. I've also added **script-qt6.py** which does the same for **videoPlayerOne** and **dotsVideoPlayer** if you only plan to run these in **PyQt6**.  **VideoPlayerOne** now has a zoom feature which uses the square bracket keys, **'['** and **']'**.  The zoom button serves as a reminder only. I also switched to square brackets in **BkgMatte** and **VHX** replacing  **'<'** and **'>'** with square brackets as **'['** and **']'**  don't require using a shift key and are in easy reach.  

Which introduces **slideShow.py** - a program which came about because I was thinking about possibly making a photo book and wanted a way to visualize how it might look. The zoom function was partially in response to an issue which came up in **PyQt5**.  If you set a frameless window hint you're not able to change the widget size using a mouse. The zoom addition should help in that circumstance. And last, **videoPlayerOne** and **slideShow** both include bits and pieces of code originated by google gemini. 

---
**December 13 2024**  
Did some more work on **showbiz** and **controlView**.  The **'T'** key was updated to add a function that got lost. The **'Storyboard 2'** menu houses two of it's uses - both display tags, one when an animation is running or paused, the other, **shift-T**, when there is no animation  The **'T'** key is also used to toggle locks or links on and off to scene items and to run the Mr.Ball animation in pathMaker.


**December 5 2024**   
Added a **'Help Menus'** selection to the **StoryBoard** and **PathMaker** help menus to show all the menus just as in **Canvas** by clicking on the **Menus** entry. Fixes to **Matte**,  **videoWidget** and **pathMaker** to clean up some bugs. **'B'** in storyboard will call the background file dialog if there are no backgrounds in the scene, **'A'** does that in canvas and is used to select all in storyboard, otherwise **B** will mirror the background provided it's not from a .play file. 

I was looking for a way to let the user know that a video was loaded and the only indicators were to either click on **'run'** or type in **'R'** or **'V'**  and see what happens. I had considered popping up the videoWidget once the video was loaded but thought it might become annoying after a while so I settled on what I hope will be a more gentle approach by setting the **Run** button text to **Video** when it's been loaded and back to **Run** when the video is deleted or the screen is cleared. 

---
**November 30 2024**  
I've added a python script, **script-qt5.py**, to finish the last few steps converting dots from PyQt6 to PyQt5.  It does the commenting/uncommenting in the two videoPlayer files, moves QShortcut to QWidgets in dotsTableMaker and comments out the three lines in PixItem and videoPlayerOne that reference open-cv in case you haven't installed it. It also leaves behind the files dotsPixItem.py--, dotsTableMaker.py--, dotsVideoPlayer.py-- and videoPlayerOne.py--, the original files renamed the way sed does it so the shell script I use can easily delete them once it's finished. Plus a number of changes to consolidate single keys commands in **dotShowBiz.py**.

**November 23 2024**  
Backed out an edit on videoPlayerOne. It's now both in the source directory as well as in extras as it's easier to test that way.

**November 22 2024**    
I moved the VideoPlayer I had originally added to **dotsSideGig.py** to **dotsVideoPlayer.py** and added a  **VideoWidget** to that file as well. Once you've added a video typing in **'V'** will open the videoWidget and typing **'V"** when it's displayed will close it as well. This only works if there's a video present. The addition of the videoWidget and the changes required to incorporate a video into dots accomplished three things. First, it eliminated needing to drag a drop the video on to the screen as you can now load a video from the background directory and save a reference to it to in a **.play** file. Second, it provided a means to add looping to the video through the **videoPlayer** and last, a means to delete/remove a video added to a **.play** file. Saving a video to a **.play** file treats the video as just another **.play** file record though it does require saving the file and clearing the screen once the video is deleted if there is more than one item in the file.  Looping isn't available in Qt5 as it isn't in **QMediaPlayer** for that version. This message may appear in the terminal while running **dots** in Qt5  when a video finishes.  

    updateVideoFrame called without AVPlayerLayer (which shouldn't happen
    updateVideoFrame called without AVPlayerLayer (which shouldn't happen
    
Also, I removed the **keys.pdf** as the help menus have replaced it. Looking into the **videoplayer** and **videoWidget** code may be a bit confusing as there are two videoWidgets. One is the graphics scene item that provides the video to the screen while the other is the pop-up widget that handles loops and deletes.  You may also notice '## 5', '## 6' stuck on the end of some lines - that's used to by a python script to comment out the '## 6' lines and uncomment the '## 5' lines so I no longer have to inorder for me to test the code in Qt5.

Video at: <https://youtu.be/SR47SMG_eXs>

**November 4 2024**     
A few bug fixes.


**November 2024**   
Updated the Help Menus once again by eliminating three menus that were already represented in some form.  The video covers many of the new menus keyboard commands and functions, most of which have been present in Dots for some time now, but probably not as visible.  

Also added is the ability to play a video file, either a .mov or .mp4, and use it as the  background with an animation running.  Along with that I added a video-player widget to the extras directory. It requires installing opencv-python to provide the code necessary to get a files aspect ratio used in setting the right screen format for viewing.  Dots and the video-player both run in PyQt6 and PyQt5 with some edits.

The only issue I've run into with PyQt5 was running a video and the blue snake background demo together. The last frame stayed on the screen rather than disappearing as well as making it difficult to quit at times. Running animations with fewer moving parts, not 150 sprites - 4 snakes at once, had no such problems.  PyQt6 on my M1 Mac was very chatty once I had the video and audio running. I don't think Apple likes the QtAudioWidget.  This is visible in a terminal session but not on the desktop and doesn't seem be a problem though certain media formats may be. This may only be an issue on a M1 Mac in X86 mode.

    mov,mp4,m4a,3gp,3g2,mj2 @ 0x7f8c15976780] stream 0, timescale not set
    [aac @ 0x7f8c05b6dec0] Could not update timestamps for skipped samples.
    [mp3float @ 0x7f8be4fba0c0] Could not update timestamps for skipped samples.
    [mp3float @ 0x7f8be4fba0c0] Could not update timestamps for discarded samples

The three jelly fish videos formatted for 3:2, 16:9, and 9:16 all were cropped from the 4:3 original or a copy using the photos app on a iPad and some code in videoPlayer, the stylesheet for the slider and the cv2 file read, was generated by Google AI, 

New video:  <https://youtu.be/4afjwpiISlM>

You'll need to edit **VideoPlayer** in **dotsSideGig** inorder to go from PyQt6 to PyQt5 along with the rest of the edits.  See above.

---

**October 2024**  
Rolled back a change I made to the Sprite Help Menu to keep it in the scene.  

---

**September 2024**   
I've added help menus to just about everything I could add a menu to - it should make **dots** a bit more user friendly. As part of the update there's now a **help button** that triggers help for the three main screens, the first being the **Canvas**, that's what you see when **dots** opens up.  The next screen **StoryBoard**, that's the **Canvas** with sprites, backgrounds and shadows. And the third, **PathMaker**.

Neither the canvas or storyboard have widgets associated with them and the help button takes care of that. **'H'** for help still works in **Canvas** but nowhere else.  To start, clicking on the **help button** brings up the **Canvas Help Menu**, from here you can select **Help Menus** or simply type in **'M'**. This brings up a table of help menus and widgets for you to view and catalogs most of the commands needed to make **dots** work. These are the same menus and widgets you would use, just not currently active, also - Help Menus only work in Canvas.

Last month, August, I installed **dots** on a **Windows 11** computer and can report it was able to run shadows with a minimum amount of effort once the path was configured. Some of the text didn't look quite the way it does on my Mac, otherwise, the performance was good.  I also learned I wouldn't need to change my predefined paths to windows style from unix as it was just taken care of. 

You may notice some differences in the video to the actual menus.  I made some small changes after I had pretty much finished the video and decided it wasn't worth the effort to capture and edit them over again.  I should also mention that commands shown on a menu that take modifiers, such as a shift key, may not necessarily work if clicked on.

As stated earler, these menus are the real deal and the **key** commands are what is current as there may be some differences with earlier updates.

Last, a new vertical screen format, **576X1024**, that makes good use of a 1200 pixel vertical display. 


Latest Video:  <https://youtu.be/sU7oEhzCCB4>   

That's not me in the green jumpsuit trying to sell you something if you've switched for that penny a view.  
  
**September 8 2024**  
Discovered a problem with the dots help files not making it to github. It appears to have been a problem with .gitignore for some reason. They're there now. Sorry for any difficulties it may have caused.
  
**September 11 2024**  
Missed an escape character in a menu and moved some code around.  Updated to Python **3.12.6** and **Qt6.7.1**.  

**September 16 2024**  
Updates to the StoryBoard Help Menu, the **'Shift-T'** is also now clickable. It displays tags for sprites locked and unlocked and for shadows linked and unlinked.  

**September 23 2024**  
Fixed a bug with the **Canvas** help button not toggling off/on. Added two more help menus that extend  **StoryBoard** and **PathMaker** as well as five additional help menus that paired the widget and it's menu(s), or in the case of **StoryBoard**, its two menus.

**September 27 2024**  
Fixed a typo in menus.

---
**July 2024**   
Uncommented something that I had over-zealously commented out - affected only shadows in the demos. Plus, a few other bug fixes and lots of testing.

Forgot to mention spotColor().  It returns a color code using the **eye-dropper widget** from **QColorDialog** and displays a more visible version of what was selected. Works only with backgrounds. Hold down the **'E'** key and click on a image background, the **QColorDialog** should appear, click on the **eye-dropper** icon and select a color and then click OK - the more visible selection appears and will go away in a few seconds. No plans on when or how to use it - was just looking into how I might read the color of a pixel(s) and this turned out to be the best solution with the least amount of effort and the most accurate results.

**June 2024**  
**Dots** can now run on a **M1 Mac** on **Apple Silicon** using **PyQt5**.  It's slightly slower when it comes to ~~**scrolling backgrounds**~~ and running some **animations** are a little choppy but that isn't surprising as it's **PyQt5**.  ~~**QMessageBox** in **PyQt5** still can't display an icon without filling up the scene but~~ everything else appears to be working about the same as it does in **PyQt6** running in **Rosetta**. 

**Some things that might help with the setup:** ~~I first made sure I set the shell to **arm** and pip installed **PyQt5** and then **PyQt5-Qt5**. I then uninstalled **pygame**, **opencv-python** and **numpy** and with the shell set to  **arm** reinstalled them, though~~ **opencv-python** includes **numpy** as part of the package so you can skip reinstalling it. **See June 27, missed a step.**  

I use vscode so I needed to edited the **.json settings** file and set the mac terminal to **arm** followed by adding the folder to the appropriate workspace as the **Qt5** code was in another directory.  Make sure you understand how a workspace works as I didn't - I deleted it later and just went with the **.json settings**.

This may eliminate being able to use **pygame**, **opencv-python** and **numpy** with **PyQt6** if **dots** is running in **x86** unless you have a way to maintain two separate installs - possibly with a virtual environment.  
  


Last to report - it's back in **PyQt5**:

     Python[4447:75880] WARNING: Secure coding is not enabled for restorable state! 
     Enable secure coding by implementing
     NSApplicationDelegate.applicationSupportsSecureRestorableState: and returning YES.
  
and may cause an unexpected shutdown - it was showing up in **PyQt6** but haven't seen it lately.   

---

**June 9 2024**  
Made a few changes to the above and a fix to the QMessageBox icon problem in **PyQt5** I had earlier. 

**June 11 2024**  
Added a **'shift-arrowUp/arrowDown'**  key combination to the **background widget** that moves the **screenrate** slider **.01** rather than the **.05** without the shift.  In **dotsBkgMatte.py** added a message to let you know there's no more room to scale up to and a **double-click** to the border to quit.

**June 18 2024**  
Fixed a few cosmetic bugs that came about from my last additions.  I was planning to add a help menu to the **Json TableViewer** but there were enough complications that I went with a more direct approach and displayed the four single key commands in the tableview window title: **"C: to Close -- D: to Delete -- J: Toggles Viewer -- S: to Save"**. It's replaced after 10 seconds with the previous title, the filename and number of rows. Along with that I now center the viewer if after deleting a row it shrinks in width otherwise it will skew to the left.

**June 19 2024**  
A bug fix on Shadows - wasn't deleting itself as it should. 

**June 27 2024**  
This highlights the last few changes plus a an addition to **sprites and shadows** - implemented but turned off. My setup instructions from the beginning of June left out an important step. I forgot to mention unchecking the **Rosetta** box in the **Terminal.App Get Info** pop-up if that's how your terminal is set. Setting the shell to **arm** wasn't the reason why installing an **arm** version of **opencv** and **numpy** worked. I rediscovered this as I had to install **numpy** again in **PyQt5**.  Rechecking the **Rosetta** box works in reverse when switching back to **PyQt6** as the **arm** install of **opencv** and **numpy** aren't shareable making it necessary to reinstall **opencv-python** again for **X86**.  Sorry for the confusion.

One other thing, I added another edit going from PyQt6 to PyQt5.  In **dotsSideGig.py** there's a setting to position **MsgBox** based on the PyQt version you're using. Additionally, see **dotsShadow.py** and **dotsPixitem.py** for the commented out code mentioned in the video.

New Video:  <https://youtu.be/djzudzdEv8Q>

**June 28 2024**  
As a test I just uninstalled PyQt5 and then reinstalled it using **pip3 install PyQt5** after making sure my terminal/shell was now in **arm** by **unchecking** the **Rosetta** box in the **terminal app** as I run PyQt6 in x86.  All I needed to do to get it to work.

---

**May 2024**  
On April 17th I updated the **extras** folder, updating **outline** and **dropshadow** to **PyQt6**. Along the way I removed **castshadow** from **extras** as an updated and better version is in **dots shadows**.  I hadn't posted a video as my development setup was having a serious problem and I just had posted one the beginning of April.

The biggest change is to **scrolling backgrounds** having done away with re-reading the same file for each **'next'** background. The other change replaced the list of data classes I was using to track backgrounds with a **nested dictionary** - a spinoff from the previous changes I had made when I moved the two rate dictionaries to the **screenrates** dictionary. If you're using more than one background these changes could make a difference.

Also, good stuff to know if you don't need a database to keep track of things, plus it produces cleaner looking code as well and makes it easier to set scrolling rates if you mix 16:9 and 3:2 background screen formats. Of course you need to run both in 3:2 for that to work. 

Other than bug-fixes, this may be as far as I go with **dots**, at least for the present time.  No new additions in the works. Also, sad to say, YouTube is using these videos as click bait. Just so you know, that's not me trying to sell you something but I guess that's how it works.
 
New Video: <https://youtu.be/nIOqAWsxI3s>

---
**May 7 2024**  
Fixed a bug in scrolling backgrounds and along the way updated most of the **bkg** files as well.  When I wrote **dotsBkgMaker.py** there was one background to consider - now there can be more than one. Plus changes to the tracker dictionary code to make it more consistent.

**May 8 2024**  
Discovered I had a variable that wasn't getting saved which could cause some problems if you tried to run a scrolling background and it wouldn't. If that's a problem do a reset.  Once you've a background running, save it and reload it - that should take care of it.  A small change to VHX, set the opening horizontal width to 1200px and the opening vertical to 900px.

**May 10 2024**   
Replaced .format(s) with f-strings - makes a better read. Added a **'\'** key to trigger an info tag for either sprites or backgrounds.  It's already in backgrounds but now one key works for either. The 'opt' was oversubscribed in **Pixitems**.  Reduced many of the column widths in the Json viewer.

**May 11 2024**  
A bug fix to Flats. A little more work on the Json Viewer, added back moveable columns and set the width based on the number of columns as the column widths now vary.

**May 14 2024**  
Replaced **'os.path.basename'** throughout the **.Bkg files** wherever it made the most sense with the **fileName**. Added a tag to the pixitem and background widgets to display their status when the **Locked** button is pressed.

**May 17 2024**  
Added **'path'** to the **newTracker** dictionary.  

**May 27 2024**  
Discovered a file used in the bats demo went missing and an unauthorized comma added itself where it shouldn't have. 

**May 28 2024**  
The file wasn't missing after all but it did uncover a 'bug'.  I've also posted an update to **Start Here** to catch up on changes from its last update. Decided after the missing file to do away with the .jpg's in the demo directory already in the background directory leaving the verticals and the blue woody scroller. 

----

**April 8 2024**  
I've added two **help menus**, one to what I call the **'canvas'**, the other to the **'matte'** from the background widget. I've also updated **double-clicking** the **shadow outline** - on and off once again.  Reading over my entries from **March 7th and 10th** makes me wonder if I somehow managed to misplace a bunch of changes, I hadn't - they needed more work. 
 
The biggest change/addition belongs to **'scrolling backgrounds'**.  The slider used to set the **screenrate(duration)** now can update the underlying dictionaries which govern the **'next'** scrolling backgrounds speed required to match the **first**. I suggest running a scrolling demo to get a sense of any differences that may be present with the current screen rates.  The demo's background is duplicated in the backgrounds directory to make it easier to run if it's necessary to update the **screenrate.dict** file.

New Video:  <https://youtu.be/1PQwIGpfr0E>

---

**April 17 2024**  
Moved the non dots directories and files to **extras**. Updated **dropshadow.py** and **outline.py** to PyQt6 and increased the coverage of the **loupeWidget** to make it easier to use. I also dropped the castShadow directory as a better version, Shadows, is in dots. Some commands for the loupeWidget: **shift** locks the widgets position or sets it off making it easier to edit with.  **Double-click** closes the widget.

 **April 21 2024**  
I've had an interesting week or so as my PyQt setup went south making it difficult to take on any new projects. It could be malware or the result of auto updates.  I think this only may only affect Mac users - the problem occurs even if you run dots from the command line. I have a work around I'm going to do some testing on and so far it appears to be a good band-aid.

 **April 24 2024**    
Another bug fix to scrollers making sure any saved changes to the scrolling rate are applied. A few tweaks to menus, mainly for placement.

 ---
 **March 3 2024**   
Back again roping in Lasso in Paths and trying to find a balance in Shadows between outline vs. no outline and how to manage that. The 'O' key which toggles shadow outlines off and on is the best solution so far.  A few more bug fixes plus updating older string formats to f-strings.

**March 7 2024** - More work on shadow outlines. They're now off until you either **double-click** on the shadow or choose outline from its widget. The outline and points are only needed if you plan to make any changes. Also turned **'J'**  into a toggle which can close the file viewer as well as triggering it. Typing **'C'** to close the viewer still works.  Added a **shift-S** command to **unlink** all shadows.  

~~A reminder: if you've saved any play files with shadows and then turned shadows off - loading that file and saving it without shadows back on will cause the shadow data to be lost.~~

**March 10 2024** - Another update for shadows. Disregard the previous line. I made a change so shadow data should remain even if you turn shadows off - just in case you decide at a later date to turn shadows back on again.

 ___
 
                          
**February 22 2024**    
I decided to tackle a few things on my todo list and finally got around to fixing the **'missing file'** recovery problem.  I used **QTableView** to display the contents of the **json .play file** and highlight any missing files as well as providing a means to delete them.  In the past when a missing file was encountered you were returned to the canvas and not able to access the **.play file** until you either managed to come up with the missing file or a like named substitute - or, editing the **.play file** with something like **text-edit**, which can work if there's only one file to delete or rename. As a rule, the only way a missing file comes about is you either deleted it, renamed it, or moved it as **dots** expects a particular screen type to be in a designated directory.

I went through a number of revisions of **dotsTableView.py** until I finally arrived at what's here. It helps to have a plan, I have written that before.  **TableView** is in part, is the result of a number of searches on **StackOverFlow** and dives into **Martin Fitzpatrick** online examples, both of which were instrumental in filling in the gaps. The rest of it - mostly trial and error and OJT.

As a reminder, **'J'** is the command that launches the **json .play file viewer** which also works in **StoryBoard** - where the work gets done.  Saving a **.play file** with missing files in **StoryBoard** will delete them as it saves only what's displayed while saving from the **canvas** saves what's in the file including the missing file records. 

New Video: <https://youtu.be/DoCMdEPZi8E>

---

**February 23** - Added **'S'** to **save** the **.play file** in **StoryBoard** if there are no animations running. Why I didn't do that two years ago is a good question.  Made sure typing **'J'** to launch the file viewer won't work if an animation is running.   

Here's an interesting something to be aware of. If you turned **shadows on**, did some stuff, saved it and then turned **shadows off**  it could be an issue in the future if you went to reload the file and **shadows** were still **turned off**.  The data that describes the shadow will disappear as the imports, **numpy** and **openCV**, required to build a shadow aren't found. It hasn't been a problem for me as it's always on in development and turned off on GitHub except for testing.

**February 26** - A few bug fixes and making lists more consistent in how they're closed and tested for being empty. 

**February 28** - A few more tweaks, mainly to Lasso in Paths and the Shadow Widget.

---
                          
**January 2024**       
A repeat of January 2023. A few bug fixes and mostly trying to clarify my code by clearing up some naming issues and moving code around. Added some new files and renamed a few to make it easier to locate some classes which may have been hidden.



---
**December 1 2023**  
That was fast.  I had made some small changes to the vertical screen code and posted them to GitHub when I noticed one of the files hadn't made it.  It turns out five files, going back two months or so hadn't made it either.  They were somehow tagged to the **gitignore file**, a few, many times over.  I'm very glad I found it and sorry for any difficulties it may have caused.  Something to remember.  

**December 2** - The next day, a bug fix to scrolling directions.

A reminder: scrolling backgrounds need to be tailored to your os/computer/python/pyqt environment by adjusting the values in the **showtime** and **moretimes** dictionaries in **BkgItem.py**. From what I can distill from the Qt.io docs, there's no frames per second method that would do away with my approach to scrolling backgrounds, at least for now. 

**December 7** - Renamed **SideWorks** to **ShowWorks**. Did some work on **PathChooser** so it  now works better if no path files are found. Applied the changes to the demos as well. Updated MacOS to **Sonoma**. The **CATransaction sync** problem seems to be gone - there's something else in its place.  It may have the same effect - that is, locking the app.

     Python[4447:75880] WARNING: Secure coding is not enabled for restorable state! 
     Enable secure coding by implementing
     NSApplicationDelegate.applicationSupportsSecureRestorableState: and returning YES.
     

**December 30** - Added **Duration** and **Showtime** to the **Background** widget replacing the **Scale** and **Rotate** controls as I can't remember needing to use them.  The new controls make it possible to make adjustments to the values pulled from the dictionaries in **BkgItem.py**  without having to edit the underlying code. Works for me.  Just remember to save the background in a **.play** file using the **Play Save Button** and not the **Background Save Button**.  

Now that it's easy to make adjustments to the next backgrounds duration settings I think it may be possible revisit my initial suggested formats and just stick with scaling the background to 640 pixels on its short side and letting the long side go - staying close or under a 2:1 or 1:2 ratio.  The 350kb.jpg file size is still recommended unless it's a transparent .png. I should also mention that the values in the three dictionaries were derived based on the either a 1280X640 pixel file or a 1080X640 file.  Your results may vary.

New Video: <https://youtu.be/7cdPFkifbC8>

---
**November 2023**       
A bug fix to the demos scrolling backgrounds and a change to the scrolling default from **Mirrored** to **Continuous**.  The default is set in **BkgMaker.py** as is the **trackers** list used to track and update backgrounds. I also removed the **keyboard commands** in backgrounds used for setting the scrolling direction and the key command to trigger the matte as they're now both in the widget.     
  
And since November 3, additional changes to scrolling backgrounds and two new screen formats. I suggest looking at **StartHere.md** which now has an entry detailing how scrolling currently works and where the numbers in the **screentime** and **moretimes** dictionaries come from and why. It may help explain things. It was originally in **BkgItem** and has been moved and updated.

The **3:2** format now works for scrolling background photo assets that are closer to a **3:2** format by resizing them to **1080X640** rather than the **1280X640** used by the **16:9** format.  Also added, a new widget control, **'Factor'**, that modifies how fast a background moves across the scene and two vertical screen formats. The first is a **2:3** format sized to **600X900 pixels** followed by a **9:16** format sized to **513X912 pixels**, both designed to work on displays of 1080 pixels in height. 

Other than resizing a background to either **1080X640** or **1280X640** the only other requirements are to keep the file sizes under 500K and no duplicate background file names.

Upgrading to Python 3.12 and PyQt6.6 changed the timing in scrolling a bit but it may not mean much in the long run.

New video: <https://youtu.be/aknawo7igVs>

---
**October 2023**        
The 'Save' button in the Backgrounds group will now save only 'flats', full color canvases.
To save a scrolling background you need to save it to a play file - that way you preserve your settings.  I've added another scrolling button, **'Mirroring On/Off/Not Scrollable'**. The default has been Mirroring On from the beginning as I didn't have any pre-made scrolling backgrounds and I liked the mirror effect. I decided now that I can scroll more than one background at a time I should add scrolling without mirroring and see where that goes.

Most of the Halloween demo is not mirrored. I think it should be possible use parallax scrolling backgrounds in dots as long as they've been scaled to **1280X640**, that's all I did for the desert demo section. I've also added some behind the scenes methods to insure I not saving any duplicate backgrounds.  My original method wasn't working as well it should, once a scroller animation starts there will almost always be two backgrounds present, visible or not. 

The Halloween demo also used a random value , 'factor/fact', between .85 - 1.50 by .05 to vary each backgrounds time needed to move one screen width.  It can be found in **BkgWorks.py** in the **'addTracker'** function.  I've commented out the random generator and set the default **factor** to 1.0.  Make sure you have a workable example(s) before commenting it out.

New video: <https://youtu.be/Eu3OqKjtBgw>

Last, here's the url for where I found the scrolling background I used, <https://www.artstation.com>, it was free and a needed visual aid.

---

**September 21 2023**  
About two hours after I posted my last effort to GitHub and YouTube I had a moment of clarity and decided I should try using something like the translate transformation rather than the parent/child method I was currently using in order to link the shadow. I replaced it by using an **offset** variable located in **pixItem**. It seems to be the right choice and without any of the previous issues.

You'll need to **unlink** the shadow before making any **additional** changes for scaling or rotation but not for opacity. I've made this easier by **not closing** the widget when you click on **'UnLink'** - big win.  The shadow is no longer linked, the widget hasn't gone away, the shadow outline now appears and the unlink button now reads **'Link'**.  Make your changes, **Relink** the shadow and you should be good to go.  

There's more.  Added two buttons to the **BackGround** widget, one to set the **background scrolling** left to right, the other right to left, plus a button to open the **Matte** widget. That adds three more keys to the mix, **shift-R** to run anything runnable, **shift-P** to pause and resume it, and **shift-S** to stop - but only if the **Matte** is displayed which requires there's a background present.

Lastly, changes to the **scrolling background** making it possible to have two running at the same time in the same or opposite in directions.

There are three problems I've encountered recently. The first was with **QMessageBox** not displaying correctly in PyQt5.  The second, a known Apple/Python bug [:] **+[CATransaction synchronize] called within transaction**, can cause dots to end abruptly, at least on my M1 Mac running Ventura. The third one, a shell error when running dots on the desktop. They all seem to have started with Ventura.

New video: <https://youtu.be/FZTsYaU3Eiw>

**September 30 2023**   
Fixed a few embarrassing bugs which caused some keys and key combinations
to fail as well as a sure kill lurking in PathWays code. I've also turned off most of the garbage collection as it seems to be connected to an emergent problem when running on the desktop.

---

**August 2023**   
A few more key changes; **'O'** now toggles shadow outlines on and off rather than just off -
**'Shift-O'** now hides shadow outlines. Some bug fixes and a **link** added to shadows that allows the shadow to follow a pixItem when the pixItem is either moved or animated. This works as expected as long as the pixItem hasn't been rotated or scaled.  **Changed - see September and it's video.**
  
    PixSizes = {  ## match up on base filename using 5 characters - sometimes called chars?
        # "apple": (650, 450),  ## see setPixSizes below if you need more to add more chars
        'doral': (215, 215),
    }
    
**No longer necessary**. Scaling up or down can be handled without triggering any issues by editing the **PixSizes** dictionary in **dotsPixWidget.py** and setting the size there rather than using the slider in the pixItem widget as scaling is applied to the pixItem before it hits the canvas.  **No need to watch this video see the next video instead.** Also added a button to the pixItem widget to launch the **Animation Menu** and a slider to the pathMaker widget to change the number of seconds it takes Mr.Ball to complete a circuit around a path. The default is 10 seconds.

New video: <<https://youtu.be/FFn2sq3R3nU>>

Of note: I tried running dots in PyQt5 and ran into a problem with QMessageBox taking up an excessive amount of screen space and no longer being very usable - at least on my Mac.  Too many moving parts to know where to begin.
  
---

**July 2023**   
Renamed dotsShadowWorks.py to dotsShadowWidget.py. Bug fix on Flats.  Updated **Start Here**.

---

**June 2023**       
Just repeating myself. I said in the last video you needed to save a background in a **.play** file in order to run it, **you don't**, programming error. Some small changes to the **demoMenu** and the **sprite scrollPanel**. I was able to add another sprite, clean up some code and remove a few no longer needed screen variables by reducing the size of the **scrollPanel** tiles. 

The **demo .paths** and **Snake photo assets** are now in a separate **demo** directory so as not to clutter things up.  All the **demo .play** files have been replaced by **dotsAbstractBats.py** which also houses a rewrite of **Wings**. That helped to fix the primary issue of being able to pull the wings off as well as another issue - the wings going invisible if the bat did.

Last is the addition of what might be thought of as a digital **Matte** to better show off your efforts. It currently features light grey as the default border color, black and also a photo/image for the matte.  The border sizes run from 5-12-25 pixels and up by 25 pixel increments.  It's also possible to change the a mattes overall ratio to better accommodate wider screen formats.      

I guess I'll be adding some more keys to **Keys.pdf** to cover it. All you need to do to add a matte is hold down the **'opt/alt'** key or it's replacement and click on the background. A 25 pixel border pops up so you can start an animation without interfering with the matte.  Use **'opt/alt' or 'X'** to leave. The **Matte widget** grabs the keyboard and can act as if you had a piece of glass floating over the screen, my humble opinion.  Other keys, **'<'**  and **'>'** to change the border size, **'C'** will change the matte color from light grey to black and back. '**P'** will display a photo image in the matte border and **'R'** will reformat the matte to a wider format.  Feel free to experiment.   

**New video at:** <https://youtu.be/XHc5NGJ86NE>

---


**May 31 2023**      
Trying again.  I came to realize why I had to change directory settings and such.  VSCode needed to start in the src directory and it kept putting me in the old directory. Finally I saw the light and reset the workspace to put me into the correct source directory. Sorry for the confusion - I'm not sure how I set it up in the first place but that was over two years ago. DotsShared,py and DotsQt.py are back to the way they were and so are the automator scripts with the /src addition.


        cd '/users/ml/python/qt5/dots/src'; /usr/local/bin/python3 ./dotsQt.py
        

**May 29 2023**     
~~I needed to edit the paths in dotsShared,py and dotsQt.py once I relocated the *.py files to the /src directory in order to locate the other directories. A problem soon developed and I think it's been resolved.  The following script is how Mac's Automator launches Dots on my Mac. It's probably a good guide as it works for the development script as well.~~

~~cd '/users/ml/python/qt5/dots'~~      
 ~~/usr/local/bin/python3 ./src/dotsQt.py~~  
        
A retraction: I said in the last video you needed to save a background in a .play file in order to run it, you don't. I was wrong - I had shut off that feature by accident it's now restored.
        
**May 28 2023**     
Moved dots*.py to src. I think my GitHub landing page was getting overcrowded and I have a few more files to eventually add.
 
**May 27 2023**     
Renamed dotsDrawsPaths.py to dotsPathEdits.py.  What was I thinking.  

**May 26 2023**        
Moved the Screen Formats Menu to dotsScreens.py and the Demos Menu to dotsSnakes.py. I've also added the appropriate messages to fill-in what I left out earlier.

**May 23 2023**      
Upgraded both PyQt5 and PyQt5 to their latest versions as of the first week of May 2023.  I've also updated to the latest version of Ventura.  Seems there's a bug between Python 3.11 and Ventura.  Here's a sample, it doesn't show on the desktop. I followed some suggested fixes and it seems to cut down on the occurrences but it hasn't gone away.  It also didn't go away with Ventura 13.4.

    **Python[976:11264] +[CATransaction synchronize] called within transaction** 
       
I've also made a few key changes that I should have made in the first place. The **Screens Menu** is now just plain old **'S'** on a blank screen and **'R'** that used to run the **batwing** demo now displays the new **Demos Menu**. In March I added **'Option/Alt R'** to run the **Snakes** demo which is now a selection on the **Demos Menu** so its services are no longer required. Not all demos work across both screens. I'll be removing the ones that don't the next time around. 

There's more, **Scrolling Backgrounds**.  You'll need to get into the code to tune it for your hardware as it's based on magic numbers which will vary from computer to computer.

```
abstract = {  ## used by abstract.jpg and snakes.jpg - based on 1280X640 2:1 - under 1MB
    '1080':  (10.0,  17.4,  17.55),  ## first, next, next-right
    '1280':  (10.0,  18.85, 19.0),
    '1215':  (10.0,  17.4,  17.4),  
    '1440':  (10.0,  18.9,  18.95),
    '1296':  (10.0,  17.45, 17.55),  
    '1536':  (10.0,  18.95, 18.95),
    ' 620':  (10.0,  20.90,   0.0),
    }    
```     
This dictionary is located in **dotsBkgItem.py**, the background screen item.  There are two other dictionaries, one for wider formats, only one entry so far, and one that acts to trigger a new background.  

Scaling the background to a **2:1 ratio, 18:9**, will cover the widest screen format and also leave an out-of-view overage. I call that overage the **runway** as it gets shorter as the background moves.  The shorter the runway the fewer pixels remain before the **runway** goes to zero and the background is no longer covering the full screen as it moves. The moving background is continuously updating its position based on setting the flag below to True - it happens on its own just before the background animation starts. The updated position is used in recalculating the number of remaining out-of-view pixels. The value of **runway** is also used to position backgrounds whose default screen positions are other than (0,0).
  
```
 self.setFlag(QGraphicsPixmapItem.GraphicsItemFlag.ItemSendsScenePositionChanges, False)      
```

There's a complimentary variable to **runway** which I've named **showtime**. It's the number in pixels used to **trigger** a new background and animation when matched by the remaining number of hidden pixels. It's was easier for me to count pixels then compute a trigger in milliseconds.


 **Showtime** can vary based on the direction the background is moving and also what the animation is consuming in resources. For example, **showtime** for **snakes** is **10**,  **scrolling** a background to the **left**  is **4** and **scrolling** a background to the  **right** is **15** on my MAC. **Showtime** controls how all the backgrounds other than the first background line up. Too large a setting will cause them to gap while too small a setting will cause them to overlap. The setting that works the best has one background following the other seamlessly. The **showtime** values don't appear to change as the screen formats change. 

I strongly recommend getting **showtime** settled first as well as keeping the background size **under 1MB** and saving it as a **.jpg**. It's also a good idea to choose a background that's not overwhelmed with detail as too much detail can cause the background to scroll slowly.  One other thing, these's no need to recreate all of the format settings to get this working, just pick one screen format and see about getting the abstract.jpg to scroll smoothly.  
    
The first column values are all 10.0. **Ten** times the screen width or height translates to how many **milliseconds** the first background's **duration** is set - the time it takes to scroll the background past the edge of the screen. I did that to eliminate one other variable to fuss with, one I could return to once I had everything running. The second column sets the **duration** for all the backgrounds other than the first. The same considerations for **showtime** apply here as well.  Too big a value and the backgrounds will run slow and will gap between the first background and the next.  Too small a value and the next background will overlap the first as they're both moving across the screen in the same direction. The third column is for scrolling left to right, the same stuff applies. Eliminating gaps and overlaps should result in a possible 'Rorschach' like image as I flop alternate backgrounds.

There's no handy scrolling widget but it's easy to set the direction by first holding down either the left or right arrow key and clicking on a background.  if the background image's ratio is **2:1** or  greater you'll get a message confirming the direction you've chosen, otherwise it won't work.  The next step is to save it with the **play** save button and not the **background** save button. Animations can only be run from a **play** file which is why I chose to write the scrolling routine as I did so it would play nice with the other animations in being able to **run**, **pause, resume**, and **stop** using the app play buttons.

**New video at:** <https://youtu.be/E-1Mzau2KBw>
        
**Further Notes:**     
The cloud from my video isn't included - I'm sorry to disappoint you.  But here is some data about it that might be useful.  It's based on a 5MB .tiff, some 5000 pixels in width. I scaled it down
to 1500X500 pixels, res'd it down to just over 250KB and saved it as a .jpg.
 
        
---

**March**   
This months **bonus**; **page up** and **page down** keys on the scrolling sprite panel by entering **Option/Alt**  plus the **Up/Down Arrow** keys. Also, **one tile Up** and **one tile down** with the Apple Command key/Windows Control key plus the **Up/Down Arrow** keys. Also, with enough sprites, if a partial tile is showing it will scroll down till it's fully visible.

I've updated two of the **3:2** screens so their height now matches the height of two of the **16:9** screens, eliminating the 1350 and 1432,  which makes maintaining the **3:2** much easier. Sorry for the confusion again, but this is what happens when you don't have a clear plan. I've also revised some of the changes from **February** to reflect the current screens sizes - many of the earlier changes still hold.
  
| key   | format |
|:---- |:-----------:|
| 1080 | 1080X720 - 3:2|
| 1280 | 1280X720 - 16:9 |
| 1215 | 1215X810 - 3:2 |
| 1440 | 1440X810 - 16:9 |
| 1296 | 1296X864 - 3:2 |
| 1536 | 1536X864 - 16:9 |
| 620  | 620X1102 - 9:16|

Also, there's a new demo of sorts which I call **'Snakes'** - though they're more of a cross between a woolly-bear and something like an aquatic snake.  It's accessed by entering an **Option/Alt R**. The **pause, resume,** and **stop** play keys work and you can re-run it by entering **'R'** once it's stopped.  There's no **play** file to save as it's all code except for the three cactus images.
I also fixed the sometime problem of saving path files to the wrong directory. Dots still runs in 5.17, look for the necessary edits below. 
A new video: <https://youtu.be/hFfXc0H2oZM>.

---

**February 23 2023**      
Added a **1440-16:9** format plus some cosmetic code fixes.  See the revised **02/10/2023** entry for more about screen formats. See **Even More** for updates to **paths** and **widgets** after the following **'New Screen Formats'** entry.  There are also two videos.


**February 10 2023**  
Added some **New Screen Formats** and sizes made accessible by entering **Shift-S** to bring up the **Screen Formats menu**. What happens next depends on your computers display. Worse case the selected size is wider than the number of pixels your computer can display and outside of the software limits to detect it. The result would have the app overflow the edges of your screen making **dots** possibly unusable. I make a point of this in the video by explaining how the position of the dock can effect whether the program interprets the screen size correctly. The dock knocks off around 50 pixels from the useable display width or height based on where it's positioned - that's on my Mac. Results will vary depending on your hardware, see the video for a further examples.         

This table represents the **screens** dictionary in **dotsScreens.py** used to build the **Screen Formats menu** and everything else that affects the screen sizes and layouts.  The numbers in the **key** column are the widths associated with the format.

If there's a particular format you rather have as the default other than 1080, you can easily write a simple shell script to manage that by adding a key value as in the example below. Mistakes or nothing added default to the 1080 format. Additionally
each screen format has it's own demo play and path file identified by **'demo-'**
followed by the the format key, ie., demo-1440.play, demo-1440.path. Entering **R** or clicking on the **Run** button will run it.

     % python3 ./dotsQt.py 1440       
     
**February 10 2023 - continued**  
Removed the **VHX** pixel ruler **Shift-V** start key as I was having some difficulty in getting it to run from my desktop **dotsQt app**. The simple solution was to add the **VHX** desktop app to the dock/taskbar.
Also, just after I recorded the accompanying video I decided to try and shave off some pixels from the scrollPanel by cutting back on the width of the image tile and in the sliderPanel, reducing the font size.  The result is the two panels in the video are slightly wider and the tiles in scrollPanel less square from what you would see when running dots. Lastly, I'm running Python and friends in **Rosetta** and have no complaints, especially when it comes to launching dots, and particularly when it's importing numpy and open-cv.  New video at: <https://youtu.be/-mpV2f8Qj6w>


**February 10 2023 - Even More**  
Since I posted the changes for **'new screen formats'** I've a made few more adjustments. The first being, addressing what would happen if the **'demo-' path** file was missing?  The result, the bats will be the only moving screen items, dots wouldn't crash. The second change has to do  with ensuring the bats or any other screen item following a path can cover the canvas width and height as the 1080 format is currently the source of all of the **'non-demo paths'.** For that I added two more variables , **'scaleX', 'scaleY'** to scale up or down paths based on the 1080 screen format, its' **scale..** settings defaulting to **1.0, 1.0**, essentially, do nothing, unlike the other screen formats. Paths beginning  with **'demo-'** aren't effected. The third and last change, keeping the **pixItem** and **shadow widgets** closer to their source even if the screen format shifts together with changes to the **background** and **pathMaker widgets** so they appear in a fixed starting location regardless of the format or screen size. See the **'widget' and 'bkgrnd'** variables/keys and the following video. <https://youtu.be/2iqnlGBLCso>

---
                          
**January 2023**       
A few bug fixes and mostly trying to clarify my code by clearing some naming issues.


---   
**December 2022**      
Added a few more widgets, one to **backGrounds** to replace the sliders originally located on the right hand panel - the space now extends the **keys menu/list**.  I've also added a widget to **pathMaker** to give easy access to the major path functions, files, edit, delete, new path, and waypoints. Also in pathMaker the **W** key that toggled **wayPoints** on and off has been replaced by the **shift-W** combination as to not interfere with the **W** key now used to clear widgets. Video: <https://youtu.be/9i8w6DsY1Ys>

Repeating myself a bit, to run **Shadows** requires an easy edit to **dotsPixItem.py** by commenting on and off two lines near the top of the file. **Open-cv** and **numpy** are required to run both **Shadows** and **SpriteMaker**. 

```
# from dotsShadowMaker    import ShadowMaker  ## add shadows
from dotsShadow_Dummy    import ShadowMaker  ## turns off shadows

```

**Other Stuff:** **VHX** now expands and contracts evenly end to end. Though I didn't demo it, you can now delete paths directly from **PathChooser** by holding down the delete key and clicking on the path. Also, see **SpriteMaker.md** for the latest news, especially if you own a later model **iPhone**.         

**Lastly**, there's sort of an easter egg, real easy to spot, in **dotsQt.py**.

---

**November 2022**      
Renamed **dotsDropCanvas** to **dotsStoryBoard**, **dotsBkgItem** to **dotsBkgMaker**. The **StoryBoard** change affects the file name while continuing to maintain the reference thru **.canvas**.  **BkgMaker** goes a little deeper with both file and reference changes - though not many. 

---

**October 2022**        
**Dots** updated to **PyQt 6.4**, **PyQt5.17** and **Python 3.11**. 
**Dots** doesn't run in **PyQt5** but **VHX** and **SpriteMaker** can with minor edits.

Some additions and updates to **Shadows**. There's a new button added to the  shadow widget for flopping the shadow, also known as a horizontal flip. Along with that the screen-item's scaling and rotational properties are now applied to the shadow when created.  Some new keys and one update.  The **shift-W** key that cleared widgets is now **W**, no-shift. Added keys are the **O** key to clear shadow outlines and the **shift-H** key which clears widgets, hides select boxes, outlines, and pixitems - leaving only the shadows. It's also a toggle and entering it again restores all except the widgets. **open-cv** and **numpy** are required to run **Shadows** and **SpriteMaker**. Latest video:<https://youtu.be/CLOVUHtD-Ts>

---

**September 2022**  
Minor edits to widgets and sliders, mostly for scaling. 

A **reminder** for edits going from 6.3 to 5.16. In **dotsControlView.py** change e.position() to e.pos(). For the rest change e.globalPos() to e.globalPos(), plus of course, PyQt5 to PyQt5. Going the other way, in dotsDropCanvas.py leave globalPos alone - doesn't like it otherwise.  

---

**July 2022**     
See **SpriteMaker.md** for current changes as I'm breaking **SpriteMaker** out of **dots**.  It's still part of the package as it shares two folders which can be relocated. It's also possible to run **SpriteMaker** in **PyQt5.3.1** and **PyQt5** with some minor edits. Latest video:
<https://youtu.be/bGYBj_bjEJU>


**Good News!!!** No more **qt-warnings** - all that was required was having the right attribute set, fortunately someone at Qt came up with the fix.  Also, it seems to only effect Mac laptop users who don't use a mouse like me.  Video at: <https://youtu.be/NjMg-95ecgw>

---

**June 2022**  
Some cosmetic changes to the right-click widgets. Also, I finally was able to file a bug report with Qt about the pointer.dispatch warnings. It's in their work queue.  Maybe by the next release it will have been taken care of. Remember, you can always use a mouse if the warnings bother you. They're not visible running dots from your desktop.


------

**May 2022**  
A few small dumb bug fixes, I'm sorry for any problems they may have caused. I've added a sprite-maker, **SpriteMaker.py**, currently standalone as it requires **cv2** and **numpy**. I decided to leave it outside of dots for the present, however it does rely on dotsQt for some data, functions, and directories(folders), so it's not totally standalone. A good deal of its code is based on pathMaker, including being able to add or delete points so it may prove familiar.
See the demo: <https://youtu.be/sySmphW7bYA>

As of April dots was updated to **PyQt5.3** and **Python 3.10.4**. If you're on a Mac laptop running either Big Sur or Monterey and you _*_**don't**_*_ use a mouse there's good change you'll see this warning
many times.


    qt.pointer.dispatch: delivering touch release to same window QWindow(0x0) not QWidgetWindow(0x7f888e691040, name="CasterClassWindow")
    qt.pointer.dispatch: skipping QEventPoint(id=1 ts=0 pos=0,0 scn=789.445,580.564 gbl=789.445,580.564 Released ellipse=(1x1 ∡ 0) vel=0,0 press=-789.445,-580.564 last=-789.445,-580.564 Δ 789.445,580.564) : no target window

The easiest way to make it go away is to use a mouse. Pretty sure this is a qt bug as another Mac user has it as well.  You might want to let Qt know if you experience it. I'm going to that as soon as I finish posting the latest to GitHub. The warning also appears running PyQt5.

---

**April 2022**  
DotsQt has been updated to **PyQt5.3** and **Python 3.10.4**.

I also made some additions that aren't in the video, mainly to do with editing in pathMaker and centering backgrounds.  The big new stuff follows.
  
I've added shadow emulation to the mix but have it turned off as some folks may not share my interests in shadows and having it on adds 10-12 seconds to dots' startup time which may not be a great first-time user experience.  The two examples below give you the file names and snapshots of what code needs to tweaked inorder to have shadows working.  Comment one line off, uncomment the other line on. Save the files and restart dots. Next load shadowdemo.play and you should have 8 screen items and 8 shadows appearing as in the video. The time can vary but on my 6 year old Mac it's taking around 4 seconds for the shadows to appear once the screen items are up.  I'm using asyncio to restore shadows which has help to make the process 2 to 3 times faster then my first attempts. **cv2 and numpy are required** in order to add shadows.

#### dotsPixItem.py

```
# from dotsShadowMaker    import ShadowMaker  ## add shadows
from dotsShadow_Dummy    import ShadowMaker  ## turns off shadows

```
##### dotsSideShow.py

```
# from dotsShadowWorks    import Shadow  ## adds shadows
from dotsShadow_Dummy    import Shadow  ## turns off shadows

```
To create a shadow right-mouse click on a screen item and click on the top button labeled 'Shadow' which appears on the pixItem widget. This will work if there are no screen items selected.  See the keys.pdf for more on right-mouse click usage. If you right-mouse click on the shadow it's widget will appear.  I've colored the widgets yellow for pixItems and blue for the shadows to more easily tell them apart. There's only shadow per pixItem and deleting a pixItem deletes it's shadow.  You can't add shadows to frames or bats and you can't add animations to shadows. **Shift-W** will clear all widgets rather than closing them one at a time.  

I added a few lines to dotsSideShow.py that can output the keys and values of a play file as it's loaded and format it for csv.  There's a shadowdemo.csv in the play folder of the output to view in your default spreadsheet app, makes it more readable. Also added a mouse-over tag to alert you if a pixItem is locked. Beats wondering why you can't move it. Lastly, the bat-wing has been replaced with the actual screen bat. Yet another video: <https://youtu.be/rbFCvU9_IUs>

---

**March 2022**  
I'm pretty sure **castShadow4.py**, is the last of the shadow apps. It requires both **numpy** and **cv2.** I didn't bother to demo **castShadow3.py** as it was more of an interim process. These two files and the other **'shadow'** files starting with **shadow.py** have been moved to their own folder, **dots/shadows**.  Thanks to Stack Over Flow for rounded corners and borders.  Latest video: <https://youtu.be/yqCDZHhBBww>

---

**February 28 2022**  
Replaced **PIL** with **cv2**.  Still runs slow from a dead start but one less library to load.  Changes to insure only .pngs get loaded with the **Files** button.

**February 22 2022**   
 **cast_shadow2.py**, another cast shadow emulator. This one uses points rather than pixels to create a shadow - as a result I updated ***outline*.py** to display a larger image, I also set the point limit up to 350. It didn't help the shadow look any better, too edgy, but a good learning experience, more to share. It works best with apple.png - cv2 and numpy required.
Video at: <https://youtu.be/eAsH9412Bww>

**February 14 2022**  
One more stand-alone app, **cast_shadow.py**, a cast shadow emulator.
Requires, PIL, cv2, and numpy - consequently it takes a while to start when first run but it's worth it. My opinion. Another new video: <https://youtu.be/1VWjhypf0xk>

---

**January 2022**        
Yet another stand-alone app, **outline.py**. Combines Pygame **(required)** and PyQt as a way to outline a transparent .png and save the result as a SVG file.  This is a rewrite of the my pygame original of 3-4 years ago. It also features a SVG viewer. New video: <https://youtu.be/leTFR89YxA4>
  
--- 
   
**December 2021**    
Added another stand-alone app, **shadow.py**, a PyQt dropshadow visualizer. It's either run from the command line or thru an editor. It's written to work with transparent .png and .jpg files while also as a template for future such apps. Another new video. <https://youtu.be/V-kkzuURsjg>

I've added two new functions/keys to editing a path in pathMaker.
**L** in **edit** changes the cursor to a crosshair to let you know that things have changed. Holding down the mouse button while moving the mouse draws a closed shape to either select or unselect selected pointItems. Once selected you can use the arrow keys to move the selected points or using the other new key, **shift-D**, to delete them.  Lastly, you can easily move between **editing points** and **waypoints** and and not lose any points you previously selected in **edit** by toggling between **E** and **W** or **W** to **E**.  New video: <https://youtu.be/AMTV3umYyuc>

Additionally, some key reassignments in dropCanvas. I replaced **{/}** for rotating a sprite 45 degrees with **[/]** to match the same command in pathMaker. I also reassigned the keys that increment or decrement a sprite's **ZValue** back to front position. A **comma** sets a sprite back one **ZValue** and **period** up one value.  The four keys that are used to change a sprites **ZValue** are much closer together now. Big Win.

---

**November 2021**  
Added a right-mouse click to dropCanvas to trigger the **play** load dialog and to pathMaker to trigger **path chooser**.  Added a path edit function to pathMaker. Entering **E** after choosing a path allows you move, delete, or add a point and also re-distribute or half the number of points that make up the path. Some of these functions are also in wayPoints but not the ability to move individual points. Entering **W** from **edit** will put you into wayPoints and conversely **E** in **wayPoints** drops you into edit.  More work on bat-wings. They're now easier to select and move by clicking anywhere on the bats body but not the wings. Added **Shift U** to unlock all screen items in dropCanvas.

---

**October 2021**   
I've done some more work on wings and have some observations concerning the tendency for them to drift when stopped. The only differences I can see is using or not using the file chooser somehow affects the reprise animation for the wings screen objects.  

---

**September 2021**      
**Bonus...**  I've added a screen pixel ruler, **vhx.py** to the mix.  It runs both in Dots and on my Mac as a desktop widget - **vhx.app**, created using the MacOS Automator, the same utility that lets me run Dots as a desktop app. **Note:** Also on my Mac, **vhx.py** only runs in Dots when in VSCode, otherwise you can run it from the command line. This finally replaces my JavaFx version. See **keys.pdf** for updates. New video:  <https://youtu.be/98m-fNB16-w> 

**Runs on Linux.**
I wanted to see what it would take to set up a VM, a virtual machine, and run dots in Ubuntu 20.4 Linux. So I used VirtualBox, as recommended by Martin Fitzpatrick, as the VM of choice. After downloading and installing Ubuntu I gradually came to realize that no matter how many more times I downloaded and installed PyQt it was going to land in the python3.8 directory.  So I ran Dots in python3.8 with no problems other than not having dots displayed full size and having to use the control key in place of the Mac command key. I probably spent half my time with this project in the VM trying to find the menu bar which had disappeared - not an uncommon problem. I was finally able to resize the linux window to pretty much my Mac view and by setting the scaled setting to 200% dots opened up to the same size as I run it in MacOS though it could use a few small 10-15 pixels tweaks to reposition the inner side panels.  **Done.**

See **keys.pdf** for the current key assignments and hopefully some clarity. I added a **45 degree** toggle to pathMaker and changed the **half path** function to evenly distribute the new points. It looks better that way, uses less data though it may alter the path slightly. In dropCanvas, selecting screen objects will now be outlined by an actually visible lime green boundingRect. Lastly, I posted a remake of the last video I created in DotsJavaFx, **Tableau 2018**, recreated now in DotsQt as **Tableau 2021**, which was sort of the idea and why I spent the last two years writing in PyQt. I've included the code for wings 
in DotsSideCar. Two videos follow, **Tableau 2021** <https://youtu.be/h70MO0V7CNw> and **DotsQt Wings** <https://youtu.be/HtOaDZfeCzg>

---

**August 2021**  
The annoyance is no more. It's taken a while and the fix was easier to apply once I had isolated pathMaker from the rest of dots. The solution bothers me some - otherwise an interesting programming challenge.  Moving on, more key changes and additions.  I've moved the **-/= scale Y** keys to **;** and **'** to line up with **scale X :/"**.  The old **-/= scale Y** keys are now rotate **-/+15** degrees.  Also, the highest positioned pixItem by zValue is now tagged in yellow if you show tags by pressing **T**. The latest video. <https://youtu.be/cBvLJh02LgQ>

---
   
**July 2021**	      
Changed, holding down the **space-bar** and a **left-mouse click** will show the pixItem tag.  **T** still displays all the tags and a **shift-T** will display the tags of everything that's been **selected**.  I've also added three methods to lock and unlock pixItem screen positions. The first, **shift-L** works to toggle **selected pixItems** locked or unlocked. The second method, **shift-R**, locks **all pixItems**. The last method, **apostrophe** and a **mouse-click** toggles individual pixItems. You will need to save the changes for them to take effect. There's a new file, as of August, **dotsPathEdits**, that isolates the code that draws the path and displays pointItems. The annoyance still persists. Still working on it.

---

**June 2021**  
Decided to change things around again and reassigned some keys from February changes. In dropCanvas **'R'**, for run, replaces **'P'** for play. Typing **'R'** on a blank screen will run the demo or any play file you've set in dotsShared under 'runThis'. **'P'** will toggle paths replacing **'O'** - from February again. In pathMaker **'P'**, under wayPoint to show pointItems, has been replaced with **'V'** to view pointItems. Changed status-bar color. No video. The annoyance still persists.  Still working on it.

---

**April 2021**  
Changed the single zValue keys to **'['** and **']'** as the **option-click** key was conflicting with the **option-double click**.  Added a display for a single **ztag** when right-mouse clicking over a pixItem. Changed the **single-click** to **enter/return** to eliminate any accidental or unnecessary movement back to front. Reduced the screen width of dots and added one more sprite selection to the scrollPanel. Blocked any mouse actions to a pixItem while running an animation - this will prevent any screen items from getting lost. The **'C-key** can quit pathMaker if the screen is empty and no longer requires a click on the pathMaker button to do so. See dotsDropCanvas.py starting at line 96 for a fuller explanation of what I call an annoyance.
Video at: <https://youtu.be/AI1E8hszBbk>

---

**March 2021**  
Added the **Color** button to launch a color picker *widget. A color can be saved to the backgrounds directory as a named file that ends in **'.bkg'**, this allows it to be recalled and added to a play file as a regular background object. The expected color token is a hex string - **#FFFFFF**, there is no saved image file. Also added the pixItems zValue to tags and keys to send a pixItem back one zValue using **option-click** or forward one zValue using **command-click**. Frames are now a special case sprite rather than a background item.  DropCanvas now 1080X720 pixels.  See Video: <https://youtu.be/yUzqY7p9X3I>

---

**February 2021**       
Added the **'O'** key to the main window to toggle the paths prior to running animations as the **'P'** is now the **play** hot-key. Both keys can toggle the paths display once the animations are running. Also updated the parent window from a QGroupBox widget to QMainWindow adding QDockWidgets, a CentralWidget and a statusBar.  Currently running in Python 3.9.2 and PyQt 5.15.3 on a Mac, OSX  10.14.6.  QFileDialog in native mode no longer lets the user delete files. 

---

**December 2020**       
Added the **'L','P','S'** keys to dropCanvas to Load, Play, and Stop animations, same as the buttons - also reinstated **'C'** to clear the screen in dropCanvas. Clicking on the clear button will close pathMaker and as well as clicking on the pathMaker button if it's green. The **'C'** key is also used in pathMaker to center a path.

The **'P'** key still toggles paths but only after play begins. It's either that or start play and immediately show the paths. In wayPoints, under pathMaker, I've added another **'P'**  key that toggles the points used to draw the path. If you mouse over a point a yellow tag with the points x,y value, percent, and index will appear - mouse away to clear it. 	

The method used to calculate percents has changed. The old method was based on a fixed percentage which returned a point value position along the path but not necessarily an actual point, especially if the total number of points wasn't evenly divisible by 10. There's a fix for that if you desire an actual 10% correspondence. Mouse over a point to display the tag, hold down the delete key and click to **delete** the point or option click on it to **add** a new point midway from the point you're on to the next point down the path. Either approach will update the path and the percents.

---

**November 2020**  
Added **'P'** key to toggle paths if found in a play file or if assigned when running and the **'K'** key to toggle the help keyList from dropCanvas to pathMaker.  Added a new **button** for pathMaker functions.  Reassigned some dropKeys to match up with similar functions in pathMaker and pixItems. Added **'R'** key to run the animation path demo. It's looks a little odd when it starts but the end result matches the original. It required a few work arounds to get the effect I was after.   
  
Use the **'!'** key in **pathMaker** to reduce the path points size. I found that around 200 points should be sufficient in most cases. Also, you can use the snapshot button to record the waypoint tags and paths, plus any background. See video: <https://youtu.be/kalDltrQkWs>

---

**September 2020**   
Added the play, pause/resume and stop buttons to run animations. Added **paths** to animations.  Added a right-click **context menu** for adding animations to screen selections.  

Added **tags** to show a screen items current animation. After selecting an animation you can type 'T' to toggle the tags on and off. Tags will be orange initially if there are no animations running.  Once running and if set to Random, tags will appear green and display the animation that was randomly assigned. The **context menu** only works if something is selected, even to clear **tags**. A video showing some basic animations and how to add them to a screen object - pixitem. <https://youtu.be/SHDmcySukGg>

---

**August 2020**  
Added two new buttons. The save button maps the canvas items, pixItems and background to a Json file written to the ./plays directory as a .play file.  The load button reconstructs the saved canvas layout from the named .play file. Changed delete from the shift key to the actual delete key. Seems it shows up as a backspace key on some installs which is why I may not have used it earlier. Video to illustrate the save and load functions. <https://youtu.be/RPwEjgAcITk> 

---
 
**June 2020**  
Initial posting followed by minor bug fixes and fussy changes. The original video that illustrates some of the features of this app. <https://youtu.be/rd4LtR88UjE> 