"""Articulated passenger, sculpted head and hand-inked expression maps."""
import studio as st
from studio import *
from PIL import ImageDraw
# Gaze offset, iris height, lid opening, brow height, jaw opening, brow pinch.
# The same portrait registration is shared by the lead's different drawings.
ACTING={
    'listen':(-41,472,1.04,7,4,0),
    'search':(-50,476,1.19,3,14,9),
    'catch': (9,479,1.29,-3,19,12),
    'shock': (2,477,1.68,-17,40,17),
    'stun':  (0,485,1.52,-12,34,27),
    'sink':  (-5,501,1.08,4,22,32),
    'grief': (-10,510,.72,14,10,37),
    'grief-shut':(0,490,0,13,0,43),
    'breathe':(-5,505,.58,14,0,29),
    'locate':(37,477,.92,14,2,10),
    'focus': (39,474,.88,33,0,-13)
}
def portrait(look):
    active=look in ACTING
    dx,iy,aperture,offset,jaw,pinch=ACTING.get(look,(0,0,1,18,0,0))
    # Coordinates are in a 1000-unit drawing field across the cheekbones.
    im=Image.new('RGB',(2000,2000),'#DF8381' if look.startswith('air') else '#EC9485');d=ImageDraw.Draw(im)
    rr=random.Random(812)
    def pts(xy):
        return [tuple(map(int,q*2)) for q in smoothpts(xy,6)]
    def path(xy,w=6,h='29101A'):
        vs=pts(xy)
        for i,(l,r) in enumerate(zip(vs,vs[1:])):
            taper=.24+.8*sin((i+.5)*pi/len(vs))**.45
            d.line([l,r],fill='#'+h,width=max(1,int(2*w*taper*rr.uniform(.87,1.13))))
    def fill(xy,h):d.polygon(pts(xy),'#'+h)
    def spot(x,y,w,h,c):d.ellipse(((x-w)*2,(y-h)*2,(x+w)*2,(y+h)*2),'#'+c)
    # Profile turns pick up cooler cheek planes.
    for sign in (-1,1):
        def flip(xy):return [(500+sign*x,y) for x,y in xy]
        def line(xy,w=6,c='29101A'):path(flip(xy),w,c)
        fill(flip([(322,245),(382,385),(370,542),(341,680),(275,808),(425,675),(502,400),(474,100)]),'C46377')
        spot(500+sign*241,612,82,45,'D86F73')
        for _ in range(87):
            x=rr.uniform(75,313);y=rr.uniform(559,656)
            spot(500+sign*x,y,rr.uniform(1,4),rr.uniform(2,5),rr.choice(['CA6260','BD5350','D9756B']))
        closed=look.endswith('shut') or look=='rest'
        wide=look.startswith('air')
        top=[(71,482),(94,458),(151,436),(228,438),(291,448),(307,443)]
        bottom=[(71,482),(121,518),(177,521),(242,506),(291,448)]
        if not wide:
            top=[(71,488),(98,461),(155,447),(211,444),(287,464),(306,457)]
            bottom=[(71,488),(125,517),(182,519),(243,503),(287,464)]
        fill(flip([(60,456),(95,408),(165,390),(238,402),(302,429),(255,459),(166,466),(125,470)]),'D9767D')
        if active:
            top=[(x,y-(aperture-1)*65*sin(pi*j/4) if j<=4 else y) for j,(x,y) in enumerate(top)]
            bottom=[(x,y+(aperture-1)*17*sin(pi*j/4)) for j,(x,y) in enumerate(bottom)]
        if look in ('relief','soften'):
            top=[(x,y+(8 if look=='soften' else 14)*sin(pi*j/5)) for j,(x,y) in enumerate(top)]
        if not closed:
            eye=flip(top[:-1]+bottom[-2:0:-1])
            mask=Image.new('L',im.size);ImageDraw.Draw(mask).polygon(pts(eye),255)
            iris=Image.new('RGB',im.size,'#EAD3CA');pen=ImageDraw.Draw(iris)
            x=500+sign*168+(-19 if wide else 26);y=503 if wide else 466
            if active:x,y=500+sign*168+dx,iy
            for radius,ox,dy,col in [(49,0,0,'190E13'),(44,0,0,'452B27'),(22,0,-5,'1D1017')]:
                pen.ellipse(((x+ox-radius)*2,(y+dy-radius)*2,(x+ox+radius)*2,(y+dy+radius)*2),'#'+col)
            if active:
                pen.ellipse(((x-21)*2,(y-19)*2,(x-10)*2,(y-9)*2),'#FFE4CF')
            im.paste(iris,(0,0),mask)
            line(top,11);line(bottom,6)
            line([(76,447),(140,407-52*(aperture-1)),(222,399-49*(aperture-1)),(279,416)],4)
            for i,(x,y) in enumerate([(137,527),(175,532),(215,526),(249,506),(271,482)]):
                y-=11 if wide else 10-16*(aperture-1)
                line([(x,y),(x+i*4-4,y+17+i)],6)
            for i,(x,y) in enumerate(top[2:5]):line([(x-2,y),(x+14,y-20)],5)
            line([(119,551),(158,562),(213,550)],3,'903C4C')
        else:
            line([(73,480),(134,511),(213,516),(280,482),(307,474)],12)
            line([(92,470),(149,487),(235,483)],4,'913F55')
            for j in range(6):
                x=126+j*30;y=517-.003*(x-176)**2
                line([(x,y),(x+4+j*3,y+22)],5)
        lift=0 if wide else 28 if look in ('soften','relief') else 18
        if active:
            lift=offset+3*sign
            line([(39,331+lift-pinch),(79,353+lift-pinch),(123,358+lift-pinch*.89),(222,349+lift),(285,360+lift+pinch*.45),(321,379+lift+pinch*.58)],19,'391424')
            line([(53,352+lift-pinch),(98,371+lift-pinch),(166,367+lift-pinch*.56)],4)
            if pinch>12:line([(29,319+lift-pinch),(25,345+lift-pinch),(41,365+lift-pinch)],5)
            if look in ('grief','grief-shut','breathe','sink'):
                line([(102,546),(134,554),(204,553)],4,'843847')
                line([(137,550),(176,556),(192,554)],5,'FFCCA1')
            continue
        line([(44,325+lift),(79,353+lift),(126,358+lift),(222,349+lift),(285,360+lift),(321,379+lift)],19,'391424')
        line([(58,355+lift),(96,373+lift),(166,367+lift)],4)
        line([(31,318+lift),(28,346+lift),(48,366+lift)],5)
        for j in range(4):line([(272+j*8,358+j*3+lift),(293+j*8,372+j*5+lift)],3)
    fill([(495,497),(487,587),(460,639),(476,659),(516,662),(541,635),(512,599)],'DF7072')
    path([(453,394),(475,449),(469,514),(456,581),(438,627),(452,650),(476,663)],9)
    path([(506,654),(525,643),(548,652)],7)
    path([(544,644),(553,655),(551,664)],3)
    path([(480,600),(472,621)],7,'FFD1AA')
    if active:
        corner=761+pinch*.59
        left=376+jaw*.64;right=625-jaw*.8
        fill([(left,corner),(445,723),(498,728),(541,721),(right,corner-5),(558,787+jaw*.69),(504,796+jaw*.72),(438,787+jaw*.66)],'BD434C')
        rim=[(left-3,corner),(452,750-jaw*.27),(505,752-jaw*.26),(548,749-jaw*.27),(right,corner-5)]
        if jaw>5:
            fill(rim+[(555,752+jaw*.74),(504,753+jaw*.96),(448,751+jaw*.78)],'361322')
            if jaw>23:fill([(430,755),(456,751-jaw*.27),(540,750-jaw*.23),(572,753),(539,753),(472,755)],'F9D7BB')
        path(rim,7)
        path([(435,785+jaw*.6),(497,795+jaw*.74),(567,784+jaw*.6)],5)
        path([(456,776+jaw*.72),(484,779+jaw*.8),(503,779+jaw*.8)],5,'FF947B')
        path([(472,821+jaw*.69),(524,822+jaw*.69)],5,'963F4C')
    else:
        m=64 if look.startswith('air') else (3 if look=='rest' else 8)
        fill([(371,759),(463,709),(499,719),(535,713),(631,756),(571,777+m),(505,792+m),(434,778+m)],'BA3945')
        fill([(377,779 if wide else 758),(451,741-m*.45),(514,743-m*.45),(577,740-m*.27),(628,772 if wide else 755),(560,761+m),(498,762+m),(432,756+m)],'380F22')
        if m>10:
            fill([(407,751),(464,743-m*.45),(533,743-m*.45),(602,749),(557,759-m*.27),(477,758-m*.25)],'FFE4CF')
        path([(373,777 if wide else 758),(456,740-m*.45),(508,744-m*.45),(561,741-m*.4),(628,772 if wide else 756)],5)
        path([(423,775+m),(476,792+m),(543,791+m),(582,774+m)],5)
        path([(447,768+m),(476,773+m),(504,772+m)],6,'FA8375')
        path([(473,821+m),(519,822+m)],5,'963F4C')
        if look in ('alert','shut'):
            fill([(373,758),(453,718),(508,723),(556,718),(627,756),(547,796),(471,797)],'BE414D')
            path([(372,758),(465,750),(505,754),(558,748),(630,757)],8)
            path([(448,793),(498,801),(555,794)],5)
        if look=='soften':
            fill([(370,742),(454,717),(495,724),(556,718),(629,738),(542,792),(479,797),(422,784)],'C44445')
            path([(365,737),(436,748),(505,751),(555,748),(633,734)],8)
        if look=='relief':
            fill([(358,729),(458,711),(509,720),(553,715),(631,721),(569,778),(492,801),(405,777)],'C84A45')
            path([(352,724),(427,750),(504,759),(580,742),(642,713)],8)
    if not look.startswith('air'):
        for x,y in [(230,678),(258,676),(780,616),(800,600),(274,703)]:
            path([(x,y),(x+24,y+31),(x+27,y+39)],4,'923D49')
    return im
