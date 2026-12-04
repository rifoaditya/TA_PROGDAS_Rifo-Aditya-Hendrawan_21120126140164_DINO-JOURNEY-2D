import math
import pygame
from settings import W, H, screen, SMALL, text, polygon

def background(offset, t):
    # Smooth day-night cycle: full daylight at the start, midnight halfway
    # through the cycle, then a gradual sunrise. The 100-second cycle repeats.
    day_phase=(t%100.0)/100.0
    daylight=(math.cos(day_phase*2*math.pi)+1)*0.5
    daylight=max(0.0,min(1.0,daylight))
    def blend_color(day_col,night_col,factor):
        return tuple(int(night_col[i]+(day_col[i]-night_col[i])*factor) for i in range(3))

    # Sky gradient transitions continuously between warm daytime and deep night.
    sky_top=blend_color((91,157,211),(13,20,49),daylight)
    sky_bottom=blend_color((238,190,132),(54,48,83),daylight)
    # Draw the sky gradient in horizontal bands instead of 620 individual
    # lines every frame. This keeps the same visual transition with far fewer
    # draw calls and reduces frame-time spikes on slower computers.
    screen.fill(sky_top)
    bands = 40
    for band in range(bands):
        y0 = band * H // bands
        y1 = (band + 1) * H // bands
        k = (y0 + y1) * 0.5 / H
        col = tuple(int(sky_top[i] + (sky_bottom[i] - sky_top[i]) * k)
                    for i in range(3))
        pygame.draw.rect(screen, col, (0, y0, W, y1 - y0))

    # Stars fade in naturally after sunset and remain fixed in the sky.
    star_alpha=int((1.0-daylight)*230)
    if star_alpha>8:
        for i in range(58):
            sx=(i*197+53)%W
            sy=24+(i*83)%205
            twinkle=0.55+0.45*math.sin(t*2.1+i*1.7)
            radius=1 if i%4 else 2
            if twinkle*(star_alpha/230)>0.28:
                pygame.draw.circle(screen,blend_color((255,255,255),(255,235,190),daylight),
                                   (sx,sy),radius)

    # Sun sinks toward the horizon during sunset; moon rises during night.
    sun_y=int(120+190*(1.0-daylight))
    sun_radius=max(0,int(70*daylight))
    if sun_radius>2:
        pygame.draw.circle(screen,(255,177,100),(850,sun_y),sun_radius)
        pygame.draw.circle(screen,(255,224,163),(850,sun_y),max(2,int(sun_radius*.62)))
    moon_alpha=1.0-daylight
    if moon_alpha>0.12:
        moon_col=blend_color((255,246,220),(238,231,199),moon_alpha)
        pygame.draw.circle(screen,moon_col,(235,128),int(34*moon_alpha))
        pygame.draw.circle(screen,sky_top,(249,116),int(30*moon_alpha))

    # Weather mood cycles through clear dusk, cloud cover, dusty wind and storm haze.
    weather=int(t//16)%4
    cloud_shift=int(t*(13 if weather!=2 else 28))%1450
    cloud_sets=[
        ([(90,115,1.0),(390,165,.72),(760,105,.88),(1120,180,.68)],(231,174,157)),
        ([(40,145,1.2),(310,110,1.0),(650,160,1.15),(1000,125,1.0)],(176,139,150)),
        ([(130,95,.9),(500,135,1.1),(890,90,.85)],(201,151,120)),
        ([(70,150,1.3),(420,100,1.2),(800,155,1.25),(1150,115,1.1)],(133,120,139))
    ]
    cloud_color=blend_color(cloud_sets[weather][1],(74,76,104),daylight)
    for j,(cx,cy,sc) in enumerate(cloud_sets[weather][0]):
        xx=(cx-cloud_shift+j*360)%1450-170
        for ox,oy,rr in [(0,8,23),(25,0,30),(55,10,24),(28,17,25)]:
            pygame.draw.circle(screen,cloud_color,(int(xx+ox*sc),int(cy+oy*sc)),max(2,int(rr*sc)))
    if weather==2:
        # windblown sand streaks across the far sky
        for i in range(13):
            sx=(i*113-int(t*95))%1250-80
            sy=210+(i*37)%150
            pygame.draw.line(screen,(219,166,126),(sx,sy),(sx+18+(i*7)%25,sy-2),2)
    elif weather==3:
        # distant rain curtains, subtle enough not to obscure the runner
        for i in range(9):
            sx=(i*151-int(t*75))%1250-80
            pygame.draw.line(screen,(125,145,158),(sx,265),(sx-12,310),1)
    # far mesa silhouettes, parallax
    for layer,basey,col,amp,spd in [(0,330,(107,75,103),100,.12),(1,390,(147,83,68),80,.28),(2,455,(177,104,65),55,.55)]:
        step=260
        shift=int(offset*spd)%step
        for i in range(-1,6):
            x=i*step-shift
            w=210
            points=[(x,basey),(x+18,basey-amp*.55),(x+65,basey-amp),(x+160,basey-amp),(x+190,basey-amp*.55),(x+w,basey)]
            polygon(points,col)
    # A distant steam train crosses the canyon at a slower parallax speed.
    train_x=(W+420-int(t*42))%(W+620)-220
    train_y=366
    pygame.draw.rect(screen,(66,48,48),(int(train_x),train_y,142,28))
    pygame.draw.rect(screen,(91,61,51),(int(train_x+8),train_y-17,38,18))
    pygame.draw.rect(screen,(44,38,39),(int(train_x+112),train_y-13,30,41))
    pygame.draw.circle(screen,(42,34,32),(int(train_x+27),train_y+31),9)
    pygame.draw.circle(screen,(42,34,32),(int(train_x+111),train_y+31),9)
    pygame.draw.line(screen,(191,125,72),(int(train_x+5),train_y+5),(int(train_x+136),train_y+5),2)
    for puff in range(3):
        puff_x=train_x+126+puff*18-int((t*13+puff*7)%34)
        puff_y=train_y-27-puff*12
        pygame.draw.circle(screen,(178,151,145),(int(puff_x),int(puff_y)),max(3,9-puff*2))
    # Western town district: each scrolling block has a different landmark.
    # Buildings stay behind the running lane and use a shared dusty palette.
    shift=int(offset*.8)%600
    district=int(offset*.8//600)
    for i in range(-1,3):
        x=i*600-shift+35
        style=(district+i)%5
        wall=[(104,58,43),(118,70,48),(91,57,49),(126,83,54),(88,62,51)][style]
        roof=[(63,39,36),(75,43,35),(55,43,40),(84,49,36),(60,47,42)][style]
        # Main street building changes between saloon, hotel, sheriff office,
        # general store and chapel instead of repeating one identical saloon.
        pygame.draw.rect(screen,wall,(x+55,335,190,135))
        if style in (0,1,3):
            polygon([(x+42,335),(x+150,278),(x+258,335)],roof)
            pygame.draw.rect(screen,(165,112,70),(x+48,329,204,8))
        elif style==2:
            pygame.draw.rect(screen,roof,(x+45,318,210,20))
            pygame.draw.rect(screen,(155,108,71),(x+65,300,170,18))
            pygame.draw.rect(screen,roof,(x+78,284,144,18))
        else:
            polygon([(x+55,335),(x+150,292),(x+245,335)],roof)
            pygame.draw.rect(screen,(166,126,87),(x+135,270,30,26))
            polygon([(x+130,270),(x+150,248),(x+170,270)],roof)
        # Veranda, posts, door and varied windows
        pygame.draw.rect(screen,(187,137,86),(x+45,350,210,7))
        for px in (x+58,x+112,x+198,x+242):
            pygame.draw.rect(screen,(76,45,34),(px,354,7,116))
        pygame.draw.rect(screen,(57,37,31),(x+132,382,37,88))
        for wx in (x+78,x+190):
            pygame.draw.rect(screen,(63,43,34),(wx,360,30,34))
            pygame.draw.rect(screen,(211,157,91),(wx+4,364,22,26),2)
            pygame.draw.line(screen,(211,157,91),(wx+15,364),(wx+15,390),2)
        sign=["SALOON","HOTEL","SHERIFF","STORE","CHAPEL"][style]
        text(sign,x+150,315 if style!=4 else 303,SMALL,(246,197,128),True)
        # Small neighbouring storefront makes the street feel populated.
        side_x=x+300
        pygame.draw.rect(screen,(100,58,43),(side_x,365,118,105))
        polygon([(side_x-8,365),(side_x+59,329),(side_x+126,365)],(65,42,35))
        pygame.draw.rect(screen,(58,39,31),(side_x+17,389,30,42))
        pygame.draw.rect(screen,(58,39,31),(side_x+68,389,32,42))
        pygame.draw.rect(screen,(179,126,77),(side_x+10,375,98,6))
        # Landmark silhouettes rotate through water tower, gallows, telegraph
        # poles, a covered wagon and a windmill across successive blocks.
        landmark=(district+i)%5
        lx=x+475
        if landmark==0:  # water tower
            pygame.draw.line(screen,(68,45,35),(lx+12,350),(lx+12,470),6)
            pygame.draw.line(screen,(68,45,35),(lx+72,350),(lx+72,470),6)
            pygame.draw.rect(screen,(115,70,47),(lx,300,84,55))
            pygame.draw.ellipse(screen,(158,105,66),(lx,290,84,22))
        elif landmark==1:  # grounded telegraph pole
            # One pole per district, set behind the buildings and anchored
            # into the soil. Short cross-arm and insulators stay at the top.
            pygame.draw.line(screen,(48,34,29),(lx+3,292),(lx+3,476),11)
            pygame.draw.line(screen,(112,72,45),(lx,294),(lx,474),6)
            pygame.draw.line(screen,(171,119,73),(lx-2,300),(lx-2,466),2)
            pygame.draw.line(screen,(62,42,32),(lx-24,306),(lx+30,306),7)
            for ins_x in (lx-18,lx+24):
                pygame.draw.line(screen,(52,39,33),(ins_x,300),(ins_x,312),3)
            # The cable joins the cross-arm, never cuts across the town facade.
            pygame.draw.line(screen,(48,42,39),(lx+3,306),(lx+145,321),2)
        elif landmark==2:  # covered wagon
            pygame.draw.circle(screen,(54,39,32),(lx+22,448),18,4)
            pygame.draw.circle(screen,(54,39,32),(lx+91,448),18,4)
            pygame.draw.rect(screen,(113,73,47),(lx+12,390,92,48))
            pygame.draw.arc(screen,(194,164,124),(lx+16,350,84,75),math.pi,2*math.pi,5)
        elif landmark==3:  # windmill
            pygame.draw.line(screen,(70,48,39),(lx+38,310),(lx+38,470),7)
            for blade in range(4):
                ang=t*.7+blade*math.pi/2
                ex=lx+38+math.cos(ang)*52
                ey=310+math.sin(ang)*52
                pygame.draw.line(screen,(78,52,43),(lx+38,310),(int(ex),int(ey)),7)
        else:  # ranch gate with clearly grounded uprights
            pygame.draw.line(screen,(57,37,29),(lx,350),(lx,474),12)
            pygame.draw.line(screen,(57,37,29),(lx+95,350),(lx+95,474),12)
            pygame.draw.line(screen,(139,86,49),(lx+1,352),(lx+1,468),6)
            pygame.draw.line(screen,(139,86,49),(lx+96,352),(lx+96,468),6)
            pygame.draw.line(screen,(75,46,32),(lx-5,352),(lx+100,352),8)
            pygame.draw.line(screen,(176,119,67),(lx-2,350),(lx+97,350),3)
            pygame.draw.line(screen,(95,57,36),(lx+48,356),(lx+48,390),3)
    # Warm street lanterns are attached to storefronts, not floating poles.
    lantern_glow=125+int(45*(.5+.5*math.sin(t*2.0)))
    for i in range(-1,4):
        lx=i*600-int(offset*.8)%600+292
        pygame.draw.line(screen,(66,43,34),(lx,350),(lx,382),4)
        pygame.draw.circle(screen,(lantern_glow,91,47),(lx,386),6)
        pygame.draw.circle(screen,(255,191,103),(lx,386),2)
    # Dust columns drift across the empty street, especially visible at sunset.
    for dust_i in range(5):
        dx=(dust_i*247-int(t*(12+dust_i*3)))%(W+160)-80
        dy=350+(dust_i*31)%95
        alpha_width=8+int(4*(.5+.5*math.sin(t*1.4+dust_i)))
        pygame.draw.line(screen,(190,135,91),(dx,dy),(dx+alpha_width,dy-38),2)
    # Small flocks of birds glide across the sky at different parallax speeds.
    for flock in range(3):
        bx=(W+180-flock*390-int(t*(34+flock*12)))%(W+420)-120
        by=92+flock*38+math.sin(t*1.7+flock)*9
        for bird in range(3):
            px=bx+bird*17
            lift=math.sin(t*5+bird*.8+flock)*4
            pygame.draw.arc(screen,(65,48,58),
                            (int(px),int(by+lift),13,8),0.15,2.8,2)
            pygame.draw.arc(screen,(65,48,58),
                            (int(px+10),int(by+lift),13,8),0.35,3.0,2)
    # Tumbleweeds roll along the distant edge of the desert.
    for weed in range(3):
        tx=(W+260-weed*470-int(t*(48+weed*9)))%(W+520)-120
        ty=451+math.sin(t*2.2+weed)*2
        pygame.draw.circle(screen,(133,83,49),(int(tx),int(ty)),10,2)
        for arm in range(4):
            ang=t*2.4+arm*math.pi/2+weed
            ex=tx+math.cos(ang)*9
            ey=ty+math.sin(ang)*9
            pygame.draw.line(screen,(133,83,49),(int(tx),int(ty)),(int(ex),int(ey)),2)
    # Warm saloon windows pulse gently as the scene scrolls.
    glow=155+int(35*(.5+.5*math.sin(t*2.1)))
    for i in range(-1,3):
        x=i*600-int(offset*.8)%600+80
        pygame.draw.rect(screen,(glow, min(190,glow), 95),(x+57,378,12,24))
        pygame.draw.rect(screen,(glow, min(190,glow), 95),(x+79,378,12,24))
    # Ranch fence sits on the horizon behind the playable lane.
    # Rails are continuous and each post extends below the soil line.
    fshift=int(offset*.18)%280
    for i in range(-1,7):
        x=i*280-fshift
        for yy in (428,451):
            pygame.draw.line(screen,(65,39,32),(x,yy+2),(x+280,yy-1),8)
            pygame.draw.line(screen,(139,83,53),(x,yy-1),(x+280,yy-4),4)
            pygame.draw.line(screen,(181,119,75),(x+3,yy-3),(x+277,yy-6),1)
        for px in (x+12,x+140,x+268):
            pygame.draw.line(screen,(58,36,31),(px+3,410),(px+3,486),11)
            pygame.draw.line(screen,(117,68,43),(px,409),(px,482),8)
            pygame.draw.line(screen,(174,112,69),(px-2,414),(px-2,470),2)
            pygame.draw.line(screen,(55,34,29),(px-4,412),(px+4,412),2)
    # Continuous canyon floor: dark contact shadow, layered sand and rock strata.
    pygame.draw.rect(screen,(91,48,38),(0,475,W,145))
    pygame.draw.rect(screen,(177,103,61),(0,475,W,12))
    pygame.draw.line(screen,(255,194,119),(0,475),(W,475),3)
    pygame.draw.line(screen,(117,64,43),(0,489),(W,489),3)
    for y in range(502,620,18):
        shade=(128+(y%4)*4,72+(y%3)*3,48)
        pygame.draw.line(screen,shade,(0,y),(W,y),2)
    # Fine sand ripples scroll with the world to make the floor feel continuous.
    for i in range(34):
        x=(i*83-int(offset*.72))%W
        y=496+(i*29)%116
        pygame.draw.arc(screen,(202,132,82),(x,y,34,7),0,math.pi,1)
