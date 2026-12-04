from settings import panel, text, BIG, FONT, SMALL, GOLD, WHITE, screen

def draw_pause_screen():
    panel((370, 230, 360, 140))
    text("PAUSED", 550, 270, BIG, GOLD, True)
    text("Press P or ENTER to continue", 550, 330, SMALL, WHITE, True)

def draw_game_over_screen(score, high):
    panel((340, 195, 420, 220))
    text("RUN OVER", 550, 240, BIG, GOLD, True)
    text(f"FINAL SCORE  {score}", 550, 305, FONT, WHITE, True)
    text(f"BEST SCORE   {high}", 550, 340, FONT, WHITE, True)
    text("PRESS ENTER TO TRY AGAIN", 550, 385, SMALL, (255, 224, 151), True)
