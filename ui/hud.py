from settings import panel, text, SMALL, WHITE, GOLD, screen

def draw_hud(score, coins, lives):
    panel((18, 16, 300, 68), (45, 30, 34), (218, 145, 70))
    text("DINO JOURNEY 2D", 34, 23, SMALL, (255, 196, 90))
    text("WILD WEST FRONTIER", 34, 48, SMALL, WHITE)
    panel((820, 16, 262, 100), (45, 30, 34), (218, 145, 70))
    text(f"SCORE  {score:07d}", 840, 27, SMALL, GOLD)
    text(f"COINS  x {coins:03d}", 840, 55, SMALL, WHITE)
    text(f"LIVES  {'♥ ' * lives}", 840, 78, SMALL, (255, 115, 105))
