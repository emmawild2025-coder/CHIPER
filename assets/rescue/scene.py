"""An abbreviated rescue story using the shared passenger and Amazon sets."""
import studio as st
from studio import *
import two_miles
BATCH=True
def rescue(forest,empty):
    from crew import crew
    landing=ob('Timber shelter',forest,(0,5.48,0))
    # Reverse angle, from inside the hut looking past a rough post into the sun.
    for s in (-1,1):
        for j in range(5):
            x=s*(.646+j*.106)
            wood=pick(['654031','794132','643336','573032'])
            box(landing,(x,-.29,1.25),(.104,.168,2.5),wood,bevel=.004,line=.003)
            for k in range(22):
                z=U(.3,2.3);a=x+U(-.042,.042)
                stroke(landing,[(a,-.377,z),(a+.004,-.378,z+.076),(a+.002,-.378,z+U(.13,.31))],[.0001,U(.0006,.002),.0001],pick(['311E24','9C5C40','362329']))
            for z in [1.01,1.9]:
                oval(landing,(x,-.38,z),(.009,.004,.009),'30232D',.001)
        box(landing,(.605*s,-.22,1.044),(.082,.25,2.21),'352131',line=.005)
    for i in range(6):
        box(landing,(0,-.24,2.09+i*.16),(2.3,.27,.15),pick(['402228','55262B','633B33']),line=.004)
    for j in range(18):
        box(landing,(0,j*.18-.73,.07),(3,.177,.12),'53342F',line=.003)
    if not empty:
        for i,x in enumerate([-.433,.013,.441]):
            base,b,h=crew(landing,i)
            z=[.997,1.041,1.071][i]
            y=[.314,-.036,.504][i]
            a=[7,-9,-14][i]
            for f,t in [(611,0),(621+i*4,.34),(638+i*3,1),(650,1)]:
                key(base,f,p=(x+(1-i)*.021*t,y+[.03,.22,.21][i]*(1-t),z-[.02,.224,.059][i]*t),r=(0,0,a))
                key(b,f,r=([11,6,9][i]+t*[7,19,13][i],[2,2+t*6,-5][i],-2*i+(-9*t if i==1 else 0)))
                key(h,f,r=([-7,-5,-5][i]-t*[6,12,16][i],3*(1-i),[6,8,2][i]*(1-t)))
                if i==1:
                    for part in b.parent.children:
                        if part.name.startswith('Thigh'):
                            key(part,f,r=(-59*t,0,10 if part.location.x>0 else -12))
                            knee=next(obj for obj in part.children if obj.name.startswith('Knee'))
                            key(knee,f,r=(109*t,0,0))
            if i==0:
                # The left hand grips a rough jamb at the opening.
                box(landing,(-.548,-.114,1.2),(.077,.086,1.65),'603225',line=.003)
                for j in range(11):
                    x=-.55+U(-.034,.034)
                    stroke(landing,[(x,-.162,.76),(x+.002,-.162,1.5),(x-.003,-.162,1.96)],[0,.0013,0],'402321')
        from crew import play_rescue
        play_rescue(landing)
    return landing
