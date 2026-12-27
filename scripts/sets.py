"""Two practical sets with depth layers, graphic atmosphere and patterned surfaces."""
from studio import *
from scipy.ndimage import zoom, gaussian_filter
def mural(river):
    # Generate a multi-scale painted sky with a broken cloud terminator.
    r=np.random.default_rng(952);H,W=2048,1792
    y,x=np.mgrid[0:H,0:W].astype('f');x=x/W;y=y/H
    def noise(u,v):return zoom(r.normal(size=(v,u)).astype('f'),(H/v,W/u),order=1)
    field=sum(noise(i,i*2)*i**(-.62) for i in [6,12,24,48,96,192,384,768])
    t=y+.16*field
    grad=['142344','384672','B47678','FFAC70','FAD69C','688398','233B54'] if not river else ['112536','204A53','4F7770','FFBC74','FFE098','5C9582','335862']
    def ramp(t,cs,pos):
        return np.stack([np.interp(t,pos,[bytes.fromhex(c)[i] for c in cs]).astype('f') for i in range(3)],2)
    sky=ramp(t,grad,[0,.24,.39,.455,.54,.66,1])
    if not river:
        for i in range(3):
            f=np.roll(field,(i*760,210*i),axis=(0,1))+np.abs(y-.49)*(1.6+i*.6)
            cloud=ramp(f,['FFDEAE','D28C79','695973','364469','212D50'],[.23,.25,.32,.49,.8])
            sky=np.where((f>.23+i*.097)[:,:,None],cloud*(1-i*.11),sky)
    radius=np.sqrt((x-.445)**2+(y-.462)**2)
    sky+=np.exp(-radius[:,:,None]*19)*np.array([180,105,51])
    sky[radius<.013]=[255,251,206]
    sky+=r.normal(0,2,(H,W,1))
    return sky
def chair(p):
    blue=cel('487378','23384F');frame=cel('9F9890','474664')
    box(p,(0,.19,.25),(.565,.177,.902),blue,(-5,0,0),.064,.003,'Seat back')
    box(p,(0,.17,.57),(.547,.24,.233),blue,(-5,0,0),.063,.003,'Head support')
    box(p,(0,.11,.606),(.486,.145,.16),cel('D6AF90','977579'),(-5,0,0),.026,.0018,'Linen')
    box(p,(0,-.116,-.161),(.544,.541,.134),blue,bevel=.05,line=.0025)
    box(p,(0,-.107,-.24),(.534,.478,.041),frame,line=.001)
    for s in (-1,1):
        for y in (.057,-.268):
            stroke(p,[(s*.2,y,-.217),(s*.2,y-.05,-.507)],.018,frame,line=.002)
        box(p,(s*.263,-.128,-.091),(.032,.341,.28),frame,bevel=.013,line=.002)
        box(p,(s*.265,-.118,.07),(.06,.497,.056),'26213B',bevel=.019,line=.002)
        for j in range(5):
            box(p,(s*(.074+j*.036),.098,.25),(.004,.004,.293),'1B2F44',(-5,0,0))
        stroke(p,[(s*.246,-.022,-.067),(s*.139,-.132,.038),(0,-.156,.027)],.031,'282038',line=.002,aspect=.28,axis=(0,0,1))
    box(p,(0,-.17,.029),(.097,.024,.066),frame,bevel=.009,line=.002)
    box(p,(0,-.184,.029),(.055,.007,.031),'302237')
