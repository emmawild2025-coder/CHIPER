"""Individually drawn river crew. Each head has its own UV portrait and rig."""
from studio import *
import studio as st
from PIL import ImageDraw
from passenger import passenger
SKINS=['B66A54','D8805B','E39C73']
def drawing(i):
    paper=Image.new('RGB',(1800,1800),'#'+SKINS[i]);d=ImageDraw.Draw(paper)
    rr=random.Random(301+i);C='170F15'
    def brush(xy,width=6,c=C):
        ps=smoothpts(xy,7)*1.8
        for j in range(len(ps)-1):
            d.line([tuple(ps[j]),tuple(ps[j+1])],'#'+c,max(2,int(1.8*width*rr.uniform(.7,1.3)*sin(.01+3.12*j/len(ps))**.35)))
    def fill(ps,c):d.polygon([tuple(t*1.8) for t in smoothpts(ps,5)],'#'+c)
    def dot(x,y,w,h,c):d.ellipse(((x-w)*1.8,(y-h)*1.8,(x+w)*1.8,(y+h)*1.8),'#'+c)
    for s in [-1,1]:
        def flip(ps):return [(500+s*x,y) for x,y in ps]
        def line(ps,w=6,c=C):brush(flip(ps),w,c)
        fill(flip([(271,272),(348,340),(316,572),(206,750),(218,921),(451,947),(461,345)]),['954740','AB5040','B96754'][i])
        dot(500+s*228,568,114,52,['AF5342','D46244','D57754'][i])
        top=450+[-10,0,13][i]+s*4
        eye=[(52,top+22),(108,top-23),(181,top-34),(260,top-8),(228,top+26),(166,top+43),(102,top+38),(52,top+22)]
        fill(flip(eye),'F7E5D6')
        dot(500+s*145-12 if i!=0 else 500+s*145+18,top+11,31,31,'1F1213')
        line(eye[:4],10);line(eye[3:],5)
        line([(68,top+49),(136,top+68),(209,top+56)],5)
        for k in range(3):line([(259+k*8,top+17),(291+k*10,top+23+k*6)],4)
        delta=[21,-32,6][i]
        line([(41,top-71+delta),(147,top-94),(225,top-92),(283,top-72)],28 if i==1 else 21)
        for k in range(20):
            x=rr.uniform(67,246)
            line([(x-9,top-112+(x-155)**2*.003),(x+18,top-88+(x-155)**2*.0025)],5)
        for k in range(61):
            x=rr.uniform(45,305);y=rr.uniform(558,626)
            dot(500+s*x,y,rr.uniform(1,4),rr.uniform(1,4),'963D37')
        line([(201,623),(226,649),(251,714)],5)
        if i!=2:
            for k in range(68):
                x=rr.uniform(18,321);y=rr.uniform(682,948)
                if x<147 and y<806:continue
                line([(x,y),(x+4,y+12)],4)
    for j in range(3):
        brush([(319,239+j*28),(413,241+j*28),(530,235+j*28),(621,241+j*28),(703,236+j*28)],4,'6E3331')
    fill([(483,442),(459,552),(408,611),(439,642),(548,649),(590,614),(532,574)],['A44236','CC5636','D66749'][i])
    brush([(471,430),(460,502),(423,579),(414,620),(450,642),(499,633),(531,644)],8)
    brush([(511,635),(554,629),(569,641)],10)
    brush([(473,571),(462,600)],9,'FFAE79')
    mouth=[(375,758),(421,728),(495,725),(561,720),(624,742),(586,789),(503,812),(423,789),(375,758)]
    if i==0:mouth=[(358,736),(444,731),(532,720),(637,731),(559,749),(453,757),(358,736)]
    fill(mouth,'411824');brush(mouth,7)
    if i:fill([(393,751),(498,730),(613,741),(548,757),(491,754),(445,763)],'FFEBCC')
    if i in (0,1):
        for s in [-1,1]:
            fill([(500,666),(500+s*72,644),(500+s*149,669),(500+s*222,753),(500+s*147,720),(500+s*43,707)],'24161B' if i==1 else '493338')
            for j in range(16):
                x=rr.uniform(20,152);brush([(500+s*x,661),(500+s*(x+48),712+x*.16)],4)
    brush([(431,826),(495,834),(553,825)],7)
    path=st.OUT/f'Crew-{i}.png';paper.save(path)
    m,n,L,out=surface('Portrait '+str(i))
    tex=n('TexImage');tex.image=D.images.load(str(path));tex.image.pack()
    e=n('Emission');L(tex.outputs[0],e.inputs[0]);L(e.outputs[0],out.inputs[0])
    return m
