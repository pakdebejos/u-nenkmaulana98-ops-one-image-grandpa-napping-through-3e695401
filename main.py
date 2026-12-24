#!/usr/bin/env python3
"""Grandpa napping through his surprise birthday. Pure stdlib, deterministic 1024x1024 PNG.
a=family tiptoeing in with cake, b=confetti frozen + shushing, c=party hat placed on sleeper + candle smoke to his nose."""
import math, os, struct, zlib

SCENE = "c"
W = H = 1024
S = 2
CW, CH = W * S, H * S
px = bytearray(CW * CH * 3)

def C(h): return bytes((int(h[1:3],16), int(h[3:5],16), int(h[5:7],16)))

def span(y, x0, x1, col):
    y = int(round(y*S)); x0 = int(round(x0*S)); x1 = int(round(x1*S))
    if y < 0 or y >= CH: return
    x0 = max(0,x0); x1 = min(CW-1,x1)
    if x1 < x0: return
    i = (y*CW+x0)*3
    px[i:i+(x1-x0+1)*3] = col*(x1-x0+1)

def rect(x0,y0,x1,y1,col):
    for yi in range(int(y0*S), int(y1*S)):
        span(yi/S, x0, x1, col)

def ellipse(cx,cy,rx,ry,col):
    for yi in range(int((cy-ry)*S), int((cy+ry)*S)+1):
        y = yi/S; t = (y-cy)/ry
        if abs(t) > 1: continue
        dx = rx*math.sqrt(1-t*t)
        span(y, cx-dx, cx+dx, col)

def poly(pts,col):
    ys=[p[1] for p in pts]
    for yi in range(int(min(ys)*S), int(max(ys)*S)+1):
        y=yi/S; nodes=[]; n=len(pts)
        for i in range(n):
            x0,y0=pts[i]; x1,y1=pts[(i+1)%n]
            if (y0<=y<y1) or (y1<=y<y0):
                nodes.append(x0+(y-y0)*(x1-x0)/(y1-y0))
        nodes.sort()
        for i in range(0,len(nodes)-1,2):
            span(y,nodes[i],nodes[i+1],col)

def line(x0,y0,x1,y1,w,col):
    steps=int(max(abs(x1-x0),abs(y1-y0),1)*1.6)+1
    for i in range(steps+1):
        t=i/steps
        ellipse(x0+(x1-x0)*t, y0+(y1-y0)*t, w/2, w/2, col)

def arc(cx,cy,rx,ry,a0,a1,w,col):
    steps=max(20,int(abs(a1-a0)*1.1)); prev=None
    for i in range(steps+1):
        a=math.radians(a0+(a1-a0)*i/steps)
        p=(cx+rx*math.cos(a), cy+ry*math.sin(a))
        if prev: line(prev[0],prev[1],p[0],p[1],w,col)
        prev=p

# warm palette
WALL=C("#f6dfba"); WALL2=C("#efcf9e"); FLOOR=C("#a96a3e"); FLOOR2=C("#95592f")
RUG=C("#b34a4a"); RUG2=C("#9c3d3d"); INK=C("#33241d"); WHITE=C("#fffaf0")
SKIN=C("#f2b98a"); SKIN2=C("#c97e52"); SKIN3=C("#f7cfa5")
CHAIR=C("#7a4a8c"); CHAIR2=C("#653b75"); CHAIR3=C("#8d5ba0")
SWEATER=C("#3e7d74"); SWEATER2=C("#33665e"); PANTS=C("#5b4a68"); SLIP=C("#c95f38")
HAIRW=C("#f4f1e8"); HAIRD=C("#d8d2c4")
RED=C("#e04b4b"); TEAL=C("#2fa8a0"); GOLD=C("#f6c945"); PINK=C("#ef7fa8")
BLUE=C("#4a7fb5"); GREEN=C("#5da65d"); PURPLE=C("#8d5ba0"); ORANGE=C("#f28c38")
BROWN=C("#4a3226"); GREY=C("#9aa3a8")