def aircraft(p):
    fuselage=cel('E0C1AB','615878',.16)
    q=ob('Propeller plane',p,(0,6,2))
    oval(q,B,(2.21,.32,.349),fuselage,.014,n=48)
    oval(q,(.99,.018,.036),(1.24,.317,.295),fuselage,.009,n=32)
    oval(q,(-1.69,-.177,.075),(.28,.063,.133),'172342',.01)
    stroke(q,[(-1.69,-.213,-.08),(-.83,-.299,-.09),(.31,-.328,-.08),(1.4,-.23,-.054),(2,-.145,0)],.034,'943537',line=.005)
    for i in range(11):
        x=-1.24+i*.23
        oval(q,(x,-.317*sqrt(1-(x/2.2)**2),.052),(.066,.029,.081),'1A1F3E',.008)
    for s in (-1,1):
        stroke(q,[(-.33,0,0),(-.11,s*1.35,.055),(.27,s*2.7,.16)],[.55,.427,.155],fuselage,line=.014,n=12,aspect=.135,axis=(1,0,0))
        oval(q,(-.57,s*.935,-.101),(.503,.19,.178),fuselage,.009)
        oval(q,(-.99,s*.935,-.116),(.12,.12,.12),'292338')
        rotor=ob('Propeller',q,(-1.04,s*.935,-.116))
        for j in range(3):
            arm=ob('Blade',rotor,a=(j*120,0,0))
            stroke(arm,[B,(0,0,.37),(0,0,.568)],[.033,.046,.017],'26213C',line=.003)
            stroke(arm,[(0,0,.552),(0,0,.593)],[.017,.014],'F1AD64')
        for f in range(0,141,7):key(rotor,f,r=(f*32,0,0))
        for i in range(9):
            oval(q,(-.84+i*.028,s*.935-.179,-.112),(.007,.006,.052),'422539',n=9)
    for i in range(55):
        x=-1.52+i*.056
        oval(q,(x,-.306*sqrt(1-(x/2.21)**2),-.127),(.006,)*3,'302536',n=6)
    for x in [-1.52,-.72,.476,.931]:
        stroke(q,[(x,-.23,-.224),(x,-.315*sqrt(1-(x/2.21)**2),-.064),(x,-.311*sqrt(1-(x/2.21)**2),.098),(x,-.22,.236)],.004,'573949')
    flames=ob('Engine fire',q,(-.55,-1.16,0))
    for s in (-1,1):oval(q,(1.83,s*.531,.175),(.32,.68,.038),fuselage,.011)
    mesh(q,'Tail',[(1.36,0,.137),(1.92,0,.98),(2.18,0,.98),(2.16,0,.08)],[(0,1,2,3)],'9E3642')
    for i in range(60):
        start=(-.53+U(-.24,.39),-1.11,U(-.15,.095))
        w=U(.054,.194);l=U(.43,1.59)
        fire=stroke(q,[start,(start[0]+l*.22,-1.23,start[2]+.09),(start[0]+l*.65,-1.22,start[2]+.23),(start[0]+l,-1.29,start[2]+U(.3,.57))],[0,w,w*.46,.002],pick(['FFEF9A','FF9E34','E73E26','FE7823']),4,9)
        fire.parent=flames;fire.location=(.55,1.16,0)
    for j in range(240):
        t=U(.16,1)
        w=.09+U(.082,.57)*t
        smoke=oval(q,(-.45+5*t+U(-w,w),-.936+U(-.18,.18),.026+2.6*t+U(-w,w)),(w*1.38,w,w),cel('76434A','302039',.34,'FFA65A',.15),n=11)
        smoke.parent=flames;smoke.location+=V((.55,1.16,0))
    motion(q,(0,(0,8.7,1.54),(8,12,-19)),(58,(1.43,8.7,3.01),(29,9,-14)),(100,(1.64,9.3,4.03),(37,16,-11)),(137,(1,6,5.8),(26,21,-4)))