def face_material(mode):
    m,n,L,out=surface('Expression | '+mode)
    def paint(look):
        path=st.OUT/(look+'.png')
        if not D.images.get(path.name):
            portrait(look).save(path)
            img=D.images.load(str(path));img.pack()
        t=n('TexImage');t.image=D.images[path.name];return t.outputs[0]
    base=paint('air' if mode=='air' else 'alert')
    blink=n('MixRGB');L(base,blink.inputs[1]);L(paint('air-shut' if mode=='air' else 'shut'),blink.inputs[2])
    hold=n('Math',operation='GREATER_THAN')
    hold.inputs[1].default_value=.5
    gate=n('Value')
    for f,v in ([(0,0),(29,0),(30,1),(32,1),(33,0)] if mode=='air' else [(0,1),(146,1),(147,0),(170,0),(171,1),(173,1),(174,0)] if mode=='wake' else [(0,0)]):key(gate.outputs[0],f,default_value=v)
    L(gate.outputs[0],hold.inputs[0]);L(hold.outputs[0],blink.inputs[0])
    e=n('Emission');L(blink.outputs[0],e.inputs[0]);L(e.outputs[0],out.inputs[0])
    return m
def head(parent,mode,skin,hair):
    h=ob('Head control',parent,(0,-.013,.641))
    rings=[(-.125,.011,.016,-.065),(-.12,.032,.037,-.051),(-.106,.054,.06,-.035),(-.082,.078,.079,-.016),(-.04,.094,.096,-.003),(-.02,.099,.098,-.001),(.012,.098,.103,.007),(.04,.1,.108,.007),(.086,.098,.105,.009),(.112,.084,.093,.014),(.135,.047,.062,.015),(.142,.01,.01,.02)]
    rows=[]
    for z in np.linspace(-.125,.142,94):
        rx,ry,cy=[np.interp(z,*[np.array(rings)[:,i] for i in [0,k]]) for k in (1,2,3)]
        row=[]
        for t in np.arange(96)*tau/96:
            x=rx*cos(t)
            bridge=.029*exp(-((z+.027)/.019)**2)+.012*exp(-((z-.002)/.036)**2)
            y=cy+ry*sin(t)
            if sin(t)<0:y-=bridge*exp(-(x/.014)**2)+.008*exp(-((z+.063)/.015)**2-(x/.04)**2)
            row.append((x,y,z))
        rows.append(row)
    face=grid(h,'Cheekbones and jaw',rows,face_material(mode),.0022)
    uv=face.data.uv_layers.new()
    for li,l in enumerate(face.data.loops):
        x,y,z=face.data.vertices[l.vertex_index].co
        uv.data[li].uv=(.5+x/.24 if y<0 else .015,(z+.129)/.257)
    oval(h,(0,.049,.022),(.127,.109,.147),hair,.0019,n=48,name='Crown')
    oval(h,(0,.012,.092),(.121,.12,.091),hair,.0019,n=44)
    for s in (-1,1):
        oval(h,(s*.098,-.009,-.029),(.022,.02,.034),skin,.0014)
        stroke(h,[(s*.102,-.031,-.04),(s*.11,-.03,-.014),(s*.097,-.03,-.022)],.001)
        oval(h,(s*.106,-.029,-.054),(.006,)*3,'FFCF6F',.0009)
        for j in range(6):
            # Layered ribbons travel from the offset part toward the ear.
            x=.002+j*.008;z=.157-j*.002
            arc=[(-.012+s*x,-.041,z-j*.002),(-.01+s*(x+.021),-.091,.138-j*.004),
                 (s*(.043+.008*j),-.103+.006*j,.065+.007*j),
                 (s*(.094+.004*j),-.062+.006*j,.041+j*.002),
                 (s*(.091+.007*j),-.047+j*.004,-.046+U(-.019,.025))]
            stroke(h,arc,[.012,.024,.021,.015,0],hair,5,12,.00086,.68,'Part',(1,0,0))
            for i in range(3):
                path=[(a+s*U(-.01,.01),b-.014+(k==4)*.013,c+U(-.005,.005)) for k,(a,b,c) in enumerate(arc)]
                stroke(h,path,[0,.00077,.00064,.00058,0],pick(['29101C','42141D','1A0F17','AB5040']),5)
        for j in range(16):
            t=j/16
            path=[(-.008+s*.01*t,-.07,.154-.014*t),(s*(.012+t*.035),-.118+.008*t,.104+.031*t),
                  (s*(.04+t*.052),-.117+.035*t,.063+.025*t),(s*(.076+t*.032),-.094+.04*t,.033+.028*t)]
            if j<3:
                path[-1]=(s*(.028+j*.02),-.106,.047-j*.005)
            stroke(h,path,[0,U(.0004,.0012),U(.0004,.0012),0],pick(['240E14','37121A','903F32']),6)
        for j in range(7):
            x=s*(.074+.009*j);wind=mode=='air'
            q=ob('Loose hair',h,(s*.083,.051,.056))
            w=s*U(.012,.087);v=U(-.062,.062)
            if wind:
                path=[B,(-s*.044+w,.069,.076),(-.088+w,.078,.147+v*.45),(-.16+w*1.52,.087,.195+v),(-.13+w*1.9,.103,.288+v*1.25)]
                if j==3:
                    path=[B,(w*.65,.014,.026),(w*1.32,-.012,.077),(w*2,.021,.055),(w*2.37,0,.139)]
                for f in range(0,141,7):key(q,f,r=(U(-7,7),6*sin(f/9+j)+U(-4,4),U(-8,8)))
            else:
                path=[B,(w*.29,.034+v,-.074),(w*.48,.029+v,-.164),(w,-.008+v,-.236),(w*1.35,.042+v,-.26+U(-.05,.05))]
            stroke(q,path,[.05,.052,.045,.028,0],hair,4,12,.0012,.88,'Lock',(1,0,0))
            for i in range(6):
                strand=[(a+U(-.024,.024),b-off,c) for (a,b,c),off in zip(path,[.047,.048,.045,.025,0])]
                stroke(q,strand,[0,.00083,.00057,.0007,0],pick(['2C121C','150E13','722D2C']),5)
    for s in (-1,1):
        for i in range(11):
            a=U(-.008,.01);x=s*(.11+a)
            path=[(.026*s,-.113,.129),(.081*s,-.084+a,.094),(x,-.036+a,.018),(x+s*.008,-.01,-.051)]
            if mode!='air':path+=[(x+s*.02,-.023,-.117),(x+s*.047,-.004,-.163+U(-.046,.043))]
            stroke(h,path,[0]+[U(.00045,.0011)]*(len(path)-2)+[0],pick(['29101C','42141D','1A0F17','AB5040']),5)
    for s in (-1,1):
        for j in range(6):
            a=s*(.008+j*.009)
            stroke(h,[(-.013,-.089,.154),(a,-.113,.106),(a+s*.006,-.104,.064),(a+s*.028,-.106,.045+U(-.014,.016))],[.004,.0035,.0019,0],'1B0E12',5)
        for j in range(19):
            x=s*(.098+U(-.013,.018));z=U(-.04,.03)
            stroke(h,[(s*.078,-.084,z+.059),(x,-.054,z+.018),(x+s*.008,-.036,z-.023)],[0,U(.0005,.001),0],pick(['13090F','240D10','70291F']),4)
    if mode!='air':
        oval(h,(0,.078,-.063),(.12,.068,.179),hair,.0015,n=32)
    return h