def background(bunting=True):
    rect(0,0,1024,690,WALL)
    for x in range(0,1024,170): rect(x,0,x+85,690,WALL2)
    rect(0,672,1024,1024,FLOOR)
    for y in (770,860,950): rect(0,y,1024,y+7,FLOOR2)
    rect(0,656,1024,680,C("#e3bd82"))
    ellipse(512,888,486,122,RUG); ellipse(512,888,424,100,RUG2); ellipse(512,888,362,80,RUG)
    # framed picture (simple hills) upper centre-left, keeps wall homey
    rect(408,86,616,196,C("#8a5a33")); rect(422,100,602,182,C("#bfe0ea"))
    ellipse(552,128,26,26,GOLD)
    poly([(422,182),(492,122),(548,182)],GREEN); poly([(502,182),(566,136),(602,182)],C("#478a47"))
    if bunting:
        cols=[RED,TEAL,GOLD,PINK,BLUE,GREEN,PURPLE,ORANGE]
        for (x0,x1,sag) in [(0,512,64),(512,1024,64)]:
            prev=None
            for i in range(33):
                t=i/32; x=x0+(x1-x0)*t; y=18+sag*4*t*(1-t)
                if prev: line(prev[0],prev[1],x,y,5,BROWN)
                prev=(x,y)
            for i in range(8):
                t=(i+0.5)/8; x=x0+(x1-x0)*t; y=18+sag*4*t*(1-t)
                poly([(x-30,y),(x+30,y),(x,y+58)],cols[(i+(0 if x0==0 else 3))%8])

def balloon(cx,cy,col,tilt=0):
    line(cx,cy+78,cx+tilt-14,cy+150,4,BROWN)
    line(cx+tilt-14,cy+150,cx+tilt+10,cy+215,4,BROWN)
    ellipse(cx,cy,58,72,col)
    ellipse(cx-20,cy-26,16,26,WHITE)
    poly([(cx-10,cy+68),(cx+10,cy+68),(cx,cy+84)],col)

def party_hat(cx,cy,col,tilt=0,s=1.0):
    tip=(cx+tilt,cy-104*s)
    poly([(cx-46*s,cy),(cx+46*s,cy),tip],col)
    # stripes
    for t,w in [(0.34,30),(0.62,19)]:
        y=cy-104*s*t; x=cx+tilt*t
        line(x-w*s,y,x+w*s,y,11*s,WHITE)
    ellipse(tip[0],tip[1],17*s,17*s,GOLD)

def cake(cx,cy,s=1.0,smoke_to=None):
    # plate + two layers + icing + cherries + 3 candles; cy = plate level
    ellipse(cx,cy,118*s,20*s,C("#d9dee2"))
    rect(cx-96*s,cy-62*s,cx+96*s,cy-4*s,PINK)
    ellipse(cx,cy-62*s,96*s,20*s,C("#f49abb"))
    rect(cx-72*s,cy-112*s,cx+72*s,cy-58*s,WHITE)
    ellipse(cx,cy-112*s,72*s,17*s,C("#fff3df"))
    for dx in (-52,-26,0,26,52):
        ellipse(cx+dx*s,cy-66*s,11*s,16*s,WHITE)  # icing drips
    for dx in (-58,-20,20,58):
        ellipse(cx+dx*s,cy-120*s,12*s,12*s,RED)
    for dx,col in [(-42,TEAL),(0,GOLD),(42,BLUE)]:
        rect(cx+dx*s-6*s,cy-162*s,cx+dx*s+6*s,cy-118*s,col)
        if smoke_to and dx==42: continue  # snuffed by a snore
        ellipse(cx+dx*s,cy-176*s,10*s,17*s,ORANGE)
        ellipse(cx+dx*s,cy-172*s,5*s,9*s,GOLD)
    if smoke_to:
        # one candle just snuffed by a snore: smoke curls toward grandpa's nose
        x,y=cx+42*s,cy-168*s; tx,ty=smoke_to
        for i in range(13):
            t=i/12
            xx=x+(tx-x)*t
            yy=y+(ty-y)*t - 46*math.sin(t*math.pi) + 20*math.sin(t*10.0)
            r=7+13*math.sin(t*math.pi)
            ellipse(xx,yy,r,r*0.82,C("#c3ccd1"))