def fall_arms(chest):
    """Solve an asymmetric brace and shield pose in the seat's moving frame."""
    from crew import reach
    # Wrist and elbow guide in meters relative to the blouse.
    tracks=[
      [(75,-.443,-.28,.37,-.63,-.09,.25),(106,-.414,-.297,.448,-.56,-.11,.26),
       (129,-.402,-.32,.366,-.549,-.125,.212),(145,-.305,-.316,.304,-.52,-.122,.13),
       (162,-.125,-.208,.158,-.43,-.14,.087),(176,-.091,-.177,.131,-.373,-.15,.095),
       (192,-.089,-.188,.141,-.423,-.15,.076),(207,-.13,-.225,.17,-.5,-.108,.158),
       (223,-.313,-.345,.251,-.526,-.123,.191),(238,-.43,-.245,.424,-.576,-.19,.221),
       (255,-.38,-.315,.643,-.63,-.122,.383)],
      [(75,.422,-.27,.392,.517,-.14,.23),(93,.356,-.31,.47,.556,-.155,.269),
       (110,.39,-.34,.436,.49,-.15,.216),(133,.436,-.279,.339,.619,-.112,.287),
       (149,.405,-.254,.464,.585,-.128,.311),(162,.283,-.305,.642,.545,-.121,.447),
       (174,.162,-.263,.684,.513,-.121,.494),(191,.142,-.246,.679,.516,-.111,.487),
       (202,.209,-.301,.588,.56,-.125,.424),(220,.312,-.31,.409,.576,-.127,.316),
       (238,.355,-.22,.516,.56,-.094,.369),(255,.22,-.278,.658,.535,-.112,.372)]]
    for side,points in zip([-1,1],tracks):
        data=np.asarray(points)
        curve=CubicSpline(data[:,0],data[:,1:],bc_type='natural')
        arm=next(o for o in chest.children if o.name.startswith('Upper arm') and o.location.x*side>0)
        elbow=next(o for o in arm.children if o.name.startswith('Elbow'))
        hand=next(o for o in elbow.children if o.name.startswith('Wrist'))
        previous=None;last_turn=0
        for f in range(75,256):
            v=curve(f);pt=V(v[:3]);pole=V(v[3:])
            reach(chest,side,chest.matrix_world@pt,chest.matrix_world@pole,f)
            # Lead with the forearm. Keep the palm within the wrist's bend limits.
            u=arm.rotation_quaternion@elbow.rotation_quaternion
            guard=exp(-((f-183)/30)**4)
            if side<0:desired=V((.55,-.03,-.83)).normalized()
            else:desired=V((-.93,.12,.26)).normalized()
            axis=u@V((0,0,-1))
            delta=axis.rotation_difference(desired)
            delta=Euler((0,0,0)).to_quaternion().slerp(delta,min(.93,radians(47)/max(.001,delta.angle))*guard)
            target=delta@u@Euler(rot((8*sin(f/9),5*cos(f/7),side*(37+12*sin(f/13))))).to_quaternion()
            # Roll toward the belt with the inside of the hand. Turn the other palm away from the face.
            wrist_axis=target@V((0,0,-1))
            old=target@V((0,-1,0))
            normal=V((.15,1,-.28)) if side<0 else V((.37,-1,.1))
            new=normal-wrist_axis*normal.dot(wrist_axis)
            if new.length>.09:
                turn=atan2(wrist_axis.dot(old.cross(new)),old.dot(new))
                if f>75:turn+=tau*round((last_turn-turn)/tau)
                last_turn=turn
                w=exp(-((f-173)/41)**4) if side<0 else exp(-((f-182)/32)**4)
                from mathutils import Quaternion
                target=Quaternion(wrist_axis,turn*w)@target
            if previous is not None:target=previous.slerp(target,.42)
            previous=target
            q=u.inverted()@target
            if hand.rotation_quaternion.dot(q)<0:q.negate()
            key(hand,f,rotation_quaternion=q)

