import math
import pygame
from settings import screen

def draw_coin(c,t):
    bob=math.sin(t*3.0+c["phase"])*c.get("bob",3)
    x=c["x"]; y=c["y"]+bob
    cx=int(x+14); cy=int(y)
    scale=c.get("scale",1.0)
    # A rotating coin: width changes with its angle while its gold edge stays visible.
    spin=abs(math.cos(t*2.8+c["phase"]*1.7))
    rx=max(3,int(12*scale*(0.22+0.78*spin)))
    ry=max(8,int(15*scale))
    # dark edge and lower bevel create thickness instead of a flat yellow disc
    pygame.draw.ellipse(screen,(72,42,27),(cx-rx,cy-ry+3,cx+rx-(cx-rx),2*ry))
    pygame.draw.ellipse(screen,(153,91,25),(cx-rx,cy-ry,cx+rx-(cx-rx),2*ry))
    pygame.draw.ellipse(screen,(225,151,37),(cx-rx+2,cy-ry+1,max(2,2*rx-4),2*ry-2))
    if rx>5:
        pygame.draw.ellipse(screen,(255,211,91),(cx-rx+3,cy-ry+3,max(2,2*rx-7),2*ry-7),2)
        # embossed sheriff star appears only when the coin faces the camera
        if spin>0.48:
            pts=[]
            for k in range(10):
                ang=-math.pi/2+k*math.pi/5
                rad=(6 if k%2==0 else 2.8)*scale
                pts.append((int(cx+math.cos(ang)*rad),int(cy+math.sin(ang)*rad)))
            pygame.draw.polygon(screen,(255,239,164),pts)
            pygame.draw.polygon(screen,(174,103,26),pts,1)
    # moving specular streak reinforces the coin's rotation
    if spin>0.68:
        hx=cx-int(rx*.35)
        pygame.draw.line(screen,(255,249,190),(hx,cy-ry+4),(hx,cy+ry-5),2)
