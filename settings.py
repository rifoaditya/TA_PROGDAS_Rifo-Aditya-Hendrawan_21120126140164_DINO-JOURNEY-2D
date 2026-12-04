import os
import pygame

pygame.init()
W, H = 1100, 620
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Dino Journey 2D - Wild West Frontier")
clock = pygame.time.Clock()

ROOT = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(ROOT, "assets")

FONT = pygame.font.SysFont("arial", 22, bold=True)
SMALL = pygame.font.SysFont("arial", 16, bold=True)
BIG = pygame.font.SysFont("arial", 58, bold=True)
WHITE = (255, 244, 220)
GOLD = (255, 190, 55)
DARK = (45, 28, 25)

def load_img(name):
    path = os.path.join(ASSET, name)
    try:
        return pygame.image.load(path).convert_alpha()
    except Exception:
        return None

def trim_sprite(img, threshold=24):
    if img is None:
        return None
    mask = pygame.mask.from_surface(img, threshold)
    rects = mask.get_bounding_rects()
    if not rects:
        return img
    bounds = rects[0].copy()
    for rect in rects[1:]:
        bounds.union_ip(rect)
    return img.subsurface(bounds).copy()

def fit(img, w, h):
    if img is None:
        return None
    scale = min(w / img.get_width(), h / img.get_height())
    return pygame.transform.smoothscale(
        img, (max(1, int(img.get_width() * scale)),
              max(1, int(img.get_height() * scale)))
    )

def text(s, x, y, font=FONT, color=WHITE, center=False):
    surf = font.render(str(s), True, color)
    rect = surf.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    screen.blit(surf, rect)

def polygon(points, color):
    pygame.draw.polygon(screen, color,
                        [(int(px), int(py)) for px, py in points])

def panel(rect, color=(44, 31, 33), border=(226, 159, 76)):
    pygame.draw.rect(screen, color, rect, border_radius=12)
    pygame.draw.rect(screen, border, rect, 3, border_radius=12)