def stage(empty=False):
    # Preserve the physical timing of the steps. Other keys are aligned to the new reading.
    st.clock=lambda f:float(np.interp(f,[0,44,92,139,140,147,178,199,209,210,300,330],[75,133,190,255,256,264,323,405,519,520,610,640]))
    two_miles.stage(empty)
    st.clock=lambda f:f
    air=D.objects['01 | Falling'];forest=D.objects['02 | Amazon']
    if not empty:
        bpy.context.view_layer.update()
        fall_arms(D.objects['Spine'])
    fire=D.objects['Engine fire']
    for f in range(0,211,4):
        key(fire,f,s=(U(.83,1.24),1,U(.8,1.26)) if f>=44 else 0)
    rotor=[o for o in D.objects if o.name.startswith('Propeller') and o.name!='Propeller plane']
    for o in rotor:
        for i in range(0,76,5):key(o,i,r=((i-75)*32,0,0))
    bolt=ob('Ignition',air,(-.81,7.54,1.32))
    stroke(bolt,[B,(.12,0,.37),(-.21,0,.25),(-.16,0,.68),(-.32,0,1.11),(-.6,0,1.31),(-.49,0,1.79),(-.87,0,3.41)],.027,'FFFFEF',1)
    stroke(bolt,[(-.16,0,.68),(.44,0,1),(.41,0,1.19),(.95,0,1.63),(1.2,0,2.61)],[.022,.013,.012,.008,0],'FFE9D8',1)
    for f,v in [(0,0),(39,0),(40,1),(43,1),(44,0),(46,1),(48,0)]:key(bolt,f,s=v)
    for i in range(29):
        y=U(4.5,6.6);x=U(-3.1,1.9);z=U(-1,5)
        streak=stroke(air,[B,(.18,0,-.55)],[.006,0],'B9A1A7')
        motion(streak,(0,(x,y,z),None),(75,(x+3,y,z-6),None))
    camera('Storm | engine',air,0,[
        (0,(-5.71,1.41,3.93),(-.21,8.44,1.54),7.58,-21),
        (44,(-4.37,2.88,2.5),(-.56,8.1,1.55),5.31,-8),
        (62,(-3.11,4.18,1.88),(-.61,7.92,1.55),3.41,7),
        (74,(-2.83,4.59,1.58),(-.68,7.82,1.51),2.94,15)],6)
    camera('Decision',forest,394,[
        (394,(-.196,-.86,1.17),(-.23,.126,1.116),.443,-2),
        (440,(-.15,-.88,1.157),(-.23,.124,1.121),.471,-2),
        (500,(-.015,-1.23,1.212),(-.225,.17,1.04),.815,1),
        (519,(.118,-1.29,1.199),(-.213,.17,1.013),.924,3)],3.5)
    # Keep close vegetation and pollen outside the reverse shot's sightline.
    for o in forest.children:
        if o.name.startswith(('Light shaft','Haze volume')) or (o.type=='MESH' and o.name.startswith(('Form','Nib','Canopy |')) and (o.active_material.name in ['Paint 57915D','Paint 205052','Paint 32655C','Paint 4C7A58','Paint 4A875E','Paint FFCC7A','Paint FFE6BE','Paint ECD397'])):
            for f,v in [(611,False),(612,True),(649,True),(650,False)]:
                key(o,f,hide_render=v)
    landing=rescue(forest,empty)
    key(landing,611,s=0);key(landing,612,s=1);key(landing,649,s=1);key(landing,650,s=0)
    if not empty:
        rise=D.objects['Rise from the bank']
        hc=next(o for o in rise.children_recursive if o.name.startswith('Head control'))
        from drawings import cue_drawings
        from passenger import portrait
        # The narrator knows the casualty count. She can only search for a reply.
        cue_drawings(D.materials['Expression | wake'],[
            (0,None),(336,'listen'),(347,'search'),(365,'catch'),(368,None),
            (390,'catch'),(395,'shock'),(403,'stun'),(409,'sink'),(414,'grief'),
            (420,'grief-shut'),(433,'breathe'),(440,'locate'),(462,'focus'),
            (520,None),(655,'locate'),(660,'soften'),(665,'relief')],portrait,'Reaction')
        for f,angles in [(328,(0,-4,-7)),(337,(1,-2,-6)),(351,(-6,-1,-24)),(360,(-5,1,-21)),
                         (368,(-3,4,-12)),(384,(-3,3,19)),(391,(0,3,18)),
                         (395,(0,2,15)),(401,(-7,-1,6)),(405,(-6,-1,5)),(409,(-5,-1,5)),
                         (417,(5,-5,2)),(426,(17,-8,-2)),(436,(16,-7,-2)),
                         (442,(10,-4,1)),(457,(-5,6,19)),(471,(-7,5,22)),(500,(1,3,28))]:
            key(hc,f,r=angles)
        # Lead the turn with the eyes, then let the shoulders take its weight.
        for f,angles in [(329,(-3,-16,0)),(353,(-1,-14,-5)),(384,(-4,-9,4)),
                         (395,(-4,-7,4)),(404,(-5,-7,4)),(413,(-5,-7,4)),
                         (428,(1,-8,3)),(439,(1,-8,3)),(457,(-3,-7,6)),(483,(-4,-7,7))]:
            key(hc.parent,f,r=angles)
        idle=next(o for o in hc.parent.children if o.name.startswith("Upper arm") and o.location.x>0)
        fore=next(o for o in idle.children if o.name.startswith("Elbow"))
        for f,angle in [(256,-77),(312,-59),(345,-23),(364,-12),(390,0)]:key(fore,f,r=(angle,0,0))
        for f,z in [(330,0),(350,.004),(385,0),(394,0),(404,.012),(410,.012),(430,-.005),(449,0)]:
            key(hc.parent,f,p=(0,0,z))
        walk=D.objects['Follow the stream']
        key(walk,611,s=1);key(walk,612,s=0)
    camera('The doorway',forest,612,[
        (612,(.083,2.52,1.51),(-.012,5.5,1.502),2.107,0),
        (634,(.042,2.83,1.38),(-.014,5.42,1.379),1.843,0),
        (649,(.033,3.039,1.29),(-.01,5.35,1.328),1.74,0)],8)
    if not empty:
        key(rise,649,s=0);key(rise,650,s=1)
        key(hc,650,r=(3,1,16));key(hc,662,r=(11,3,8));key(hc,679,r=(13,0,6))
    # Catch the rough edge of the doorway behind her on the reverse angle.
    jamb=ob('Doorway return',forest,(-.047,.33,1.14))
    for f,v in [(649,0),(650,1)]:key(jamb,f,s=v)
    box(jamb,B,(.117,.115,1.61),'593027',line=.002)
    for i in range(26):
        x=U(-.053,.053);z=U(-.49,.47)
        stroke(jamb,[(x,-.06,z),(x+.003,-.06,z+.055),(x+.005,-.06,z+.133)],[0,.0013,0],pick(['341E21','B35B40']))
    camera('Safe',forest,650,[
        (650,(-.17,-1,1.105),(-.222,.135,1.091),.682,2),
        (679,(-.166,-.947,1.17),(-.215,.137,1.12),.562,0)],4)
