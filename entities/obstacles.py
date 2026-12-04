import math
import pygame
from settings import screen, SMALL, text, polygon

def draw_obstacle(o,t=0.0):
    x,y=int(round(o["x"])),int(round(o["y"]))
    if o["kind"]=="bird":
        # High-contrast western hawk obstacle: larger silhouette, dark outline,
        # cream feathers and a warm red bandana make it readable against the sky.
        bx=int(x+38)
        by=int(y-83)
        flap=math.sin(t*15.0 + o.get("phase",0.0))
        wing_lift=int(17*flap)

        # Tail with a dark outline and bright inner feathers.
        tail=[(bx-25,by+2),(bx-54,by-13),(bx-45,by+5),
              (bx-57,by+17),(bx-23,by+15)]
        polygon(tail,(39,30,29))
        polygon([(bx-27,by+3),(bx-49,by-8),(bx-42,by+6),
                 (bx-49,by+13),(bx-25,by+11)],(224,185,126))

        # Body and head.
        pygame.draw.ellipse(screen,(39,30,29),(bx-35,by-15,76,34))
        pygame.draw.ellipse(screen,(226,211,177),(bx-31,by-12,67,27))
        pygame.draw.circle(screen,(39,30,29),(bx+28,by-15),18)
        pygame.draw.circle(screen,(235,220,185),(bx+27,by-16),14)

        # Animated wing, drawn with a dark border then a contrasting fill.
        wing=[(bx-13,by-3),(bx-24,by-18-wing_lift//2),
              (bx-12,by-36-wing_lift),(bx+1,by-49-wing_lift),
              (bx+12,by-28-wing_lift//2),(bx+24,by-34-wing_lift//2),
              (bx+20,by-4)]
        polygon(wing,(39,30,29))
        polygon([(bx-9,by-5),(bx-19,by-19-wing_lift//2),
                 (bx-9,by-33-wing_lift),(bx+1,by-43-wing_lift),
                 (bx+9,by-25-wing_lift//2),(bx+17,by-30-wing_lift//2),
                 (bx+15,by-5)],(169,104,60))
        pygame.draw.line(screen,(240,202,139),(bx-8,by-8),
                         (bx+2,by-40-wing_lift),3)
        pygame.draw.line(screen,(240,202,139),(bx+1,by-7),
                         (bx+12,by-27-wing_lift//2),2)

        # Red neck band and bright beak create a distinctive visual cue.
        pygame.draw.line(screen,(151,48,39),(bx+8,by-3),(bx+30,by-1),7)
        pygame.draw.line(screen,(232,184,111),(bx+8,by-5),(bx+30,by-3),2)
        polygon([(bx+39,by-19),(bx+58,by-12),(bx+39,by-7)],(39,30,29))
        polygon([(bx+41,by-17),(bx+55,by-12),(bx+41,by-9)],(245,166,57))
        pygame.draw.circle(screen,(255,244,210),(bx+32,by-20),4)
        pygame.draw.circle(screen,(32,25,22),(bx+33,by-20),2)

        # Small "DUCK" warning badge follows the bird, making the required
        # response readable before the obstacle reaches the player.
        badge=pygame.Rect(bx-8,by-75,76,23)
        pygame.draw.rect(screen,(45,29,27),badge,border_radius=7)
        pygame.draw.rect(screen,(247,184,79),badge,2,border_radius=7)
        text("DUCK!",badge.centerx,badge.centery,SMALL,(255,224,151),True)
        return
    # Contact shadow is soft and wide so the object visibly rests on the track.
    pygame.draw.ellipse(screen,(70,39,31),(int(x-8),int(y-7),88,15))
    if o["kind"]=="crate":
        # Perspective crate: top, front and right side are separate shaded planes.
        polygon([(x,y-54),(x+13,y-64),(x+72,y-64),(x+58,y-54)],(206,146,83))
        polygon([(x+58,y-54),(x+72,y-64),(x+72,y-10),(x+58,y)],(74,40,29))
        polygon([(x,y-54),(x+58,y-54),(x+58,y),(x,y)],(139,79,43))
        pygame.draw.rect(screen,(80,43,30),(x,y-54,58,54),2)
        # thick corner battens and recessed plank seams
        for xx in (x+5,x+51):
            pygame.draw.line(screen,(222,165,101),(xx,y-49),(xx,y-5),4)
            pygame.draw.line(screen,(91,48,31),(xx+3,y-49),(xx+3,y-5),2)
        for yy in (y-38,y-21):
            pygame.draw.line(screen,(103,55,33),(x+8,yy),(x+48,yy),2)
        pygame.draw.line(screen,(225,167,101),(x+9,y-47),(x+47,y-8),4)
        pygame.draw.line(screen,(89,47,31),(x+47,y-47),(x+9,y-8),4)
        pygame.draw.circle(screen,(51,35,29),(x+8,y-8),2)
        pygame.draw.circle(screen,(51,35,29),(x+50,y-8),2)
    elif o["kind"]=="rock":
        # Faceted sandstone boulder with a dark lower bevel and lit upper planes.
        polygon([(x,y-4),(x+4,y-34),(x+22,y-51),(x+48,y-55),
                 (x+67,y-39),(x+75,y-12),(x+68,y),(x+8,y)],(83,64,58))
        polygon([(x+4,y-34),(x+22,y-51),(x+48,y-55),(x+39,y-28),(x+15,y-17)],(185,132,91))
        polygon([(x+48,y-55),(x+67,y-39),(x+75,y-12),(x+54,y-19),(x+39,y-28)],(132,86,64))
        polygon([(x+15,y-17),(x+39,y-28),(x+54,y-19),(x+68,y-12),(x+68,y),(x+8,y)],(91,62,52))
        pygame.draw.line(screen,(218,163,111),(x+10,y-34),(x+25,y-48),3)
        pygame.draw.line(screen,(71,49,43),(x+9,y-8),(x+65,y-8),2)
    elif o["kind"]=="barrel":
        # Wooden barrel with visible staves and iron hoops.
        pygame.draw.ellipse(screen,(75,42,29),(x+2,y-48,66,16))
        pygame.draw.rect(screen,(105,58,35),(x+2,y-42,66,34))
        pygame.draw.ellipse(screen,(151,87,47),(x+2,y-50,66,17))
        pygame.draw.ellipse(screen,(88,48,31),(x+5,y-48,60,11))
        for xx,col in ((8,(179,112,62)),(22,(137,76,42)),(39,(177,108,57)),(54,(119,65,37))):
            pygame.draw.rect(screen,col,(x+xx,y-42,7,32))
        for yy in (y-39,y-15):
            pygame.draw.line(screen,(61,62,59),(x+4,yy),(x+66,yy),5)
            pygame.draw.line(screen,(170,170,151),(x+7,yy-1),(x+63,yy-1),1)
    elif o["kind"]=="wheel":
        # Broken wagon wheel lying at an angle on the trail.
        cx=x+37; cy=y-34
        pygame.draw.circle(screen,(59,39,31),(int(cx),int(cy)),34)
        pygame.draw.circle(screen,(113,67,39),(int(cx),int(cy)),30)
        pygame.draw.circle(screen,(190,132,77),(int(cx),int(cy)),25,5)
        pygame.draw.circle(screen,(69,43,31),(int(cx),int(cy)),8)
        pygame.draw.circle(screen,(208,159,99),(int(cx),int(cy)),5)
        for a in range(8):
            ang=a*math.pi/4
            ex=cx+math.cos(ang)*24; ey=cy+math.sin(ang)*24
            pygame.draw.line(screen,(170,112,65),(int(cx),int(cy)),(int(ex),int(ey)),4)
    else:
        # Rounded cactus built from shaded curved segments; ribs and spines
        # give it volume and a consistent light direction.
        dark=(31,77,48); mid=(48,119,69); lit=(105,166,91); edge=(22,59,40)
        # right-side cast shade / main trunk
        pygame.draw.rect(screen,edge,(x+22,y-64,23,64),border_radius=11)
        pygame.draw.rect(screen,dark,(x+22,y-64,20,64),border_radius=10)
        pygame.draw.rect(screen,mid,(x+24,y-63,14,61),border_radius=8)
        pygame.draw.line(screen,lit,(x+28,y-55),(x+28,y-10),3)
        pygame.draw.line(screen,(34,91,54),(x+36,y-57),(x+36,y-8),2)
        # left arm, with rounded elbow and upper segment
        pygame.draw.rect(screen,edge,(x+4,y-47,24,15),border_radius=7)
        pygame.draw.rect(screen,dark,(x+5,y-47,21,12),border_radius=6)
        pygame.draw.rect(screen,mid,(x+7,y-46,13,9),border_radius=5)
        pygame.draw.rect(screen,edge,(x+5,y-62,13,26),border_radius=7)
        pygame.draw.rect(screen,mid,(x+7,y-60,9,22),border_radius=5)
        pygame.draw.line(screen,lit,(x+9,y-56),(x+9,y-41),2)
        # right arm
        pygame.draw.rect(screen,edge,(x+39,y-38,23,15),border_radius=7)
        pygame.draw.rect(screen,dark,(x+40,y-38,21,12),border_radius=6)
        pygame.draw.rect(screen,mid,(x+42,y-37,13,9),border_radius=5)
        pygame.draw.rect(screen,edge,(x+49,y-55,13,25),border_radius=7)
        pygame.draw.rect(screen,mid,(x+51,y-53,9,21),border_radius=5)
        pygame.draw.line(screen,lit,(x+53,y-49),(x+53,y-35),2)
        # small spines on the lit edge
        for sy in (y-51,y-38,y-24,y-12):
            pygame.draw.line(screen,(207,205,139),(x+25,sy),(x+21,sy-2),1)
            pygame.draw.line(screen,(207,205,139),(x+39,sy+3),(x+43,sy+1),1)
