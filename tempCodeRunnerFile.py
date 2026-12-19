def play_background():
    path = os.path.join(SOUND_DIR, "background.mp3")

    if os.path.exists(path):
        try:
            pygame.mixer.music.load(path)
            pygame.mixer.music.set_volume(0.25)
            pygame.mixer.music.play(-1)
        except pygame.error:
            print("Cannot play background music")

