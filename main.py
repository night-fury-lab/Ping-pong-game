import pygame
from game.game_engine import GameEngine

# Initialize pygame/Start application
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong - Pygame Version")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Clock
clock = pygame.time.Clock()
FPS = 60

# Game loop
engine = GameEngine(WIDTH, HEIGHT)

def main():
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # --- Handle menu input if game is over ---
            if getattr(engine, "game_over", False):
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_3:
                        engine.target_score = 2
                        engine.reset_game()
                    elif event.key == pygame.K_5:
                        engine.target_score = 3
                        engine.reset_game()
                    elif event.key == pygame.K_7:
                        engine.target_score = 4
                        engine.reset_game()

        # --- Only handle player input if not in menu ---
        if not getattr(engine, "game_over", False):
            engine.handle_input()
            engine.update()

        # Always render (so menu is visible)
        engine.render(SCREEN)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
