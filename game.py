import math
import random
import pygame

from settings import W, H, screen, clock, FONT, SMALL, BIG, WHITE, GOLD, panel
from settings import text
from player.dino import dino_frames, dino_scaled_frames, dino_hitbox_frames, draw_dino
from world.background import background as draw_background
from entities.obstacles import draw_obstacle
from entities.coins import draw_coin
from audio.sound_manager import (AUDIO_READY, play_sfx, start_background_music,
                                 stop_background_music)
from core.save_system import load_high_score, save_high_score
from ui.menu import draw_menu
from ui.hud import draw_hud
from ui.screens import draw_pause_screen, draw_game_over_screen

def main():
    high = load_high_score()
    music_enabled = True
    start_background_music(music_enabled)
    state="menu"; score=0; coins=0; lives=3; speed=340; distance=0
    player_y=475; vy=0; grounded=True; slide_timer=0; frame=0
    obstacles=[]; pickups=[]; spawn_distance=random.randint(650,820); coin_spawn=0; invuln=0
    last_obstacle_kind=None
    world=0; t=0; dust=[]
    hit_timer=0.0
    hit_particles=[]
    play_button_rect=pygame.Rect(425,218,250,66)
    menu_title_font=pygame.font.SysFont("arialblack",44,bold=True)
    menu_sub_font=pygame.font.SysFont("arial",15,bold=True)
    menu_stat_font=pygame.font.SysFont("arial",25,bold=True)
    running=True
    while running:
        dt=min(clock.tick(60)/1000,0.033); t+=dt
        for e in pygame.event.get():
            if e.type==pygame.QUIT: running=False
            if e.type==pygame.MOUSEBUTTONDOWN and e.button==1 and state=="menu":
                if play_button_rect.collidepoint(e.pos):
                    state="playing"; score=coins=distance=0; speed=340; lives=3
                    player_y=475; vy=0; grounded=True
                    obstacles=[]; pickups=[]; spawn_distance=random.randint(720,900)
                    coin_spawn=1.8; invuln=0; world=0; last_obstacle_kind=None
                    hit_timer=0.0; hit_particles=[]
            if e.type==pygame.KEYDOWN:
                if e.key==pygame.K_m:
                    music_enabled = not music_enabled
                    if AUDIO_READY:
                        try:
                            if music_enabled:
                                start_background_music(music_enabled)
                            else:
                                stop_background_music()
                        except pygame.error:
                            pass
                if e.key==pygame.K_ESCAPE:
                    if state=="playing": state="paused"
                    else: state="menu"
                if state in ("menu","gameover") and e.key in (pygame.K_RETURN,pygame.K_SPACE):
                    state="playing"; score=coins=distance=0; speed=340; lives=3; player_y=475; vy=0; grounded=True
                    obstacles=[]; pickups=[]; spawn_distance=random.randint(720,900); coin_spawn=1.8; invuln=0; world=0
                    last_obstacle_kind=None
                    hit_timer=0.0; hit_particles=[]
                elif state=="paused" and e.key in (pygame.K_p,pygame.K_RETURN): state="playing"
                elif state=="playing" and e.key in (pygame.K_SPACE,pygame.K_UP,pygame.K_w) and grounded and slide_timer<=0:
                    vy=-760; grounded=False
                    play_sfx("jump", music_enabled)
                elif state=="playing" and e.key in (pygame.K_DOWN,pygame.K_s): slide_timer=.65
                elif state=="playing" and e.key==pygame.K_p: state="paused"
        keys=pygame.key.get_pressed()
        if state=="playing":
            world+=speed*dt; distance+=speed*dt/10; score=int(distance)+coins*50
            speed=min(650,340+distance*.45)
            if slide_timer>0: slide_timer=max(0,slide_timer-dt)
            if not grounded:
                vy+=1850*dt; player_y+=vy*dt
                if player_y>=475: player_y=475; vy=0; grounded=True
            frame=int(t*11)%5
            # Spawn by world distance, not by a short timer. This keeps a
            # real reaction window even as the runner accelerates.
            spawn_distance -= speed*dt
            if spawn_distance <= 0:
                kinds=["crate","rock","cactus","barrel","wheel","bird"]
                if last_obstacle_kind in kinds:
                    kinds.remove(last_obstacle_kind)
                kind=random.choice(kinds)
                obstacle_x=W+30
                obstacles.append({"x":obstacle_x,"y":475,"kind":kind,"phase":random.uniform(0,math.tau)})
                # Only SOME obstacles carry bonus coins. Most coin groups
                # should appear on open track so the course feels varied.
                # Bird obstacles do not carry obstacle-mounted coin arcs:
                # their flight lane is already a separate ducking challenge.
                # Ground obstacles may still receive the usual coin reward.
                if kind != "bird" and random.random() < 0.28:
                    top_y={"crate":411,"rock":420,"cactus":411,
                           "barrel":425,"wheel":407}[kind]
                    obstacle_coin_patterns=[
                        [(0,-34),(28,-47),(56,-34)],       # small arch
                        [(0,-24),(30,-43),(60,-24)],       # shallow jump arc
                        [(0,-42),(34,-55),(68,-42)]        # higher reward
                    ]
                    for coin_xoff,height in random.choice(obstacle_coin_patterns):
                        pickups.append({
                            "x":obstacle_x+coin_xoff,
                            "y":top_y+height,
                            "phase":random.random(),
                            "scale":random.uniform(0.86,1.0),
                            "bob":random.uniform(1.0,1.8)
                        })
                last_obstacle_kind=kind

                # Varied but fair pacing: occasional breathing gaps and
                # longer approach gaps. The minimum grows with game speed,
                # so the player has time to land before the next obstacle.
                speed_ratio=(speed-340)/(650-340)
                min_gap=680 + int(70*speed_ratio)
                roll=random.random()
                if roll < 0.22:
                    gap=random.randint(min_gap+180,min_gap+360)  # recovery stretch
                elif roll < 0.52:
                    gap=random.randint(min_gap+70,min_gap+190)   # relaxed
                else:
                    gap=random.randint(min_gap,min_gap+110)      # normal
                spawn_distance=gap
            coin_spawn-=dt
            if coin_spawn<=0:
                # Short, occasional coin groups: enough to reward a jump,
                # without turning the track into a continuous coin tunnel.
                corridor_start=W+250
                corridor_end=corridor_start+190
                # Keep a wide safety buffer on BOTH sides of the coin trail.
                # This prevents the final coins from sitting beside an obstacle.
                safety_margin=250
                corridor_clear=all(
                    o["x"]+safety_margin < corridor_start or
                    o["x"] > corridor_end+safety_margin
                    for o in obstacles
                )
                pickup_corridor_clear=all(
                    c["x"] < corridor_start-110 or c["x"] > corridor_end+110
                    for c in pickups
                )
                if corridor_clear and pickup_corridor_clear:
                    # Free trails also change shape and height so they do not
                    # look like the same flat row on every run.
                    trail_patterns=[
                        [(0,0),(42,-20),(84,-30),(126,-20),(168,0)],
                        [(0,0),(38,-12),(76,-25),(114,-38),(152,-25),(190,-12)],
                        [(0,-25),(42,-25),(84,-5),(126,-25),(168,-25)],
                        [(0,0),(34,-28),(68,-4),(102,-32),(136,-4),(170,-28)],
                        [(0,-35),(48,-48),(96,-35),(144,-18)],
                        [(0,0),(55,-8),(110,-8),(165,0)],
                        [(0,-18),(32,-34),(64,-18),(96,0),(128,-18)]
                    ]
                    pattern=random.choice(trail_patterns)
                    base_y=random.choice([355,375,395,410])
                    for xoff,yoff in pattern:
                        pickups.append({
                            "x":corridor_start+xoff,
                            "y":base_y+yoff+random.uniform(-2,2),
                            "phase":random.random(),
                            "scale":random.uniform(.86,1.12),
                            "bob":random.uniform(1.5,3)
                        })
                coin_spawn=random.uniform(4.8,5.8)
            for o in obstacles: o["x"]-=speed*dt
            for c in pickups: c["x"]-=speed*dt
            obstacles=[o for o in obstacles if o["x"]>-100]
            pickups=[c for c in pickups if c["x"]>-50]
            if invuln>0: invuln=max(0,invuln-dt)
            if hit_timer>0: hit_timer=max(0,hit_timer-dt)
            for particle in hit_particles:
                particle[0]+=particle[2]*dt
                particle[1]+=particle[3]*dt
                particle[4]-=dt
            hit_particles=[particle for particle in hit_particles if particle[4]>0]
            # Collision box follows the actual rendered sprite dimensions.
            # This prevents the dinosaur artwork from visually entering an obstacle.
            if dino_hitbox_frames:
                hit_frame = min(5, len(dino_hitbox_frames)-1) if slide_timer > 0 else frame % min(5, len(dino_hitbox_frames))
                hit_img = dino_hitbox_frames[hit_frame]
                hit_rect = hit_img.get_rect(midbottom=(int(95+58), int(player_y)))
                # Hitbox tracks the trimmed visible character, not the old
                # transparent image canvas.
                if slide_timer > 0:
                    # Compact lower hitbox: the Dino can pass beneath overhead beams.
                    pr = pygame.Rect(hit_rect.left+15, player_y-38,
                                     max(20,hit_rect.width-30), 32)
                else:
                    pr = pygame.Rect(hit_rect.left+12, hit_rect.top+18,
                                     max(20,hit_rect.width-24), max(20,hit_rect.height-22))
            else:
                pr = pygame.Rect(105, player_y-52, 72, 48)
            for o in obstacles:
                if o["kind"] == "bird":
                    # Bird flies at head height: standing collides, sliding passes below.
                    orr = pygame.Rect(o["x"]-8, o["y"]-108, 94, 42)
                elif o["kind"] == "cactus":
                    # Match the full visible cactus silhouette (main stem + arms).
                    orr = pygame.Rect(o["x"]+5, o["y"]-62, 53, 62)
                elif o["kind"] == "crate":
                    orr = pygame.Rect(o["x"], o["y"]-55, 58, 55)
                elif o["kind"] == "barrel":
                    orr = pygame.Rect(o["x"]+3, o["y"]-48, 64, 48)
                elif o["kind"] == "wheel":
                    orr = pygame.Rect(o["x"]+5, o["y"]-68, 64, 68)
                else:
                    orr = pygame.Rect(o["x"], o["y"]-53, 70, 53)
                # Slightly conservative obstacle inset for fair, readable collisions.
                orr.inflate_ip(-2, -2)
                if invuln<=0 and pr.colliderect(orr):
                    lives-=1
                    play_sfx("hit", music_enabled)
                    invuln=1.35
                    hit_timer=0.42
                    # Impact burst at the contact point; obstacle remains visible
                    # and scrolls away naturally instead of disappearing instantly.
                    for _ in range(18):
                        ang=random.uniform(-2.8,2.8)
                        force=random.uniform(65,230)
                        hit_particles.append([135, player_y-38,
                                              math.cos(ang)*force,
                                              math.sin(ang)*force-65,
                                              random.uniform(.22,.48)])
                    if lives<=0:
                        state="gameover"; high=max(high,score); save_high_score(high)
                        play_sfx("game_over", music_enabled)
            for c in pickups:
                # A slightly generous pickup radius makes every coin in the
                # short trail collectible during one well-timed jump.
                cr=pygame.Rect(c["x"]-14,c["y"]-26,38,52)
                if pr.colliderect(cr):
                    coins+=1; c["x"]=-200
                    play_sfx("coin", music_enabled)
            pickups=[c for c in pickups if c["x"]>-50]
            if random.random()<dt*10 and grounded:
                dust.append([random.randint(100,150),random.randint(455,472),random.uniform(0.3,.7)])
            for d in dust: d[0]-=speed*dt*.4; d[2]-=dt
            dust=[d for d in dust if d[2]>0]
        draw_background(world, t)
        for d in dust:
            pygame.draw.circle(screen,(218,171,124),(int(d[0]),int(d[1])),max(2,int(9*d[2])))
        if state!="menu":
            for c in pickups: draw_coin(c, t)
        # Draw the runner first. Obstacles are foreground objects and must be
        # drawn over the Dino; this fixes the old "sticker pasted on top" look.
        if state!="menu":
            draw_dino(95, player_y, frame, slide_timer > 0, hit_timer)
        if state!="menu":
            for o in obstacles:
                draw_obstacle(o, t)
        # Impact particles are drawn in front of both character and obstacle.
        for particle in hit_particles:
            px,py=particle[0],particle[1]
            radius=max(2,int(7*particle[4]/.48))
            pygame.draw.circle(screen,(255,205,105),(int(px),int(py)),radius)
        if state!="menu" and hit_timer>0:
            text("HIT!",190,player_y-105,SMALL,(255,220,145),True)
        if state == "menu":
            draw_menu(t, high, coins, frame, play_button_rect,
                      menu_title_font, menu_sub_font, menu_stat_font)
        else:
            draw_hud(score, coins, lives)
        if state == "paused":
            draw_pause_screen()
        elif state == "gameover":
            draw_game_over_screen(score, high)
        pygame.display.flip()
    pygame.quit()
