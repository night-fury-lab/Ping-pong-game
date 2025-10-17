import pygame
from .paddle import Paddle
from .ball import Ball

# Game Engine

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

        self.game_over = False
        self.game_over_start = None

        self.winning_score = 5
        self.waiting_for_replay = False



    def handle_input(self):
       
        keys = pygame.key.get_pressed()

        # If waiting for replay input
        if self.waiting_for_replay:
            if keys[pygame.K_3]:
                self.start_new_game(3)
            elif keys[pygame.K_5]:
                self.start_new_game(5)
            elif keys[pygame.K_7]:
                self.start_new_game(7)
            elif keys[pygame.K_ESCAPE]:
                pygame.quit()
                quit()
            return

    # Normal gameplay controls
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)


    def update(self):
        self.ball.move(self.player, self.ai)


        if self.ball.x <= 0:
            self.ai_score += 1
            self.ball.reset()
        elif self.ball.x >= self.width:
            self.player_score += 1
            self.ball.reset()

        self.ai.auto_track(self.ball, self.height)

    def render(self, screen):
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

       # --- Game Over Screen ---
        if self.game_over:
            font_large = pygame.font.SysFont("Arial", 60)
            text_surface = font_large.render(self.winner_text, True, WHITE)
            text_rect = text_surface.get_rect(center=(self.width // 2, self.height // 2 - 100))
            screen.blit(text_surface, text_rect)

            # --- Replay Options Menu ---
            if self.waiting_for_replay:
                font_small = pygame.font.SysFont("Arial", 30)
                options_text = "Press 3 for Best of 3, 5 for Best of 5, 7 for Best of 7, or ESC to Exit"
                text_surface = font_small.render(options_text, True, WHITE)
                text_rect = text_surface.get_rect(center=(self.width // 2, self.height // 2 + 50))
                screen.blit(text_surface, text_rect)



    def check_game_over(self):
        # Check if someone just reached the winning score
        if not self.game_over:
            if self.player_score >= self.winning_score:
                self.winner_text = "Player Wins!"
                self.game_over = True
                self.game_over_start = pygame.time.get_ticks()
            elif self.ai_score >= self.winning_score:
                self.winner_text = "AI Wins!"
                self.game_over = True
                self.game_over_start = pygame.time.get_ticks()

        # Once Game Over, wait 3 seconds before showing replay menu
        if self.game_over:
            now = pygame.time.get_ticks()
            if not self.waiting_for_replay and now - self.game_over_start > 3000:
                self.waiting_for_replay = True
            return False

        return False
    
    def start_new_game(self, best_of):
        # Reset everything for a new match
        self.player_score = 0
        self.ai_score = 0
        self.ball.reset()
        self.game_over = False
        self.waiting_for_replay = False
        self.winning_score = best_of