def storm(p):
    picture(p,'Cumulonimbus',(0,30,1),78,84,mural(False))
    atmosphere(p,(0,7,1),(24,13,22),'BE9BB8',.008)
    aircraft(p)
    for j in range(90):
        x=U(-3.7,3.7);y=U(-1.1,5.6);z=U(-6,4)
        w=U(.003,.052)
        if abs(x)<.51 and y<.6:continue
        tile=box(p,(x,y,z),(w,.009,w*U(1.6,4)),pick(['E69E65','FDE5BC','3A3047','CF6D40']),name='Fragments')
        motion(tile,(0,None,(U(-90,90),0,0)),(139,(x+U(-1.9,1.9),y,z+U(5,15)),(320,U(10,440),240)))
    for i in range(85):
        x=U(-4,4);y=U(.2,4);z=U(-9,2)
        streak=stroke(p,[(x,y,z),(x+.018,y+.02,z+.23)],[.002,0],pick(['D78F79','E4B79B','647194']))
        motion(streak,(0,B,None),(139,(-1,0,11),None))
    for j in range(3):
        q=ob('Lightning fork',p,(-5+j*.33,13,6))
        path=[(U(-.58,.58)+i*.12,0,-.42*i) for i in range(19)]
        stroke(q,path,[.046*(1-i/19) for i in range(19)],'FFEAD0',1)
        for f,v in [(0,0),(46,0),(47,1),(50,1),(51,0),(54,1),(56,0)]:key(q,f,s=v)
