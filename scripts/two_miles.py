"""Two Miles. All creative frame indices start at zero."""
from passenger import passenger
from sets import *
def stage(empty=False):
    air=ob('01 | Falling')
    forest=ob('02 | Amazon',pt=(100,0,0))
    storm(air);jungle(forest);basin(air)
    # The chair and the body tumble together, with hair and elbows lagging behind.
    spin=ob('Seat pivot',air)
    chair(spin)
    motion(spin,(0,(0,0,0),(2,-9,-9)),(34,None,(-3,4,8)),(56,None,(10,11,15)),(87,None,(3,37,8)),
           (92,None,(-61,4,-21)),(112,None,(-77,13,-68)),(138,None,(-74,-6,-156)))
    if not empty:
        person,chest,h=passenger(spin,'air')
        motion(h,(0,None,(-2,3,7)),(14,None,(-6,0,16)),(29,None,(5,2,12)),(41,None,(12,-4,-12)),(59,None,(-12,4,-21)),(99,None,(-6,1,-2)),(138,None,(-15,8,7)))
        motion(chest,(0,None,(2,1,-2)),(44,None,(3,-3,-5)),(78,None,(9,8,11)),(127,None,(11,-8,-16)))
    camera('Seat | alarm',air,0,[
        (0,(.12,-1.47,.72),(0,-.041,.54),.935,-5),
        (22,(.11,-1.26,.66),(0,-.06,.587),.73,-3),
        (44,(-.06,-1.17,.61),(0,-.074,.604),.68,3),
        (66,(-.61,-3.18,.88),(.156,0,.55),2.84,7),
        (91,(-.92,-3.82,1.1),(.157,0,.483),3.38,-7)],4)
    camera('Drop | roll',air,92,[
        (92,(.22,-.41,4.7),(0,0,.06),4.4,-5),
        (115,(.16,-.31,3.54),(.138,.06,0),3.55,9),
        (134,(.11,-.29,1.88),(.269,-.32,.22),1.89,22),
        (139,(.06,-.32,1.24),(.37,-.493,.24),.846,25)],12)
    if not empty:
        pose=ob('Rise from the bank',forest,(-.16,.22,.46))
        m,b,h=passenger(pose,'wake')
        motion(b,(140,None,(4,-38,-8)),(151,None,(4,-37,-8)),(178,None,(-3,-17,0)),(204,None,(-4,-7,7)),(210,None,(-3,-8,6)))
        motion(h,(140,None,(-19,-20,4)),(147,None,(-19,-19,4)),(164,None,(-11,-10,0)),(177,None,(2,-4,-7)),(199,None,(9,3,14)),(210,None,(8,6,16)))
        # Park each take out of view during the other camera's shot.
        key(pose,209,s=1);key(pose,210,s=0)
        walk=ob('Follow the stream',forest,a=(0,0,180))
        m,b,h=passenger(walk,'walk')
        key(walk,209,s=0);key(walk,210,s=1)
        for i in range(14):
            f=200+i*7.5
            key(walk,f,p=(.034*sin(i*pi/2),.024*(f-210),.847-.014*(-1)**i))
            key(b,f,r=(-6,2*cos(i*pi/2),4*sin(i*pi/2)))
        motion(h,(210,None,(-12,0,-24)),(246,None,(2,0,2)),(290,None,(11,-5,22)))
    camera('Breath | eyes',forest,140,[
        (140,(-.614,-.93,1.153),(-.553,.14,.924),.544,-12),
        (151,(-.60,-.94,1.146),(-.543,.14,.919),.547,-12),
        (178,(-.467,-1.21,1.12),(-.353,.15,1.022),.775,-6),
        (199,(-.35,-1.37,1.109),(-.241,.15,1.023),.92,1),
        (209,(-.28,-1.44,1.11),(-.238,.15,1.001),.98,3)],2.8)
    camera('First step',forest,210,[
        (210,(.56,-1.03,.22),(.01,.195,.111),.831,0),
        (237,(.68,-.92,.25),(.03,.656,.128),.878,-2)],7)
    camera('Distance | alone',forest,238,[
        (238,(.19,-3.29,1.37),(0,.62,.971),2.96,0),
        (243,(.176,-3.39,1.33),(0,.74,.98),3.045,0),
        (281,(-.22,-5.24,1.115),(0,1.54,1.07),4.835,0),
        (299,(-.23,-5.47,1.13),(0,1.99,1.128),5.14,0)],6)
