import pygame
from .paddle import Paddle
from .ball import Ball

pygame.mixer.init()

WHITE = (255, 255, 255)

class GameEngine:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100

        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ball = Ball(width // 2, height // 2, 7, 7, width, height)

        self.player_score = 0
        self.ai_score = 0
        self.font = pygame.font.SysFont("Arial", 30)

        # Game state
        self.game_over = False
        self.waiting_for_replay = False
        self.target_score = 5  # Default: first to 5

                # --- Load sound effects ---
        self.paddle_sound = pygame.mixer.Sound("sound/paddle_sound.wav")
        self.wall_sound = pygame.mixer.Sound("sound/wallhit_sound.wav")
        self.score_sound = pygame.mixer.Sound("sound/score_sound.wav")


    # --- Paddle Input ---
    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)

    # --- Game Updates ---
    def update(self):
        if self.game_over:
            return  # Stop updates if game over

        self.ball.move(self.player, self.ai, 
               paddle_sound=self.paddle_sound, 
               wall_sound=self.wall_sound)


        # Scoring
        if self.ball.x <= 0:
            self.ai_score += 1
            self.ball.reset()
        elif self.ball.x >= self.width:
            self.player_score += 1
            self.ball.reset()

        # Check Game Over
        if self.player_score >= self.target_score:
            self.winner_text = "🏆 Player Wins!"
            self.game_over = True
            self.waiting_for_replay = True
        elif self.ai_score >= self.target_score:
            self.winner_text = "🤖 AI Wins!"
            self.game_over = True
            self.waiting_for_replay = True

        # Move AI
        self.ai.auto_track(self.ball, self.height)

        if self.ball.x <= 0:
            self.ai_score += 1
            self.score_sound.play()
            self.ball.reset()
        elif self.ball.x >= self.width:
            self.player_score += 1
            self.score_sound.play()
            self.ball.reset()


    # --- Rendering ---
    def render(self, screen):
        screen.fill((0, 0, 0))

        if not self.game_over:
            # Draw paddles and ball
            pygame.draw.rect(screen, WHITE, self.player.rect())
            pygame.draw.rect(screen, WHITE, self.ai.rect())
            pygame.draw.ellipse(screen, WHITE, self.ball.rect())
            pygame.draw.aaline(screen, WHITE, (self.width//2, 0), (self.width//2, self.height))

            # Draw score
            player_text = self.font.render(str(self.player_score), True, WHITE)
            ai_text = self.font.render(str(self.ai_score), True, WHITE)
            screen.blit(player_text, (self.width//4, 20))
            screen.blit(ai_text, (self.width * 3//4, 20))

        else:
            # Game Over Screen
            font_large = pygame.font.SysFont("Arial", 60)
            font_small = pygame.font.SysFont("Arial", 30)

            # Winner text
            text_surface = font_large.render(self.winner_text, True, WHITE)
            text_rect = text_surface.get_rect(center=(self.width // 2, self.height // 2 - 100))
            screen.blit(text_surface, text_rect)

            # Replay options
            if self.waiting_for_replay:
                options = [
                    "Press 3 → Best of 3",
                    "Press 5 → Best of 5",
                    "Press 7 → Best of 7",
                    "Press ESC → Exit"
                ]
                for i, option in enumerate(options):
                    option_surface = font_small.render(option, True, (200, 200, 200))
                    option_rect = option_surface.get_rect(center=(self.width // 2, self.height // 2 + 40 + i * 50))
                    screen.blit(option_surface, option_rect)

    # --- Reset the game for replay ---
    def reset_game(self):
        self.player_score = 0
        self.ai_score = 0
        self.ball.reset()
        self.game_over = False
        self.waiting_for_replay = False