def jungle(p):
    picture(p,'Canopy light',(0,23,1.36),28,26,mural(True))
    atmosphere(p,(0,6,3),(20,13,12),'B7DCCC',.019)
    box(p,(0,4,-.033),(22,28,.038),'30545A')
    # Broken reflections follow the channel, including a dark band beneath the feet.
    for j in range(1540):
        y=U(-3.1,10.4);x=U(-2.2,2.2)
        shade=pick(['E9A56B','FFD494','FFDE9A','A7AEA0']) if abs(x+.24)<U(.19,.91) else pick(['588282','819289','263D51','376167'])
        if -.5<y<2.84 and abs(x)<.21:shade=pick(['873433','381F32','452837','24253C'])
        w=U(.035,.48)
        mesh(p,'Current',[(x-w,y,0),(x-.027,y+.015,0),(x+w,y+U(.01,.062),0),(x,y-.025,0)],[(0,1,2,3)],shade,pt=(0,0,U(.0001,.004)))
    for j in range(6):
        phase=211+j*15
        q=ob('Water ring',p,((j%2-.5)*.165,.251+j*.36,.016))
        for i in range(26):
            ang=U(0,tau);r=U(.073,.19);x=r*cos(ang);y=r*sin(ang)
            drop=oval(q,(x,y,0),(.008,.009,U(.014,.033)),pick(['EAB376','FFDC9D','8DB5A0']),n=7)
            key(drop,phase,p=(x,y,-.04));key(drop,phase+4,p=(x,y,U(.04,.12)))
            key(drop,phase+9,p=(x*1.24,y*1.24,-.05))
        for i in range(5):
            arc=np.linspace(i*1.24+.1,i*1.24+U(.7,1.22),12)
            stroke(q,[(.25*cos(t),.194*sin(t),0) for t in arc],[.004*sin(k*pi/11) for k in range(12)],'FFE4AE',1)
        for f,v in [(phase-1,0),(phase,.1),(phase+21,1),(phase+32,1.36)]:
            key(q,f,s=v,p=(q.location.x,q.location.y,.016 if v<1.3 else -.04))
    # Batch hand-shaped foliage by pigment.
    batch={}
    def add(c,vs):
        verts,polys=batch.setdefault(c,([],[]))
        polys.append(tuple(range(len(verts),len(verts)+len(vs))));verts.extend(vs)
    def palm(o,dx,h,w,colors):
        a,b,z=o
        for sign in (-1,1):
            vs=[]
            for j in range(12):
                t=j/11;l=sin(t*pi)**.81*w*(1 if j not in (4,8) else .74)*sign
                u=a+t*dx;v=b-.24*t;k=z+h*t+.28*abs(dx)*sin(pi*t)
                vs.append(((u,v,k),(u-l*h,v-.03*sign,k+l*dx)))
            c=pick(colors)
            for i,(l,r) in enumerate(zip(vs,vs[1:])):
                add(c,[*l,*r[::-1]])
                if i%2:
                    add(colors[0],[l[0],r[1],(l[0][0]+.006,l[0][1]-.004,l[0][2]+.006)])
    for s in [-1,1]:
        for layer in range(4):
            tints=[['668882','B2B17F','839C81'],['405E5B','66856E','A4A465'],['1E4147','364F45','50765B'],['102639','193B40','326355']][layer]
            ybase=[14,8,4,1][layer]
            for i in range(11 if layer<3 else 4):
                x=s*U(1.55 if layer>1 else 1.28,6);y=U(ybase-1,ybase+3)
                w=U(.14,.46);height=U(6.7,12)
                if layer==3:x=s*(1.54+i*1.32)
                bend=U(-.76,.76)
                stem=[(x,y,-.12),(x+.14*s,y,.72),(x+bend,y,4.35),(x+bend*3,y+.15,height)]
                stroke(p,stem,[w*1.96,w,w*.67,.02],tints[0],4,9)
                for j in range(6):
                    a=U(-w*.86,w*.86);v=U(.03,.46);b=y-sqrt(w*w-a*a)-.01
                    stroke(p,[(x+a+s*.12,b,v),(x+a+s*.12,b,1.02),(x+a+bend*.55,b+.04,2.88),(x+a+bend,b+.09,4.5)],[0,U(.005,.022),.009,0],pick(tints))
                for j in range(3):
                    a=U(-1.15,1.15)
                    stroke(p,[(x,y,1),(x+a*.22,y-.3,.29),(x+a,y-.48,.033)],[w*.66,w*.4,.018],tints[0])
                for j in range(7):
                    k=U(2.4,6);a=U(-1.58,1.58)
                    stroke(p,[(x+bend,y,k-.76),(x+a*.61,y,k-.2),(x+a,y,k)],[.09,.046,.006],tints[0])
                    for l in range(43):
                        u=x+a+U(-.86,.86);z=k+U(-.39,.42);v=y+U(-.28,.28);r=U(.02,.23)
                        if abs(u)>.71 or z>3.18:
                            tilt=U(-.9,.9)
                            add(pick(tints),[(u+r*cos(t),v-.038*sin(t),z+.53*r*sin(t)+r*tilt*cos(t)) for t in np.arange(7)*tau/7])
                for j in range(3):
                    a=U(-.91,.91)
                    stroke(p,[(x+a,y,6),(x+a+.1,y,3.2),(x+a-.07,y,2.51),(x+a+.08,y,U(.59,1.86))],[.021,.014,.012,.003],tints[0],5)
        for j in range(75):
            y=U(-1.81,10);x=s*(U(1.56,3.28)+.19*sin(y))
            cs=['102439','193D43','2F6656','49694C'] if y<3 else ['224449','496D54','8A9256','697E52']
            oval(p,(x,y,.062),(U(.23,.71),.58,U(.14,.36)),cs[0],n=9)
            for i in range(10):
                palm((x,y,.26),U(-.94,.94),U(.24,1.5),U(.035,.165),cs)
        for i in range(9):
            palm((s*1.04,-1.62,U(-.6,.67)),s*U(-.48,.21),U(.32,1.56),U(.12,.18),['112133','112939','204342'])
        # Compound fern fronds with alternating pairs of tapered pinnae.
        for j in range(52):
            y=U(-2.44,6.1);x=s*U(1.02,1.96);z=U(.04,.44)
            h=U(.42,1.61);dx=-s*U(.18,.84)
            for i in range(18):
                t=i/18;u=x+dx*t;k=z+h*(1-(1-t)**1.56)
                w=(1-t**1.65)*U(.11,.23)
                for side in (-1,1):
                    end=u+w*side
                    add(pick(['205052','32655C','4C7A58','4A875E']),[(u,y,k),(u+.46*w*side,y-.03,k+.08),(end,y-.1,k+.16),(u+.37*w*side,y-.04,k+.02)])
            stroke(p,[(x,y,z),(x+dx*.5,y,z+h*.66),(x+dx,y,z+h)],[.01,.006,.001],'57915D')
    for c,(v,f) in batch.items():mesh(p,'Canopy | '+c,v,f,c)
    # Luminous canopy shafts seen through the cooler foreground volume.
    m,n,L,out=surface('Sunlit mist')
    xyz=n('TexCoord');sep=n('SeparateXYZ');L(xyz.outputs['Generated'],sep.inputs[0])
    band=n('ValToRGB');cr=band.color_ramp
    cr.elements[0].color=(0,0,0,1);cr.elements[1].color=(0,0,0,1)
    cr.elements.new(.57).color=(.086,.086,.086,1)
    L(sep.outputs[0],band.inputs[0])
    glow=n('Emission');glow.inputs[0].default_value=color('FFCF81')
    mix=n('MixShader');L(band.outputs[0],mix.inputs[0]);L(n('BsdfTransparent').outputs[0],mix.inputs[1]);L(glow.outputs[0],mix.inputs[2]);L(mix.outputs[0],out.inputs[0])
    m.surface_render_method='BLENDED'
    for i in range(21):
        x=U(-2.6,1.31);y=U(.8,8.6);w=U(.06,.68)
        o=box(p,(x,y,2.14),(w,.003,8),m,(0,-24,0),name='Light shaft')
        o.visible_shadow=False
    for j in range(177):
        q=oval(p,(U(-2,2),U(-.18,6),U(.16,3.4)),(U(.001,.009),)*3,pick(['FFCC7A','FFE6BE','ECD397']),n=6)
        motion(q,(137,None,B),(300,q.location+V((U(-.25,.25),0,U(.1,.37))),None))
