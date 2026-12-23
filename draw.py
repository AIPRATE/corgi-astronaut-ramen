#!/usr/bin/env python3
"""
Corgi astronaut slurping ramen in zero gravity — original PIL illustration.

Polish rounds:
  v1: big corgi + helmet + ramen cup rendered; Earth hidden behind body,
      noodles a tangle, egg behind ear, collar read as a plate, ears
      poked outside the helmet bubble.
  v2: Earth raised so blue/green/clouds show either side of the suit,
      noodles respaced into a lifted bundle, chopsticks lengthened,
      hero noodle strand stuck on the glass in front of the tongue,
      egg/chili moved clear, ears shortened, helmet enlarged.
  final: muted nebula + crescent moon in the window, smaller collar
      with orange stripe, scallions on the soup, floating bone biscuit.
"""
import math, random
from PIL import Image, ImageDraw, ImageFilter

W = H = 1024
random.seed(42)

NAVY=(10,16,52); NAVY2=(24,32,86)
ORANGE=(245,140,40); ORANGE_D=(214,102,22); CREAM=(255,246,230)
WHITE=(255,255,255); PINK=(255,120,150); PINK_L=(255,178,195)
BROWN=(70,38,24); RED=(232,52,52); YELLOW=(255,205,60)
CYAN=(150,225,255); BLUE=(45,130,235)

def lerp(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))

def thick(d, pts, color, width):
    d.line(pts, fill=color, width=width, joint="curve")
    r=width//2
    for x,y in (pts[0],pts[-1]):
        d.ellipse([x-r,y-r,x+r,y+r], fill=color)

def ellipse(d, cx,cy,rx,ry, **kw):
    d.ellipse([cx-rx,cy-ry,cx+rx,cy+ry], **kw)

def rot_ellipse(img, cx,cy,rx,ry,angle,fill,outline=None,width=1):
    pad=max(rx,ry)+width+4
    layer=Image.new("RGBA",(pad*2,pad*2),(0,0,0,0))
    ld=ImageDraw.Draw(layer)
    ld.ellipse([pad-rx,pad-ry,pad+rx,pad+ry], fill=fill, outline=outline, width=width)
    layer=layer.rotate(angle, expand=False, resample=Image.BICUBIC)
    img.alpha_composite(layer,(int(cx-pad),int(cy-pad)))

def star(d,cx,cy,r,color=(255,255,210)):
    pts=[]
    for i in range(8):
        ang=math.pi*i/4 - math.pi/2
        rad=r if i%2==0 else r*0.32
        pts.append((cx+rad*math.cos(ang), cy+rad*math.sin(ang)))
    d.polygon(pts, fill=color)

def noodle(d, x0,y0, x1,y1, amp=26, waves=3.2, color=(255,214,110), width=13):
    pts=[]
    for i in range(61):
        t=i/60
        x=x0+(x1-x0)*t + math.sin(t*waves*2*math.pi)*amp*(1-t*0.3)
        y=y0+(y1-y0)*t
        pts.append((x,y))
    thick(d, pts, (232,160,50), width+5)
    thick(d, pts, color, width)

