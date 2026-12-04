import os
import pygame
from settings import ASSET

AUDIO_DIR = os.path.join(ASSET, "audio")
AUDIO_READY = False
SFX = {}

try:
    if not pygame.mixer.get_init():
        pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
    AUDIO_READY = True
    for sound_name in ("jump", "coin", "hit", "game_over"):
        sound_path = os.path.join(AUDIO_DIR, sound_name + ".wav")
        if os.path.exists(sound_path):
            SFX[sound_name] = pygame.mixer.Sound(sound_path)
    for sound in SFX.values():
        sound.set_volume(0.55)
except (pygame.error, OSError):
    AUDIO_READY = False
    SFX = {}

def play_sfx(name, enabled=True):
    if AUDIO_READY and enabled and name in SFX:
        try:
            SFX[name].play()
        except pygame.error:
            pass

def start_background_music(enabled=True):
    if AUDIO_READY and enabled:
        music_path = os.path.join(AUDIO_DIR, "wild_west_theme.wav")
        if os.path.exists(music_path):
            try:
                pygame.mixer.music.load(music_path)
                pygame.mixer.music.set_volume(0.28)
                pygame.mixer.music.play(-1)
            except pygame.error:
                pass

def stop_background_music():
    if AUDIO_READY:
        try:
            pygame.mixer.music.stop()
        except pygame.error:
            pass