def basin(p):
    from PIL import ImageDraw
    # Thousands of crowns, cut banks and foam, rendered into a terrain material.
    size=3072
    im=Image.new('RGB',(size,size),'#244149');d=ImageDraw.Draw(im)
    def bend(y):return 1530+240*sin(.0046*y+1.6)+78*sin(.0083*y)
    points=[(bend(y),y) for y in range(-60,size+75,3)]
    for width,c in [(173,'887956'),(155,'80B5A2'),(130,'EBC58A'),(91,'68A8A0')]:
        d.line(points,'#'+c,width=width,joint='curve')
    for i in range(11000):
        y=U(0,size);x=bend(y)+U(-100,100)
        d.line([(x,y),(x+U(2,14),y+U(-1,1))],pick(['#FFDF9F','#79B8A0','#477B78']),width=2)
    for i in range(37000):
        x=U(0,size);y=U(0,size)
        if abs(x-bend(y))<U(57,92):continue
        w=U(4,30)
        shade=pick([('183541','245750','56805A'),('203E4D','386854','979453'),('173441','315C55','62855E'),('132C3F','234849','3F735C')])
        for j,c in enumerate(shade):
            r=w*(1.46-.45*j);u=x-j*w*.36;v=y-j*w*.26
            d.polygon([(u+cos(t)*r*U(.63,1.31),v+sin(t)*r*U(.68,1.14)) for t in (k*.483 for k in range(13))],'#'+c)
    pixels=np.asarray(im).astype('f')
    rr=np.random.default_rng(413)
    for sz,amp in [(6,13),(22,18),(170,9),(610,11),(1400,6)]:
        pixels+=zoom(rr.normal(size=(sz,sz)).astype('f'),size/sz,order=1)[:,:,None]*amp
    pixels=pixels*.83+np.array([16,17,28])
    q=picture(p,'Floodplain',(0,0,-13),31,31,pixels);q.rotation_euler=rot((-90,0,0))
    motion(q,(92,(0,0,-15),None),(139,(0,-.54,-8.6),None))
