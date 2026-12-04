import pygame
from settings import screen, ASSET, load_img, trim_sprite, fit


def _make_fallback_frame(frame_index):
    """Create a complete pixel-art Dino when external sprite files are absent."""
    surface = pygame.Surface((150, 120), pygame.SRCALPHA)
    outline = (54, 37, 31)
    body = (190, 112, 58)
    body_light = (225, 157, 91)
    belly = (245, 205, 145)
    boot = (91, 55, 37)
    eye_white = (255, 247, 220)

    # Tail and small back spikes.
    pygame.draw.polygon(surface, outline, [(37, 68), (5, 82), (16, 57), (45, 55)])
    pygame.draw.polygon(surface, body, [(35, 67), (12, 77), (20, 59), (48, 58)])
    for sx, sy in [(48, 47), (63, 39), (78, 37), (92, 40)]:
        pygame.draw.polygon(surface, outline, [(sx, sy + 15), (sx + 7, sy), (sx + 15, sy + 17)])
        pygame.draw.polygon(surface, body_light, [(sx + 3, sy + 13), (sx + 7, sy + 4), (sx + 12, sy + 14)])

    # Main body and belly.
    pygame.draw.ellipse(surface, outline, (34, 47, 79, 54))
    pygame.draw.ellipse(surface, body, (38, 50, 72, 47))
    pygame.draw.ellipse(surface, belly, (70, 73, 35, 20))

    # Neck, head, muzzle and jaw.
    pygame.draw.polygon(surface, outline, [(91, 62), (91, 38), (109, 27), (126, 35), (129, 59), (115, 72)])
    pygame.draw.polygon(surface, body_light, [(96, 59), (97, 41), (111, 32), (121, 38), (124, 57), (113, 67)])
    pygame.draw.ellipse(surface, outline, (111, 45, 33, 22))
    pygame.draw.ellipse(surface, body_light, (114, 48, 28, 15))
    pygame.draw.circle(surface, eye_white, (116, 40), 5)
    pygame.draw.circle(surface, outline, (118, 40), 2)
    pygame.draw.circle(surface, outline, (137, 55), 2)
    pygame.draw.arc(surface, outline, (116, 53, 17, 10), 0.15, 2.5, 2)

    # Tiny western neckerchief.
    pygame.draw.polygon(surface, outline, [(91, 66), (105, 68), (100, 82), (91, 76)])
    pygame.draw.polygon(surface, (171, 49, 39), [(94, 66), (103, 68), (99, 77), (93, 73)])

    # Arms.
    pygame.draw.line(surface, outline, (91, 69), (105, 82), 8)
    pygame.draw.line(surface, body_light, (92, 68), (104, 80), 4)

    # Alternating legs give the fallback sprite a simple running animation.
    phase = frame_index % 4
    offsets = [(-7, 5), (3, -3), (7, 4), (-3, -3)]
    left_dx, right_dx = offsets[phase]
    pygame.draw.line(surface, outline, (58, 88), (54 + left_dx, 105), 11)
    pygame.draw.line(surface, body, (58, 88), (54 + left_dx, 103), 7)
    pygame.draw.line(surface, outline, (91, 88), (91 + right_dx, 105), 11)
    pygame.draw.line(surface, body, (91, 88), (91 + right_dx, 103), 7)
    pygame.draw.ellipse(surface, boot, (43 + left_dx, 99, 22, 10))
    pygame.draw.ellipse(surface, boot, (80 + right_dx, 99, 23, 10))

    # Small highlight on the body so the character does not read as a flat blob.
    pygame.draw.ellipse(surface, body_light, (51, 59, 25, 9))
    return surface


# Prefer the supplied six-frame sprite set. If it is incomplete or missing,
# use a built-in illustrated Dino so the player never becomes a plain green oval.
_loaded_frames = [load_img(f"dino_{i}.png") for i in range(6)]
if all(frame is not None for frame in _loaded_frames):
    dino_frames = [trim_sprite(frame) for frame in _loaded_frames]
    USING_FALLBACK_DINO = False
else:
    dino_frames = [_make_fallback_frame(i) for i in range(6)]
    USING_FALLBACK_DINO = True

dino_scaled_frames = [fit(frame, 150, 120) for frame in dino_frames]
dino_hitbox_frames = [fit(frame, 126, 112) for frame in dino_frames]


def draw_dino(x, y, frame, sliding=False, hit_time=0):
    if not dino_scaled_frames:
        return
    idx = 5 if sliding else frame % 5
    img = dino_scaled_frames[idx]
    if hit_time > 0:
        angle = 24 if hit_time > 0.20 else -12
        img = pygame.transform.rotate(img, angle)
        draw_x = x - 22
        draw_y = y + 5
    else:
        draw_x = x
        draw_y = y
    rect = img.get_rect(midbottom=(int(draw_x + 58), int(draw_y)))
    screen.blit(img, rect)