def main():
    img=Image.new("RGBA",(W,H),NAVY+(255,))
    d=ImageDraw.Draw(img,"RGBA")
    # background gradient
    for y in range(H):
        d.line([(0,y),(W,y)], fill=lerp(NAVY,NAVY2,y/H)+(255,))
    for _ in range(160):
        x,y=random.uniform(0,W),random.uniform(0,H)
        r=random.uniform(1,3.2)
        d.ellipse([x-r,y-r,x+r,y+r], fill=(255,255,255,random.randint(90,230)))
    for x,y,r in [(90,120,16),(930,110,20),(880,880,15),(80,900,18),(960,480,13)]:
        star(d,x,y,r)

    # --- round spaceship window ---
    wx,wy,wr=512,430,405
    ellipse(d,wx,wy,wr+26,wr+26, fill=(90,105,140))
    ellipse(d,wx,wy,wr+10,wr+10, fill=(190,205,230))
    ellipse(d,wx,wy,wr,wr, fill=(18,40,115))
    # clip layer for window interior
    win=Image.new("RGBA",(W,H),(0,0,0,0)); wd=ImageDraw.Draw(win)
    for _ in range(90):
        x,y=random.uniform(wx-wr,wx+wr),random.uniform(wy-wr,wy+wr)
        if (x-wx)**2+(y-wy)**2<wr**2:
            r=random.uniform(1,3); wd.ellipse([x-r,y-r,x+r,y+r],fill=(255,255,255,220))
    for cx,cy,rx,ry,col in [(300,210,190,80,(52,52,138,255)),(730,180,170,70,(30,80,150,255)),(512,330,260,90,(40,48,128,255))]:
        ellipse(wd,cx,cy,rx,ry, fill=col)
    ellipse(wd,772,152,34,34, fill=(255,240,190))
    ellipse(wd,791,141,30,30, fill=(30,80,150))
    # Earth: big blue limb at bottom of window
    ellipse(wd,512,815,500,400, fill=BLUE)
    ellipse(wd,512,815,500,400, outline=(140,215,255), width=10)
    for cx,cy,rx,ry,a in [(190,630,88,58,20),(840,615,88,58,-15),(430,790,160,65,10),(855,760,95,52,25),(175,780,95,52,-20)]:
        rot_ellipse(win,cx,cy,rx,ry,a,(70,200,120,255))
    for cx,cy,rx,ry,a in [(200,545,115,28,12),(825,530,115,28,-10),(500,730,170,34,6),(800,685,110,26,18),(215,700,105,25,-14)]:
        rot_ellipse(win,cx,cy,rx,ry,a,(255,255,255,235))
    mask=Image.new("L",(W,H),0); md=ImageDraw.Draw(mask)
    md.ellipse([wx-wr,wy-wr,wx+wr,wy+wr],fill=255)
    win.putalpha(mask); img.alpha_composite(win)
    d=ImageDraw.Draw(img,"RGBA")
    ellipse(d,wx,wy,wr,wr, outline=(210,225,245), width=8)
    for i in range(12):
        a=i*math.pi/6
        x,y=wx+(wr+17)*math.cos(a), wy+(wr+17)*math.sin(a)
        ellipse(d,x,y,9,9, fill=(70,82,115), outline=(220,232,250), width=3)

    # --- floating food (behind corgi, edges) ---
    # narutomaki top-right
    ellipse(d,868,238,52,52, fill=WHITE, outline=(240,180,190), width=6)
    pts=[(868+ (6+26*t)*math.cos(t*4.2*math.pi), 238+(6+26*t)*math.sin(t*4.2*math.pi)) for t in [i/60 for i in range(61)]]
    thick(d,pts,PINK,11)
    # chili bottom-left
    thick(d,[(95,815),(150,880),(235,905)],RED,36)
    thick(d,[(95,815),(82,782)],(50,180,80),16)
    ellipse(d,150,868,30,8, fill=(255,140,140))
    # egg top-left
    rot_ellipse(img,892,392,66,50,-18,(255,255,255,255),(235,220,200,255),4)
    d=ImageDraw.Draw(img,"RGBA")
    ellipse(d,892,392,27,27, fill=(255,180,40), outline=(240,140,20), width=4)
    ellipse(d,883,382,9,7, fill=(255,225,150))

    # --- spacesuit body ---
    # legs / boots floating
    rot_ellipse(img,330,905,95,58,24,(245,248,252,255),(170,185,210,255),6)
    rot_ellipse(img,640,915,95,58,-20,(245,248,252,255),(170,185,210,255),6)
    d=ImageDraw.Draw(img,"RGBA")
    rot_ellipse(img,268,935,62,40,24,(240,110,35,255))
    rot_ellipse(img,705,940,62,40,-20,(240,110,35,255))
    d=ImageDraw.Draw(img,"RGBA")
    # torso
    ellipse(d,478,790,235,205, fill=(248,250,253), outline=(165,182,208), width=7)
    # belly panel
    d.rounded_rectangle([378,735,578,905], radius=42, fill=(225,238,250), outline=(160,185,215), width=5)
    for i,(cx,col) in enumerate([(425,RED),(478,YELLOW),(531,(60,205,120))]):
        ellipse(d,cx,785,20,20, fill=col, outline=(120,140,170), width=4)
        ellipse(d,cx-6,778,6,5, fill=WHITE)
    d.rounded_rectangle([425,835,531,878], radius=14, fill=(35,60,110))
    for i in range(4):
        d.rounded_rectangle([440+i*22,848,454+i*22,866], radius=4, fill=CYAN)
    # orange chest stripe + mission patch
    thick(d,[(300,700),(478,665),(656,700)],(245,120,35),30)
    ellipse(d,322,852,40,40, fill=(35,90,190), outline=YELLOW, width=6)
    star(d,322,844,18,YELLOW)
    thick(d,[(302,874),(342,874)],RED,8)

    # left arm waving up
    thick(d,[(300,730),(185,650),(150,540)],(165,182,208),94)
    thick(d,[(300,730),(185,650),(150,540)],(248,250,253),80)
    thick(d,[(162,568),(153,542)],(245,120,35),84)
    # left paw (orange) waving
    ellipse(d,142,505,56,62, fill=ORANGE, outline=ORANGE_D, width=6)
    for dx in (-32,0,32):
        ellipse(d,142+dx,448,17,26, fill=ORANGE, outline=ORANGE_D, width=5)
    ellipse(d,142,522,28,24, fill=PINK_L)

    # right arm reaching to chopsticks
    thick(d,[(640,735),(735,640),(745,545)],(165,182,208),96)
    thick(d,[(640,735),(735,640),(745,545)],(248,250,253),82)
    thick(d,[(722,592),(740,552)],(245,120,35),86)
    thick(d,[(728,584),(742,556)],(248,250,253),82)

    # --- corgi head ---
    hx,hy=470,395
    # ears (big, behind head)
    for sgn in (-1,1):
        ex=hx+sgn*185
        d.polygon([(ex-sgn*20,hy-120),(ex+sgn*92,hy-248),(ex+sgn*115,hy-55)], fill=ORANGE, outline=ORANGE_D, width=7)
        d.polygon([(ex+sgn*15,hy-125),(ex+sgn*80,hy-208),(ex+sgn*88,hy-85)], fill=PINK_L)
    ellipse(d,hx,hy,215,195, fill=ORANGE, outline=ORANGE_D, width=7)
    # white forehead blaze + muzzle
    rot_ellipse(img,hx,hy-105,62,105,0,(255,246,230,255))
    d=ImageDraw.Draw(img,"RGBA")
    ellipse(d,hx,hy+88,128,92, fill=CREAM)
    ellipse(d,hx-118,hy+55,72,58, fill=CREAM)
    ellipse(d,hx+118,hy+55,72,58, fill=CREAM)
    # rosy cheeks
    ellipse(d,hx-150,hy+62,42,28, fill=(255,150,150,190))
    ellipse(d,hx+150,hy+62,42,28, fill=(255,150,150,190))
    # eyes: big, shiny, looking right toward noodle
    for sgn in (-1,1):
        ex=hx+sgn*92
        ellipse(d,ex,hy-28,34,44, fill=BROWN)
        ellipse(d,ex+12,hy-46,13,16, fill=WHITE)
        ellipse(d,ex+16,hy-12,7,9, fill=WHITE)
    # happy brows
    thick(d,[(hx-128,hy-92),(hx-92,hy-108),(hx-56,hy-92)],ORANGE_D,11)
    thick(d,[(hx+56,hy-92),(hx+92,hy-108),(hx+128,hy-92)],ORANGE_D,11)
    # nose
    ellipse(d,hx,hy+42,42,30, fill=(45,30,28))
    ellipse(d,hx-14,hy+32,14,9, fill=(150,130,125))
    # open happy mouth + tongue licking right (toward glass noodle)
    d.pieslice([hx-72,hy+52,hx+72,hy+150], start=8, end=172, fill=(120,45,45))
    rot_ellipse(img,hx+38,hy+128,52,34,-18,(255,110,140,255))
    d=ImageDraw.Draw(img,"RGBA")
    thick(d,[(hx+12,hy+112),(hx+66,hy+138)],(225,80,110),7)

    # suit collar ring under helmet
    ellipse(d,hx,652,142,36, fill=(200,215,235), outline=(140,160,190), width=6)
    ellipse(d,hx,645,142,30, fill=(235,242,250), outline=(150,170,200), width=5)
    d.arc([hx-142,645-30,hx+142,645+30], start=15, end=165, fill=(245,120,35), width=9)

    # --- helmet bubble ---
    helm=Image.new("RGBA",(W,H),(0,0,0,0)); hd=ImageDraw.Draw(helm)
    ellipse(hd,hx,hy-18,296,296, fill=(170,225,255,42), outline=(205,240,255,255), width=11)
    ellipse(hd,hx,hy-18,280,280, outline=(255,255,255,110), width=4)
    # reflections
    hd.arc([hx-272,hy-290,hx+272,hy+254], start=128, end=172, fill=(255,255,255,235), width=22)
    hd.arc([hx-272,hy-290,hx+272,hy+254], start=18, end=52, fill=(255,255,255,150), width=15)
    ellipse(hd,hx-205,hy-215,26,14, fill=(255,255,255,230))
    img.alpha_composite(helm)
    d=ImageDraw.Draw(img,"RGBA")

    # --- ramen cup floating right ---
    cx,cy=800,730
    # noodles escaping upward first (behind chopsticks, in front of cup rim later redrawn strands)
    noodle(d,cx-80,cy-70, 662,452, amp=17, waves=3.0)
    noodle(d,cx-35,cy-85, 688,438, amp=17, waves=3.2)
    noodle(d,cx+15,cy-85, 716,442, amp=17, waves=2.8)
    noodle(d,cx+65,cy-75, 748,462, amp=16, waves=3.1)
    noodle(d,cx+105,cy-55, 852,505, amp=15, waves=2.6)
    # cup body
    d.polygon([(cx-135,cy-70),(cx+135,cy-70),(cx+102,cy+150),(cx-102,cy+150)], fill=RED, outline=(170,30,30), width=6)
    d.polygon([(cx-135,cy-70),(cx+135,cy-70),(cx+126,cy+5),(cx-126,cy+5)], fill=(255,245,225))
    ellipse(d,cx,cy-70,135,40, fill=(255,190,90), outline=(200,120,40), width=6)
    ellipse(d,cx,cy-70,112,30, fill=(255,214,110))
    # noodle squiggles on soup
    for off in (-60,0,60):
        pts=[(cx+off-42+i*7, cy-70+math.sin(i*1.4)*9) for i in range(13)]
        thick(d,pts,(240,175,70),9)
    # cup label: little planet + stripes
    ellipse(d,cx,cy+72,46,46, fill=WHITE)
    ellipse(d,cx,cy+72,34,34, fill=BLUE)
    rot_ellipse(img,cx-8,cy+62,20,12,20,(70,200,120,255)); d=ImageDraw.Draw(img,"RGBA")
    thick(d,[(cx-62,cy+92),(cx+62,cy+52)],YELLOW,10)
    thick(d,[(cx-100,cy+128),(cx+100,cy+128)],YELLOW,14)

    # chopsticks from right paw to noodles
    thick(d,[(752,552),(660,432)],(120,66,30),16)
    thick(d,[(776,534),(700,426)],(150,88,40),16)
    # right paw gripping
    ellipse(d,752,540,50,46, fill=ORANGE, outline=ORANGE_D, width=6)
    for dx,dy in [(-30,-18),(2,-30),(32,-14)]:
        ellipse(d,752+dx,540+dy,16,20, fill=ORANGE, outline=ORANGE_D, width=5)
    ellipse(d,752,556,24,18, fill=PINK_L)

    # noodle splat on helmet glass (the joke): wavy strand stuck to glass by tongue
    pts=[(614+math.sin(i*1.6)*14, 462+i*12) for i in range(11)]
    thick(d,pts,(232,160,50),21); thick(d,pts,(255,214,110),15)
    ellipse(d,614,460,18,14, fill=(255,214,110), outline=(232,160,50), width=4)
    ellipse(d,614,585,15,11, fill=(255,190,80), outline=(235,150,45), width=3)
    # broth droplets floating
    for x,y,r in [(700,360,13),(640,320,9),(760,330,10),(610,560,11),(880,420,12),(240,330,10),(300,180,9)]:
        ellipse(d,x,y,r,r, fill=(255,190,80), outline=(235,150,45), width=3)
        ellipse(d,x-r//3,y-r//3,max(3,r//3),max(3,r//3), fill=(255,240,200))
    # hearts of joy
    for cxh,cyh,s in [(205,395,20),(905,600,17)]:
        d.polygon([(cxh,cyh+s),(cxh-s,cyh-s//3),(cxh-s//2,cyh-s),(cxh,cyh-s//2),(cxh+s//2,cyh-s),(cxh+s,cyh-s//3)], fill=PINK)
        ellipse(d,cxh-s//2,cyh-s//2,s//2,s//2, fill=PINK)
        ellipse(d,cxh+s//2,cyh-s//2,s//2,s//2, fill=PINK)

    for x,y in [(738,658),(795,670),(848,655),(768,650)]:
        ellipse(d,x,y,8,5, fill=(190,240,200), outline=(45,175,90), width=4)
    # floating bone biscuit, bottom-right
    thick(d,[(862,952),(928,918)],(255,230,190),30)
    for x,y in [(852,938),(858,966),(938,904),(944,932)]:
        ellipse(d,x,y,19,19, fill=(255,230,190))
    img.convert("RGB").save("entry.png", optimize=True)
    print("entry.png", img.size)

if __name__=="__main__":
    main()