def person(cx,base,h,skin,hair,shirt,bottom,hatcol,mouth="o",arms=(),dress=False,tiptoe=0,longhair=False):
    s=h/540.0
    hy=base-h+62*s; r=56*s
    # legs / shoes (tiptoe: one heel lifted, toe pointed)
    hipy=base-205*s
    if dress:
        line(cx-26*s,base-150*s,cx-40*s,base-14*s,30*s,skin)
        line(cx+26*s,base-150*s,cx+44*s,base-(44*s if tiptoe else 14*s),30*s,skin)
    else:
        line(cx-24*s,hipy,cx-42*s,base-16*s,40*s,bottom)
        line(cx+24*s,hipy,cx+46*s,base-(52*s if tiptoe else 16*s),40*s,bottom)
    ellipse(cx-48*s,base-10*s,34*s,15*s,INK)
    if tiptoe:
        line(cx+40*s,base-46*s,cx+72*s,base-16*s,24*s,INK)  # raised heel, toe pointed down
    else:
        ellipse(cx+52*s,base-10*s,34*s,15*s,INK)
    # body
    if dress:
        poly([(cx-52*s,hy+64*s),(cx+52*s,hy+64*s),(cx+88*s,base-140*s),(cx-88*s,base-140*s)],shirt)
        ellipse(cx,hy+70*s,54*s,34*s,shirt)
    else:
        poly([(cx-58*s,hy+58*s),(cx+58*s,hy+58*s),(cx+50*s,hipy+26*s),(cx-50*s,hipy+26*s)],shirt)
        ellipse(cx,hy+64*s,60*s,36*s,shirt)
        rect(cx-50*s,hipy-6*s,cx+50*s,hipy+30*s,bottom)
    # arms (endpoints absolute), sleeve then hand
    for (ex,ey) in arms:
        sx=cx+(52*s if ex>=cx else -52*s); sy=hy+82*s
        mx=(sx+ex)/2; my=(sy+ey)/2+16*s
        line(sx,sy,mx,my,36*s,shirt)
        line(mx,my,ex,ey,27*s,skin)
        ellipse(ex,ey,19*s,19*s,skin)
    # head
    if longhair:
        ellipse(cx,hy-6*s,r+14*s,r+22*s,hair)
        rect(cx-r-12*s,hy-20*s,cx-r+18*s,hy+118*s,hair)
        rect(cx+r-18*s,hy-20*s,cx+r+12*s,hy+118*s,hair)
    ellipse(cx,hy,r,r*1.06,skin)
    ellipse(cx-r,hy+6*s,13*s,18*s,skin); ellipse(cx+r,hy+6*s,13*s,18*s,skin)
    arc(cx,hy-8*s,r*0.98,r*0.92,180,360,30*s,hair)   # hair cap
    if longhair:  # fringe sweep so face stays clear of hair
        arc(cx,hy-16*s,r*0.92,r*0.80,185,355,20*s,hair)
    # wide surprised eyes + raised brows
    for dx in (-21,21):
        ellipse(cx+dx*s,hy+2*s,10*s,13*s,WHITE)
        ellipse(cx+dx*s,hy+4*s,5.5*s,7*s,INK)
        arc(cx+dx*s,hy-24*s,17*s,11*s,195,345,7*s,BROWN)
    ellipse(cx,hy+20*s,8*s,11*s,skin)  # nose hint (shadow tone below)
    arc(cx,hy+16*s,9*s,12*s,20,160,5*s,C("#c97e52"))
    ellipse(cx-36*s,hy+28*s,14*s,9*s,C("#f2a488")); ellipse(cx+36*s,hy+28*s,14*s,9*s,C("#f2a488"))
    if mouth=="o":
        ellipse(cx,hy+40*s,13*s,17*s,C("#7a3226"))
        ellipse(cx,hy+47*s,8*s,7*s,PINK)
    elif mouth=="smile":
        arc(cx,hy+28*s,24*s,18*s,25,155,8*s,C("#7a3226"))
    elif mouth=="shush":
        ellipse(cx,hy+40*s,10*s,12*s,C("#7a3226"))
        # finger pressed vertically to lips + hand
        line(cx+4*s,hy+64*s,cx+4*s,hy+20*s,14*s,C("#d98e5f"))
        ellipse(cx+8*s,hy+70*s,20*s,17*s,skin)
    if hatcol:
        party_hat(cx,hy-r*0.82,hatcol,tilt=14*s,s=s)

def zzz(x,y):
    # three growing Z's drifting up-right from the sleeper
    for (dx,dy,s,w) in [(0,0,30,10),(52,-52,44,13),(122,-122,62,16)]:
        zx,zy=x+dx,y+dy
        line(zx,zy,zx+s,zy,w,BLUE)
        line(zx+s,zy,zx,zy+s,w,BLUE)
        line(zx,zy+s,zx+s,zy+s,w,BLUE)