def crew_head(parent,i,skin,hair):
    h=ob('Rescuer head',parent,(0,-.013,.628))
    rings=[(-.125,.011,.016,-.065),(-.12,.032,.037,-.051),(-.106,.054,.06,-.035),(-.082,.078,.079,-.016),(-.04,.094,.096,-.003),(-.02,.099,.098,-.001),(.012,.098,.103,.007),(.04,.1,.108,.007),(.086,.098,.105,.009),(.112,.084,.093,.014),(.135,.047,.062,.015),(.142,.01,.01,.02)]
    rows=[]
    for z in np.linspace(-.125,.142,94):
        rx,ry,cy=[np.interp(z,*[np.array(rings)[:,i] for i in [0,k]]) for k in (1,2,3)]
        row=[]
        for t in np.arange(96)*tau/96:
            x=rx*cos(t)*(1+.17*max(0,(-z-.047)/.075))
            bridge=.029*exp(-((z+.027)/.019)**2)+.012*exp(-((z-.002)/.036)**2)
            y=cy+ry*sin(t)
            if sin(t)<0:y-=bridge*exp(-(x/.014)**2)+.008*exp(-((z+.063)/.015)**2-(x/.04)**2)
            row.append((x,y,z))
        rows.append(row)
    face=grid(h,'Cheekbones and jaw',rows,drawing(i),.0025)
    uv=face.data.uv_layers.new()
    for li,l in enumerate(face.data.loops):
        x,y,z=face.data.vertices[l.vertex_index].co
        uv.data[li].uv=(.5+x/.24 if y<0 else .015,(z+.129)/.257)
    h.scale=([1,1.15,.93][i],1,[1.09,.98,1.01][i])
    for s in [-1,1]:
        oval(h,(s*.101,0,-.031),(.021,.017,.036),skin,.0022)
        stroke(h,[(s*.108,-.017,-.053),(s*.114,-.017,-.025),(s*.101,-.019,-.017)],.0012)
        stroke(h,[(s*.08,-.016,.098),(s*.099,-.026,.061),(s*.096,-.027,-.02)],[.035,.021,.005],hair,line=.001)
    oval(h,(0,.037,.053),(.113,.097,.103),hair,.002,n=28)
    if i==1:
        oval(h,(0,.012,.097),(.127,.131,.066),hair,.002,n=28)
        for j in range(31):
            x=U(-.096,.096);stroke(h,[(x,-.093,.078),(x-.013,-.106,.102),(x-.035,-.086,.142)],[.0001,.0013,.0001],'684333')
    elif i==0:
        oval(h,(0,0,.088),(.181,.184,.014),'BA8248',.002,(-7,0,0),36)
        loft(h,'Straw hat',[(.089,.117,.127,0),(.108,.115,.122,0),(.166,.094,.104,0)],cel('DBA65D','99603C'),.002)
        loft(h,'Hatband',[(.095,.12,.128,0),(.117,.115,.124,0)],'452435',.001)
    else:
        for j in range(24):
            a=U(-1.35,1.35)
            oval(h,(.094*sin(a),-.069*cos(a),U(.093,.14)),(.032,.041,.039),hair,.001)
    return h
