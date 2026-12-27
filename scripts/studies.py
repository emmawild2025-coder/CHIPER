"""Generate rotation views and lighting studies independently of the timeline."""
from passenger import *
import sys
def turn(out,preview):
    out.mkdir(exist_ok=True,parents=True)
    s=setup(out,6)
    root=ob('Turntable');passenger(root,'study')
    box(None,(0,1.8,0),(9,.1,9),'ECD6BC')
    for f,angle in enumerate([0,45,90,180,0,-18]):
        key(root,f,r=(0,0,angle))
    camera('Study',None,0,[(0,(0,-3.3,.03),(0,0,-.045),2.02,0),(3,(0,-3.3,.03),(0,0,-.045),2.02,0)],0)
    camera('Detail',None,4,[(4,(0,-1.15,.66),(0,-.02,.626),.61,0)],0)
    s.render.resolution_percentage=42 if preview else 100
    s.eevee.taa_render_samples=4 if preview else 10
    s.render.filepath=str(out/'pose-##')
    bpy.ops.render.render(animation=True)
    sheet=Image.new('RGB',(1080*4,1920),'#ECD6BC')
    for i in range(4):sheet.paste(Image.open(out/f'pose-{i+1:02}.png').resize((1080,1920)),(i*1080,0))
    sheet.resize((1000,444)).save(out/'sheet-preview.jpg',quality=95)
    sheet.save(out/'turnaround.png')
    if not preview:bpy.ops.wm.save_as_mainfile(filepath=str(out/'Passenger.blend'),compress=True)
if __name__=='__main__':turn(Path(sys.argv[1]).resolve(),'--preview' in sys.argv)