def grandpa(hat=False):
    cx=512
    # favourite armchair
    ellipse(cx,918,238,42,RUG2)
    rect(cx-196,318,cx+196,790,CHAIR)
    ellipse(cx,330,196,86,CHAIR)
    ellipse(cx,470,158,190,CHAIR2)            # inner back cushion
    for dx in (-196,196):                     # wing sides
        ellipse(cx+dx,470,52,190,CHAIR3)
    # slumped body in sweater, belly out
    ellipse(cx+6,612,132,138,SWEATER)
    ellipse(cx+6,648,104,96,SWEATER2)
    # arms limp on chair arms
    line(cx-104,566,cx-196,668,52,SWEATER); line(cx+116,566,cx+202,660,52,SWEATER)
    ellipse(cx-202,682,27,22,SKIN3); ellipse(cx+208,674,27,22,SKIN3)
    # chair arms over sleeves' ends
    rect(cx-238,640,cx-150,806,CHAIR); ellipse(cx-194,644,46,34,CHAIR3)
    rect(cx+150,640,cx+238,806,CHAIR); ellipse(cx+194,644,46,34,CHAIR3)
    ellipse(cx-202,682,27,22,SKIN3); ellipse(cx+208,674,27,22,SKIN3)  # hands on top
    # legs sprawled, slippers
    line(cx-62,716,cx-118,862,62,PANTS); line(cx+74,716,cx+132,856,62,PANTS)
    ellipse(cx-136,884,56,26,SLIP); ellipse(cx+152,878,56,26,SLIP)
    ellipse(cx-118,872,30,18,SKIN3); ellipse(cx+134,866,30,18,SKIN3)
    # head slumped sideways (offset + tilt faked with asymmetric features)
    hx,hy=cx+34,402
    ellipse(hx-88,hy+16,20,28,SKIN3); ellipse(hx+92,hy+2,20,28,SKIN3)  # ears
    ellipse(hx,hy,94,100,SKIN3)
    # white side hair, bald dome
    ellipse(hx-86,hy-18,22,40,HAIRW); ellipse(hx+90,hy-32,22,40,HAIRW)
    ellipse(hx-70,hy-52,30,22,HAIRW); ellipse(hx+74,hy-64,30,22,HAIRW)
    # big white beard
    ellipse(hx+2,hy+88,76,72,HAIRW)
    ellipse(hx+2,hy+116,54,48,HAIRD)
    ellipse(hx+2,hy+80,62,54,HAIRW)
    # bushy brows, firmly closed eyes (downward arcs)
    line(hx-56,hy-36,hx-18,hy-29,12,HAIRW); line(hx+22,hy-44,hx+60,hy-38,12,HAIRW)
    arc(hx-37,hy-14,26,18,15,165,9,INK)
    arc(hx+41,hy-22,26,18,15,165,9,INK)
    # glasses slipped askew down the nose
    arc(hx-37,hy-2,34,30,0,360,6,BROWN); arc(hx+45,hy-12,34,30,0,360,6,BROWN)
    line(hx-3,hy-10,hx+11,hy-16,6,BROWN)
    # nose + open snoring mouth in beard
    ellipse(hx+4,hy+22,17,24,C("#eebd93"))
    ellipse(hx+4,hy+58,19,24,C("#7a3226"))
    ellipse(hx+4,hy+70,12,10,PINK)
    ellipse(hx-62,hy+34,20,12,C("#f2a488")); ellipse(hx+70,hy+24,20,12,C("#f2a488"))
    if hat:
        party_hat(hx+30,hy-88,RED,tilt=52,s=1.12)
    zzz(cx+150,300)

def confetti():
    cols=[RED,TEAL,GOLD,PINK,BLUE,GREEN,PURPLE,ORANGE]
    for i in range(90):
        # deterministic scatter, denser up top, none over grandpa's face
        x=(i*197+83)%1000+12; y=(i*149+37)%560+24
        if 400<x<680 and 280<y<540: continue
        if (x<250 or x>770) and 330<y<560: continue  # keep off family faces
        col=cols[i%8]
        if i%3==0: ellipse(x,y,9,6,col)
        elif i%3==1: line(x-11,y,x+11,y+7,8,col)
        else: poly([(x,y-11),(x+11,y+8),(x-11,y+8)],col)

