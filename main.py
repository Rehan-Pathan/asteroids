from constants import *
import pygame

def main():
    # 1. initialize pygame modules
    pygame.init()

    # 2. simple CLI greeting / assignment output
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # 3. create the window (surface) where we'll draw everything
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Asteroids")

    # 4. clock to control frame rate and to get delta time
    clock = pygame.time.Clock()

    # 5. game state
    running = True

    # 6. main game loop
    while running:
        # ---- Input: collect and handle all events (must do this each frame) ----
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # ---- Update: update game world (physics, positions, collisions) ----
        # e.g. dt = clock.get_time() / 1000.0  # seconds since last frame
        # update_game_state(dt)

        # ---- Draw: clear the screen and draw the current frame ----
        screen.fill((0, 0, 0))  # fill black

        # draw_game_objects(screen)

        # ---- Present: flip the buffers so the user sees the new frame ----
        pygame.display.flip()

        # ---- Cap the frame-rate to 60 FPS and update clock ----
        clock.tick(60)

    # 7. clean up
    pygame.quit()


if __name__ == "__main__":
    main()
