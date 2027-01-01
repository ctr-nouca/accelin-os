"""Generate standalone described audio using FFmpeg with the Flite SLT voice."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from subprocess import run, PIPE
from tempfile import TemporaryDirectory
import sys

notes={
'session':[
 (0,'Accelin development preview. A boot menu lists operating systems. Screen actions and reader speech sometimes occur at different times.'),
 (10,'A globe appears above mountains at sunrise.'),
 (45,'Desktop icons line the left edge. Workspace buttons run along the bottom.'),
 (92,'An applications menu opens at the lower left.'),
 (136,'Search results appear in a browser window. The address bar is masked.'),
 (180,'A cookie preferences dialog covers part of the article. The reader continues speaking.'),
 (329,'A white document fills the Writer window. Text appears near the top.'),
 (374,'The desktop returns. Calc opens a grid of cells.'),
 (403,'The first two cells in the row contain one hundred and two hundred.'),
 (421,'The first row shows three hundred in the third cell.'),
 (436,'A dialog appears over the spreadsheet.'),
 (595,'The desktop returns with the launcher in the lower left.'),
 (625,'A gallery of presentation templates fills the center of the window.'),
 (639,'The slide has a title box above a second text area.'),
 (704,'The recording hides the document dialog.'),
 (773,'Desktop icons and the taskbar reappear. There is a pause before the final commands.')],
'boot':[(0,'A graphical boot menu lists three operating systems. The highlighted choice changes as the arrow keys move.'),(9,'A glowing globe appears over mountain peaks at sunrise.'),(23,'A sign in panel opens. The password characters are hidden.')],
'desktop':[(0,'The desktop has a mountain wallpaper, icons on the left and a taskbar along the bottom.'),(9,'The user switches between four workspaces.'),(52,'The applications menu opens from the lower left. The user opens Internet and selects a browser.')],
'writer':[(0,'In Libre Office Writer, the user types on a white page. The first sentence reads, This is an example of typing.'),(8.6,'The insertion point moves to the next line. Listen for the second sentence.'),(22,'The user leaves the document. The recording includes a save prompt and speech from the browser.')],
'calc':[(0,'In Libre Office Calc, the selection moves along the first row.'),(7,'The user enters one hundred in A one, then two hundred in B one.'),(22,'The user types a formula in C one to add the two cells.'),(37,'The first row shows one hundred, two hundred, and three hundred.'),(46,'A save prompt follows. The user returns to the desktop.')],
'impress':[(0,'The user starts Libre Office Impress. A gallery of slide templates appears.'),(21,'The title slide has empty areas for a title and text.'),(33.7,'A panel on the right shows slide layouts.')],
'magnifier':[(0,'The magnifier is off. Zoom is set to one hundred and fifty percent. Press Space. The settings panel grows and the checkbox has focus. Press Tab, then Down Arrow. At two hundred percent the panel almost fills the screen. Press Shift Tab, then Space. Normal view returns and the zoom setting is retained.')],
'high-contrast':[(0,'In Quick Access, the high contrast box is empty. Press Space to preview. The panels turn black. White borders outline the controls. A confirmation dialog appears. Press Tab to reach Keep Appearance. Press Enter. The checkbox is now checked and the new appearance is saved.')],
'reading':[(0,'The text editor shows a sample library schedule. Press Super, Shift and Up Arrow together twice. The text grows. The ends of long lines move out of view. As Down Arrow moves the cursor through the schedule, the enlarged view follows. Press Super and Escape together to restore the whole desktop.')]}
notes['overview']=notes['boot']+[(41,notes['desktop'][2][1]),(52,notes['calc'][1][1]),(68,notes['calc'][2][1]),(83,notes['calc'][3][1])]
notes['demonstration']=[(0,notes['boot'][0][1]),(8.9,notes['boot'][1][1]),(16,notes['boot'][2][1]),(30,notes['desktop'][1][1]),(67,notes['desktop'][2][1]),(79.65,notes['writer'][0][1]),(88.7,notes['writer'][1][1]),(111.4,notes['calc'][0][1]),(117,notes['calc'][1][1]),(130.8,notes['calc'][2][1]),(142.8,notes['calc'][3][1]),(158.5,notes['impress'][0][1]),(173,notes['impress'][1][1]),(184.4,notes['impress'][2][1])]
base=Path('docs/demos')
out=base/'accessible'
silent={'magnifier','high-contrast','reading'}
def ff(*args,pcm=None):
    return run(['ffmpeg','-loglevel','error','-y',*args],input=pcm,stdout=PIPE,check=True).stdout

def build(key):
    with TemporaryDirectory() as directory:
        pcm=['-ar','24000','-ac','1','-f','s16le','pipe:1']
        raw=b'' if key in silent else ff('-i',str(base/(key+'.mp4')),'-vn',*pcm)
        # Insert speech into pauses. No original samples are overwritten.
        chunks=[]
        prev=0

        for sec,script in notes[key]:
            cut=int(sec*24000)*2
            if cut:
                # Find a quiet 60 ms window within 0.75 s of the chapter.
                candidates=range(cut-36000,cut+36001,480)
                def level(i):
                    return max(abs(v) for v in memoryview(raw[i-1440:i+1440]).cast('h'))
                cut=min(candidates,key=lambda i:(level(i),abs(i-cut)))
                if level(cut)>500:
                    print('Review cut',key,sec,level(cut))
            voice=ff('-f','lavfi','-i',f"flite=voice=slt:text='{script}'",'-af','loudnorm=I=-19:TP=-3:LRA=7',*pcm)
            chunks.extend([raw[prev:cut],bytes(14400),voice,bytes(16800)])
            prev=cut

        chunks.append(raw[prev:])
        target=Path(directory)/(key+'.m4a')
        ff('-f','s16le','-ar','24000','-ac','1','-i','pipe:0','-c:a','aac','-b:a','64k','-movflags','+faststart',str(target),pcm=b''.join(chunks))
        (out/target.name).write_bytes(target.read_bytes())
        print(key,len(target.read_bytes()),flush=True)

if __name__=='__main__':
    out.mkdir(exist_ok=True)
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(build,sys.argv[1:] or notes))