def passenger(parent,mode,role=None,build_head=None,complexion=None,cloth=None):
    seat=mode=='air'
    skin=cel('E99080','C66968',.18,None)
    hair=cel('412018','21111B',.24,'FFBC70',.075)
    red=cel('AF3832','932739',.16,None);ivory=cel('E5BE94','C48A79',.15,None)
    blue=cel('424672','25213E')
    if build_head:
        skin=cel(complexion,'89473D',.22)
        red=cel(*cloth,.12,None);ivory=cel(cloth[0],cloth[1],.12,None)
        hair=cel('38252A','1D1320')
    hip=ob('Pelvis',parent)
    chest=ob('Spine',hip)
    loft(chest,'Blouse',[(-.04,.15,.106,0),(.05,.152,.108,0),(.11,.124,.091,0),(.18,.134,.092,0),(.28,.158,.118,-.012),(.356,.173,.108,-.009),(.409,.199,.085,.003),(.443,.135,.071,.003),(.46,.058,.063,0)],red,.0018)
    loft(chest,'Neck',[(.406,.066,.066,0),(.485,.046,.048,0),(.59,.051,.05,0)],skin,.0015)
    for s in (-1,1):
        border=[(.004,-.126,.396),(.021,-.14,.36),(.055,-.142,.347),(.091,-.127,.37),(.114,-.106,.421),(.081,-.085,.45),(.053,-.08,.46),(.04,-.096,.431)]
        if role is not None:border[2]=(.084,-.139,.345)
        verts=[(x*s,y,z) for x,y,z in border]
        verts.append((.057*s,-.133,.399))
        mesh(chest,'Folded cotton',verts,[(8,i,(i+1)%8) for i in range(8)],ivory)
        stroke(chest,verts[:8]+[verts[0]],.00112,steps=3)
        stroke(chest,[(s*.014,-.132,.398),(s*.047,-.148,.357),(s*.082,-.135,.371),(s*.107,-.117,.414)],[0,.00062,.00058,0],'75352F')
        for j in range(4):
            z=.116+.064*j
            stroke(chest,[(s*.077,-.089,z-.017),(s*.101,-.081,z+.004),(s*.132,-.068,z+.048)],[0,.00115,0],'3C121C')
        for j in range(54):
            x=s*U(.021,.116);z=U(.12,.344)
            y=-np.interp(z,[.11,.18,.28,.356],[.091,.092,.13,.117])*sqrt(max(.001,1-(x/np.interp(z,[.11,.18,.28,.356],[.124,.134,.158,.173]))**2))-.002
            stroke(chest,[(x,y,z),(x+.003*s,y+.0004,z+.003),(x+.009*s,y+.003,z+.009)],[0,.00081,0],'5D1C2A')
        for z in [.21,.243,.35,.365]:
            stroke(chest,[(s*.075,.086,z),(s*.104,.074,z+.012),(s*.14,.045,z+.039)],[0,.0012,0])
    for z,y in [(.33,-.131),(.259,-.129),(.185,-.1),(.102,-.099)]:
        oval(chest,(0,y,z),(.007,.004,.007),'372028' if build_head else 'CC894A',.001)
    stroke(chest,[(.013,-.106,.06),(.013,-.099,.19),(.013,-.134,.29),(.013,-.122,.346)],.001)
    h=build_head(chest,role,skin,hair) if build_head else head(chest,mode,skin,hair)
    loft(hip,'Waist',[(-.105,.157,.102,0),(-.052,.17,.115,0),(.021,.158,.119,0),(.051,.15,.105,0)],blue,.0016)
    for s in (-1,1):
        upper=ob('Upper arm',chest,(s*.178,.004,.385))
        fore=ob('Elbow',upper,(0,0,-.286))
        hand=ob('Wrist',fore,(0,0,-.248))
        loft(upper,'Sleeve',[(-.147,.063,.065,0),(-.083,.07,.07,0),(-.013,.066,.067,0),(.03,.053,.055,0),(.048,.031,.034,0),(.054,.01,.013,0)],red,.0017)
        loft(upper,'Cuff',[(-.168,.064,.066,0),(-.142,.065,.067,0)],ivory,.0014)
        stroke(upper,[(0,0,-.146),(0,0,-.19),(0,0,-.281)],[.049,.045,.034],skin,3,16,.0015)
        oval(fore,B,(.035,.035,.038),skin,0)
        stroke(fore,[B,(0,0,-.074),(0,0,-.239),(0,0,-.26)],[.033,.042,.024,.023],skin,3,14,.0012)
        oval(hand,(0,0,-.042),(.035,.021,.052),skin,.0014)
        # At rest fingers point down and palms face -Y. The thumb is lateral.
        for row in [-.041,-.059]:
            stroke(hand,[(-s*.028,-.013,row),(-s*.004,-.022,row-.004),(s*.024,-.017,row+.008)],[0,.00081,0],'7B3442')
        for i in range(4):
            x=s*(1.5-i)*.0165;l=[.073,.081,.075,.056][i]
            curl=(.019 if mode=='walk' else .016 if mode=='air' else .052 if role==0 else .024 if role==1 else .043 if role==2 else .006)*(.5+i/3)
            stroke(hand,[(x,0,-.065),(x*(1.34 if seat else 1.1),-.007,-.084-l*.4),(x*(1.42 if seat else 1.16),-(.016 if seat or mode=='walk' else .025)-curl*.7,-.07-l+curl*.28),(x*(1.47 if seat else 1.13),-(.019 if seat or mode=='walk' else .03)-curl,-.078-l+curl*.43)],[.01,.009,.006,.003],skin,3,10,.0011)
        stroke(hand,[(s*.022,-.003,-.024),(s*.048,-.015,-.044),(s*.058,-.031,-.077)],[.018,.012,.007],skin,4,10,.0012)
        leg=ob('Thigh',hip,(s*.082,0,-.032));knee=ob('Knee',leg,(0,0,-.415))
        for p,rad,dist in [(leg,.087,.415),(knee,.062,.385)]:
            stroke(p,[B,(0,0,-.09),(.004*s,0,-dist+.052),(0,0,-dist)],[rad*.96,rad,rad*.77,rad*.75],blue,3,18,.0016)
            for j in range(5):
                z=U(-.35,-.24)
                stroke(p,[(s*rad*.72,-.025,z),(s*rad*.43,-rad*.73,z+.009),(0,-rad*.84,z+.029)],[0,.0014,0])
        oval(knee,B,(.067,.068,.062),blue,.0012)
        foot=ob('Ankle',knee,(0,0,-.385))
        oval(foot,(0,-.052,-.042),(.052,.115,.045),skin,.0013)
        if mode!='walk' or s>0:
            oval(foot,(0,-.052,-.071),(.057,.12,.019),'3A1D29',.001)
            oval(foot,(0,-.091,-.04),(.056,.035,.048),'803D2E',.0013)
        if seat:
            leg.rotation_euler=rot((-83,0,s*17));knee.rotation_euler=rot((64,0,0))
            for f,tilt in [(0,4),(40,12),(67,32),(95,12),(129,49)]:
                key(upper,f,r=(-51-tilt*s*.5,-s*(51+tilt*.34),6*s))
                key(fore,f,r=(-32+s*tilt*.55,-s*13,s*13));key(hand,f,r=(-17,0,s*(tilt-31)))
                key(leg,f,r=((-89-tilt*.06 if s<0 else -102+s*tilt*.24),0,-15 if s<0 else 11));key(knee,f,r=(84+s*tilt*.72,-s*7,s*4))
        elif mode=='wake':
            upper.rotation_euler=rot((-38,-10*s,0));fore.rotation_euler=rot((-89,0,0))
            if s==1:
                for f,t in [(185,0),(195,1)]:key(fore,f,r=(-89+t*91,0,0))
            if s==-1:
                for f,v in [(140,0),(154,0),(179,1)]:
                    key(upper,f,r=(-45+v*29,12,17))
                    key(fore,f,r=(-114+v*80,-12,0));key(hand,f,r=(-11,0,0))
        elif mode=='walk':
            # Solve a two-link leg against a planted foot, then lift the trailing heel.
            for f in range(209,301):
                u=(f-(211 if s==1 else 226))%30
                swing=max(0,(u-15)/15)
                stride=.18-u*.024+.72*swing*swing*(3-2*swing)
                dz=.847-.014*cos((f-200)*pi/7.5)-.032-.05-.124*sin(pi*swing)**2
                bend=acos(max(-1,min(1,(stride**2+dz**2-.415**2-.385**2)/(2*.415*.385))))
                angle=-atan2(stride,dz)-atan2(.385*sin(bend),.415+.385*cos(bend))
                key(leg,f,r=(degrees(angle),0,0));key(knee,f,r=(degrees(bend),0,0))
                key(foot,f,r=(-degrees(angle+bend)+17*sin(2*pi*swing),0,0))
            for j,f in enumerate(range(211,327,15)):
                a=s*(-1)**j
                key(upper,f,r=(-21*a+9,-12*s+3*a,6*s));key(fore,f+2,r=(-30+s*12+a*6,0,0));key(hand,f+3,r=(12*a,8*s,-s*80+7*a))
        else:
            upper.rotation_euler=rot((0,-s*15,0));fore.rotation_euler=rot((-9,0,0))
    return hip,chest,h
