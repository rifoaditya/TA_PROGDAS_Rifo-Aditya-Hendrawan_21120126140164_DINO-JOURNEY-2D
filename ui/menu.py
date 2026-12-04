import math
import pygame
from settings import screen, FONT, SMALL, text, polygon
from player.dino import draw_dino

def draw_menu(t, high, coins, frame, play_button_rect,
              menu_title_font, menu_sub_font, menu_stat_font):
    # Polished arcade title screen: strong hierarchy, centered content,
    # consistent spacing and subtle animation. Layout is designed for
    # the fixed 1100x620 game window.
    screen.fill((5,10,25))

    # Background hex grid, with restrained blue depth.
    for row in range(-1,10):
        for col in range(-1,17):
            hx=col*78+(row%2)*39
            hy=row*68
            pts=[]
            for n in range(6):
                ang=math.radians(60*n+30)
                pts.append((int(hx+math.cos(ang)*36),
                            int(hy+math.sin(ang)*36)))
            pygame.draw.polygon(screen,(16,35,56),pts,1)

    # Central arena rings and a soft animated energy pulse.
    pulse=0.5+0.5*math.sin(t*1.7)
    for radius,color,width in [
        (275,(12,28,51),3),(238,(16,42,68),2),
        (204,(19,54,82),2),(170,(17,43,70),1)
    ]:
        pygame.draw.circle(screen,color,(550,440),radius,width)
    pygame.draw.circle(screen,(22,62,91),(550,440),
                       int(148+4*pulse),1)

    # Top title plaque with layered metallic trim and arcade red enamel.
    title_rect=pygame.Rect(270,38,560,112)
    pygame.draw.rect(screen,(1,3,11),title_rect.inflate(20,18),border_radius=27)
    pygame.draw.rect(screen,(115,77,25),title_rect.inflate(11,11),border_radius=25)
    pygame.draw.rect(screen,(246,197,62),title_rect.inflate(7,7),4,border_radius=24)
    pygame.draw.rect(screen,(126,18,27),title_rect,border_radius=21)
    pygame.draw.rect(screen,(255,222,94),title_rect,2,border_radius=21)
    pygame.draw.line(screen,(255,238,159),(title_rect.x+95,title_rect.y+9),
                     (title_rect.right-20,title_rect.y+9),2)

    # Compact crest at the left of the logo.
    pygame.draw.circle(screen,(2,5,14),(315,94),42)
    pygame.draw.circle(screen,(205,27,32),(315,94),36)
    pygame.draw.circle(screen,(255,211,65),(315,94),31,3)
    polygon([(290,94),(315,77),(341,94),(315,111)],(255,211,66))
    polygon([(298,94),(315,83),(332,94),(315,105)],(102,34,21))

    title_surface=menu_title_font.render("DINO JOURNEY 2D",True,(255,222,76))
    title_shadow=menu_title_font.render("DINO JOURNEY 2D",True,(53,19,18))
    title_rect_text=title_surface.get_rect(center=(585,88))
    screen.blit(title_shadow,title_rect_text.move(2,3))
    screen.blit(title_surface,title_rect_text)
    subtitle=menu_sub_font.render("W I L D   W E S T   F R O N T I E R",True,(255,238,194))
    screen.blit(subtitle,subtitle.get_rect(center=(585,124)))

    # PLAY button: slight glow on hover, clear click target.
    mouse_pos=pygame.mouse.get_pos()
    hovering=play_button_rect.collidepoint(mouse_pos)
    glow_alpha=int(55+45*pulse) if hovering else 28
    glow=pygame.Surface((play_button_rect.w+32,play_button_rect.h+32),pygame.SRCALPHA)
    pygame.draw.rect(glow,(255,184,48,glow_alpha),glow.get_rect(),border_radius=22)
    screen.blit(glow,(play_button_rect.x-16,play_button_rect.y-16))
    pygame.draw.rect(screen,(1,3,12),play_button_rect.move(0,7),border_radius=15)
    pygame.draw.rect(screen,(255,207,74) if hovering else (211,151,47),
                     play_button_rect,border_radius=14)
    pygame.draw.rect(screen,(255,235,153),play_button_rect,2,border_radius=14)
    inner=play_button_rect.inflate(-9,-9)
    pygame.draw.rect(screen,(178,35,34) if hovering else (139,26,31),
                     inner,border_radius=10)
    # Play triangle and centered label.
    cx=play_button_rect.x+65
    cy=play_button_rect.centery
    polygon([(cx-7,cy-13),(cx+13,cy),(cx-7,cy+13)],(255,224,126))
    text("PLAY",565,cy,FONT,(255,247,219),True)

    # Two matching stat cards; values are aligned and easy to scan.
    card_y=315
    card_w=210
    left_card=pygame.Rect(320,card_y,220,76)
    right_card=pygame.Rect(560,card_y,220,76)
    for rect in (left_card,right_card):
        pygame.draw.rect(screen,(2,7,19),rect.move(0,4),border_radius=12)
        pygame.draw.rect(screen,(13,29,49),rect,border_radius=12)
        pygame.draw.rect(screen,(61,105,137),rect,2,border_radius=12)
        pygame.draw.line(screen,(103,145,166),(rect.x+12,rect.y+5),
                         (rect.right-12,rect.y+5),1)

    text("HIGH SCORE",430,card_y+20,SMALL,(135,211,237),True)
    score_surf=menu_stat_font.render(f"{high:07d}",True,(255,243,207))
    screen.blit(score_surf,score_surf.get_rect(center=(430,card_y+51)))

    # Gold coin emblem and counter.
    pygame.draw.circle(screen,(255,194,54),(590,card_y+38),15)
    pygame.draw.circle(screen,(255,231,133),(590,card_y+38),10,2)
    text("G",590,card_y+38,SMALL,(128,76,18),True)
    text("GOLD",690,card_y+20,SMALL,(255,205,83),True)
    gold_surf=menu_stat_font.render(f"{coins:03d}",True,(255,243,207))
    screen.blit(gold_surf,gold_surf.get_rect(center=(690,card_y+51)))

    # Character showcase: framed spotlight and pedestal.
    pygame.draw.ellipse(screen,(2,5,13),(426,530,248,35))
    pygame.draw.ellipse(screen,(21,54,79),(439,523,222,24),2)
    pygame.draw.ellipse(screen,(38,88,119),(457,525,186,13),1)
    # Subtle vertical spotlight behind the dinosaur.
    spotlight=pygame.Surface((240,170),pygame.SRCALPHA)
    pygame.draw.ellipse(spotlight,(36,105,146,24),(22,4,196,158))
    screen.blit(spotlight,(430,365))
    draw_dino(492,548,frame,False,0)

    # Bottom control strip; separated from the character area.
    pygame.draw.line(screen,(42,75,101),(260,580),(840,580),1)
    text("SPACE / ENTER  :  PLAY",390,599,SMALL,(188,211,227),True)
    text("M  :  SOUND ON/OFF",710,599,SMALL,(188,211,227),True)