def render():
    background()
    if SCENE=="a":
        balloon(88,238,TEAL,10); balloon(946,222,RED,-10)
        # left: mum tiptoeing in carrying the cake toward him
        person(168,918,540,SKIN,BROWN,TEAL,BLUE,PINK,mouth="o",dress=True,longhair=True,
               tiptoe=1,arms=[(252,596),(300,586)])
        cake(316,578,0.92)
        # right: dad frozen mid-shout, arms flung up
        person(862,918,560,SKIN2,C("#2c211b"),ORANGE,C("#3e5a78"),BLUE,mouth="o",
               arms=[(768,392),(956,380)])
        grandpa()
        # front-right kid shushing dad
        person(716,972,380,SKIN3,C("#6b4226"),GOLD,RED,TEAL,mouth="shush",
               arms=[(700,748),(796,812)])
        cake(316,578,0.92)  # cake in front of chair arm edge, clearly carried in
    elif SCENE=="b":
        balloon(82,250,PINK,12); balloon(950,238,TEAL,-12)
        # both adults shushing each other, frozen
        person(162,922,548,SKIN,BROWN,RED,BLUE,GOLD,mouth="shush",dress=True,longhair=True,
               tiptoe=1,arms=[(176,548),(258,610)])
        person(868,922,560,SKIN2,C("#2c211b"),BLUE,C("#3e5a78"),RED,mouth="shush",
               arms=[(854,540),(772,612)])
        grandpa()
        # kid front-left, party popper just fired, arms up
        person(300,976,386,SKIN3,C("#6b4226"),GREEN,ORANGE,TEAL,mouth="o",
               arms=[(218,730),(362,704)])
        poly([(202,730),(170,664),(232,670)],GOLD)  # popper cone
        line(182,690,220,694,10,TEAL)
        # cake waiting on a little side table, front right
        rect(792,806,806,946,BROWN); rect(896,806,910,946,BROWN)
        ellipse(851,806,104,20,C("#8a5a33"))
        cake(851,792,0.82)
        confetti()  # frozen mid-air over everything except his face
    else:
        balloon(86,244,GOLD,10); balloon(948,228,PINK,-10)
        # left: mum holding cake close, one candle snuffed by his snore
        person(166,918,540,SKIN,BROWN,PURPLE,BLUE,TEAL,mouth="o",dress=True,longhair=True,
               tiptoe=1,arms=[(248,606),(298,596)])
        # right: dad shushing, watching the hat go on
        person(878,918,560,SKIN2,C("#2c211b"),TEAL,C("#3e5a78"),ORANGE,mouth="shush",
               arms=[(864,540),(790,624)])
        grandpa(hat=True)  # tilted party hat gently placed on the sleeper
        cake(312,588,0.92,smoke_to=(548,428))
        # kid on tiptoe at his side, hand just leaving the hat
        person(742,958,430,SKIN3,C("#6b4226"),RED,BLUE,GOLD,mouth="smile",
               tiptoe=1,arms=[(648,392),(812,800)])
    # downsample 2x
    out=bytearray(W*H*3)
    for y in range(H):
        r0=(2*y)*CW*3; r1=(2*y+1)*CW*3; o=y*W*3
        for x in range(W):
            i0=r0+6*x; i1=r1+6*x; j=o+3*x
            out[j]=(px[i0]+px[i0+3]+px[i1]+px[i1+3])>>2
            out[j+1]=(px[i0+1]+px[i0+4]+px[i1+1]+px[i1+4])>>2
            out[j+2]=(px[i0+2]+px[i0+5]+px[i1+2]+px[i1+5])>>2
    return bytes(out)

def write_png(path,rgb):
    raw=b"".join(b"\x00"+rgb[y*W*3:(y+1)*W*3] for y in range(H))
    def chunk(tag,data):
        return struct.pack(">I",len(data))+tag+data+struct.pack(">I",zlib.crc32(tag+data)&0xffffffff)
    png=(b"\x89PNG\r\n\x1a\n"
         +chunk(b"IHDR",struct.pack(">IIBBBBB",W,H,8,2,0,0,0))
         +chunk(b"IDAT",zlib.compress(raw,9))+chunk(b"IEND",b""))
    with open(path,"wb") as f: f.write(png)
    return len(png)

if __name__=="__main__":
    rgb=render()
    here=os.path.dirname(os.path.abspath(__file__))
    n=write_png(os.path.join(here,SCENE+".png"),rgb)
    print("wrote",SCENE+".png",n,"bytes")
    try:
        os.makedirs("/output",exist_ok=True)
        write_png("/output/entry.png",rgb)
        print("wrote /output/entry.png")
    except OSError:
        pass