def crew(p,i):
    colors=[('6C927D','324859'),('BE5536','713340'),('658BA5','343E69')]
    base=ob(['Ranger','Foreman','Boatman'][i],p)
    m,b,h=passenger(base,'crew',i,crew_head,SKINS[i],colors[i])
    b.scale=([1.07,1.12,1.02][i],1,1)
    for k in [-1,1]:
        for j in range(7):
            z=.105+j*.036
            stroke(b,[(k*.017,-.105,z),(k*.083,-.085,z+.01),(k*.144,-.055,z+.018)],[.0001,.001,.0001],'462635')
    for j,a in enumerate([o for o in b.children if o.name.startswith('Upper arm')]):
        el=next(o for o in a.children if o.name.startswith('Elbow'))
        side=1 if a.location.x>0 else -1
        wrist=next(o for o in el.children if o.name.startswith('Wrist'))
        # A project may override this resting pose with world targets.
        a.rotation_euler=rot((-12-i*4,-side*(14+i*3),-5));el.rotation_euler=rot((-24-i*4,0,0))
    # A shoulder seam and a breast pocket on the lead worker's shirt.
    if i==1:
        pocket=[(.046,-.131,.316),(.116,-.099,.309),(.113,-.103,.236),(.073,-.123,.217),(.043,-.131,.241)]
        mesh(b,'Pocket',pocket,[(0,1,2,3,4)],'85322A')
        stroke(b,pocket+[pocket[0]],.0015,steps=1)
        for side in (-1,1):
            stroke(b,[(side*.025,-.135,.292),(side*.075,-.12,.316),(side*.13,-.081,.366)],[0,.0011,0])
    return base,b,h
def reach(chest,side,target,pole,f,hand_angles=(0,0,0)):
    """Pose a two-link arm in chest space from a world wrist and elbow guide."""
    upper=next(o for o in chest.children if o.name.startswith('Upper arm') and o.location.x*side>0)
    elbow=next(o for o in upper.children if o.name.startswith('Elbow'))
    wrist=next(o for o in elbow.children if o.name.startswith('Wrist'))
    local=chest.matrix_world.inverted()
    v=local@V(target)-upper.location
    axis=v.normalized();d=max(.055,min(.532,v.length))
    along=(d*d+.286**2-.248**2)/(2*d)
    guide=local@V(pole)-upper.location
    normal=(guide-guide.dot(axis)*axis).normalized()
    joint=axis*along+normal*sqrt(max(0,.286**2-along**2))
    down=V((0,0,-1))
    u=down.rotation_difference(joint.normalized())
    e=u.inverted()@down.rotation_difference((d*axis-joint).normalized())
    hand=u@e
    for o,quat in [(upper,u),(elbow,e),(wrist,hand.inverted()@Euler(rot(hand_angles)).to_quaternion())]:
        o.rotation_mode='QUATERNION'
        if o.rotation_quaternion.dot(quat)<0:quat.negate()
        key(o,f,rotation_quaternion=quat)

def play_rescue(landing):
    """The men brace, kneel and reach on separate beats."""
    cast=[next(o for o in landing.children if o.name==name) for name in ['Ranger','Foreman','Boatman']]
    torsos=[next(o for o in actor.children_recursive if o.name.startswith('Spine')) for actor in cast]
    for f in range(611,651):
        bpy.context.scene.frame_set(f+1)
        t=max(0,min(1,(f-617)/27));t=t*t*(3-2*t)
        r=max(0,min(1,(f-624)/21));r=r*r*(3-2*r)
        def pose(i,side,at,pole,angles):
            reach(torsos[i],side,landing.matrix_world@V(at),landing.matrix_world@V(pole),f,angles)
        # Back figures keep their inner hands behind the foreground silhouette.
        pose(0,-1,(-.517,-.178,1.355),(-.74,-.08,1.12),(-147,12,16))
        pose(0,1,(-.243,.244,1.14),(-.17,.47,1.06),(-21,5,0))
        pose(1,-1,(-.268+.035*t,-.19-.329*t,1.063-.205*t),(-.57,-.1,.95),(-20,1,-29))
        pose(1,1,(.225-.168*t,-.237-.558*t,1.084+.071*t),(.47,-.25,.84),(-74-44*t,-11,35))
        pose(2,-1,(.177,.346,1.194),(.15,.43,1.13),(-4,0,0))
        pose(2,1,(.483-.217*r,.186-.174*r,1.054+.171*r),(.83,.27,1.09),(-55,72,-31))
    bpy.context.scene.frame_set(1)
