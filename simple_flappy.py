import pygame
import random
import sys
import math

# Python version compatibility check
MIN_PYTHON_VERSION = (3, 9, 6)
if sys.version_info < MIN_PYTHON_VERSION:
    print(f"Error: Python {MIN_PYTHON_VERSION[0]}.{MIN_PYTHON_VERSION[1]}.{MIN_PYTHON_VERSION[2]} or higher is required.")
    print(f"Current version: {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
    sys.exit(1)

# Initialize Pygame
try:
    pygame.init()
except Exception as e:
    print(f"Error initializing pygame: {e}")
    print("Please ensure pygame is installed: pip install pygame")
    sys.exit(1)

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
GRAVITY = 0.6
JUMP_STRENGTH = -10
PIPE_SPEED = 3
PIPE_GAP = 200
PIPE_WIDTH = 70
PIPE_SPACING = 250
BIRD_SIZE = 25
RESTART_DELAY = 60  # Frames to wait before auto-restart

# Colors
SKY_BLUE = (135, 206, 235)
DARK_BLUE = (25, 25, 112)
GREEN = (34, 139, 34)
DARK_GREEN = (0, 100, 0)
YELLOW = (255, 215, 0)
ORANGE = (255, 165, 0)
RED = (220, 20, 60)
BROWN = (139, 69, 19)
DARK_BROWN = (101, 67, 33)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)

# Set up display
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Simple Flappy Bird")
clock = pygame.time.Clock()

class BitmapFont:
    def __init__(self):
        self.char_width = 8
        self.char_height = 12
        self.chars = {}
        self.create_font()
    
    def create_font(self):
        for char in "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789: ":
            surface = pygame.Surface((self.char_width, self.char_height), pygame.SRCALPHA)
            self.draw_char(surface, char)
            self.chars[char] = surface
    
    def draw_char(self, surface, char):
        if char == 'A':
            pygame.draw.rect(surface, WHITE, (3, 10, 2, 2))
            pygame.draw.rect(surface, WHITE, (5, 10, 2, 2))
            pygame.draw.rect(surface, WHITE, (2, 2, 4, 2))
            pygame.draw.rect(surface, WHITE, (2, 6, 2, 2))
            pygame.draw.rect(surface, WHITE, (4, 6, 2, 2))
            pygame.draw.rect(surface, WHITE, (1, 4, 2, 2))
            pygame.draw.rect(surface, WHITE, (5, 4, 2, 2))
        elif char == 'B':
            pygame.draw.rect(surface, WHITE, (1, 2, 2, 10))
            pygame.draw.rect(surface, WHITE, (1, 2, 4, 2))
            pygame.draw.rect(surface, WHITE, (1, 6, 4, 2))
            pygame.draw.rect(surface, WHITE, (1, 10, 4, 2))
            pygame.draw.rect(surface, WHITE, (4, 3, 2, 3))
            pygame.draw.rect(surface, WHITE, (4, 7, 2, 3))
        elif char == 'C':
            pygame.draw.rect(surface, WHITE, (2, 2, 4, 2))
            pygame.draw.rect(surface, WHITE, (1, 4, 2, 6))
            pygame.draw.rect(surface, WHITE, (2, 10, 4, 2))
        elif char == 'D':
            pygame.draw.rect(surface, WHITE, (1, 2, 2, 10))
            pygame.draw.rect(surface, WHITE, (1, 2, 4, 2))
            pygame.draw.rect(surface, WHITE, (1, 10, 4, 2))
            pygame.draw.rect(surface, WHITE, (4, 3, 2, 7))
        elif char == 'E':
            pygame.draw.rect(surface, WHITE, (1, 2, 2, 10))
            pygame.draw.rect(surface, WHITE, (1, 2, 5, 2))
            pygame.draw.rect(surface, WHITE, (1, 6, 4, 2))
            pygame.draw.rect(surface, WHITE, (1, 10, 5, 2))
        elif char == 'F':
            pygame.draw.rect(surface, WHITE, (1, 2, 2, 10))
            pygame.draw.rect(surface, WHITE, (1, 2, 5, 2))
            pygame.draw.rect(surface, WHITE, (1, 6, 4, 2))
        elif char == 'G':
            pygame.draw.rect(surface, WHITE, (2, 2, 4, 2))
            pygame.draw.rect(surface, WHITE, (1, 4, 2, 6))
            pygame.draw.rect(surface, WHITE, (2, 10, 4, 2))
            pygame.draw.rect(surface, WHITE, (4, 6, 2, 4))
            pygame.draw.rect(surface, WHITE, (3, 6, 2, 2))
        elif char == 'H':
            pygame.draw.rect(surface, WHITE, (1, 2, 2, 10))
            pygame.draw.rect(surface, WHITE, (4, 2, 2, 10))
            pygame.draw.rect(surface, WHITE, (1, 6, 5, 2))
        elif char == 'I':
            pygame.draw.rect(surface, WHITE, (3, 2, 2, 10))
        elif char == 'L':
            pygame.draw.rect(surface, WHITE, (1, 2, 2, 10))
            pygame.draw.rect(surface, WHITE, (1, 10, 5, 2))
        elif char == 'M':
            pygame.draw.rect(surface, WHITE, (1, 2, 2, 10))
            pygame.draw.rect(surface, WHITE, (5, 2, 2, 10))
            pygame.draw.rect(surface, WHITE, (2, 3, 2, 2))
            pygame.draw.rect(surface, WHITE, (4, 3, 2, 2))
        elif char == 'O':
            pygame.draw.rect(surface, WHITE, (2, 2, 4, 2))
            pygame.draw.rect(surface, WHITE, (1, 4, 2, 6))
            pygame.draw.rect(surface, WHITE, (5, 4, 2, 6))
            pygame.draw.rect(surface, WHITE, (2, 10, 4, 2))
        elif char == 'P':
            pygame.draw.rect(surface, WHITE, (1, 2, 2, 10))
            pygame.draw.rect(surface, WHITE, (1, 2, 4, 2))
            pygame.draw.rect(surface, WHITE, (1, 6, 4, 2))
            pygame.draw.rect(surface, WHITE, (4, 3, 2, 3))
        elif char == 'R':
            pygame.draw.rect(surface, WHITE, (1, 2, 2, 10))
            pygame.draw.rect(surface, WHITE, (1, 2, 4, 2))
            pygame.draw.rect(surface, WHITE, (1, 6, 4, 2))
            pygame.draw.rect(surface, WHITE, (4, 3, 2, 3))
            pygame.draw.rect(surface, WHITE, (3, 7, 2, 2))
        elif char == 'S':
            pygame.draw.rect(surface, WHITE, (2, 2, 4, 2))
            pygame.draw.rect(surface, WHITE, (1, 4, 2, 3))
            pygame.draw.rect(surface, WHITE, (2, 6, 4, 2))
            pygame.draw.rect(surface, WHITE, (5, 8, 2, 3))
            pygame.draw.rect(surface, WHITE, (2, 10, 4, 2))
        elif char == 'T':
            pygame.draw.rect(surface, WHITE, (1, 2, 6, 2))
            pygame.draw.rect(surface, WHITE, (3, 4, 2, 8))
        elif char == 'U':
            pygame.draw.rect(surface, WHITE, (1, 2, 2, 8))
            pygame.draw.rect(surface, WHITE, (5, 2, 2, 8))
            pygame.draw.rect(surface, WHITE, (2, 10, 4, 2))
        elif char == 'V':
            pygame.draw.rect(surface, WHITE, (1, 2, 2, 6))
            pygame.draw.rect(surface, WHITE, (5, 2, 2, 6))
            pygame.draw.rect(surface, WHITE, (2, 8, 2, 2))
            pygame.draw.rect(surface, WHITE, (4, 8, 2, 2))
        elif char == 'Y':
            pygame.draw.rect(surface, WHITE, (1, 2, 2, 4))
            pygame.draw.rect(surface, WHITE, (5, 2, 2, 4))
            pygame.draw.rect(surface, WHITE, (3, 6, 2, 6))
        elif char == '0':
            pygame.draw.rect(surface, WHITE, (2, 2, 4, 2))
            pygame.draw.rect(surface, WHITE, (1, 4, 2, 6))
            pygame.draw.rect(surface, WHITE, (5, 4, 2, 6))
            pygame.draw.rect(surface, WHITE, (2, 10, 4, 2))
        elif char == '1':
            pygame.draw.rect(surface, WHITE, (3, 2, 2, 10))
        elif char == '2':
            pygame.draw.rect(surface, WHITE, (2, 2, 4, 2))
            pygame.draw.rect(surface, WHITE, (5, 4, 2, 3))
            pygame.draw.rect(surface, WHITE, (2, 6, 4, 2))
            pygame.draw.rect(surface, WHITE, (1, 8, 2, 2))
            pygame.draw.rect(surface, WHITE, (2, 10, 4, 2))
        elif char == '3':
            pygame.draw.rect(surface, WHITE, (2, 2, 4, 2))
            pygame.draw.rect(surface, WHITE, (5, 4, 2, 6))
            pygame.draw.rect(surface, WHITE, (2, 6, 4, 2))
            pygame.draw.rect(surface, WHITE, (2, 10, 4, 2))
        elif char == '4':
            pygame.draw.rect(surface, WHITE, (1, 2, 2, 5))
            pygame.draw.rect(surface, WHITE, (5, 2, 2, 10))
            pygame.draw.rect(surface, WHITE, (1, 6, 5, 2))
        elif char == '5':
            pygame.draw.rect(surface, WHITE, (1, 2, 6, 2))
            pygame.draw.rect(surface, WHITE, (1, 4, 2, 3))
            pygame.draw.rect(surface, WHITE, (2, 6, 4, 2))
            pygame.draw.rect(surface, WHITE, (5, 8, 2, 3))
            pygame.draw.rect(surface, WHITE, (2, 10, 4, 2))
        elif char == '6':
            pygame.draw.rect(surface, WHITE, (2, 2, 4, 2))
            pygame.draw.rect(surface, WHITE, (1, 4, 2, 6))
            pygame.draw.rect(surface, WHITE, (2, 6, 4, 2))
            pygame.draw.rect(surface, WHITE, (5, 8, 2, 3))
            pygame.draw.rect(surface, WHITE, (2, 10, 4, 2))
        elif char == '7':
            pygame.draw.rect(surface, WHITE, (1, 2, 6, 2))
            pygame.draw.rect(surface, WHITE, (5, 4, 2, 8))
        elif char == '8':
            pygame.draw.rect(surface, WHITE, (2, 2, 4, 2))
            pygame.draw.rect(surface, WHITE, (1, 4, 2, 6))
            pygame.draw.rect(surface, WHITE, (5, 4, 2, 6))
            pygame.draw.rect(surface, WHITE, (2, 6, 4, 2))
            pygame.draw.rect(surface, WHITE, (2, 10, 4, 2))
        elif char == '9':
            pygame.draw.rect(surface, WHITE, (2, 2, 4, 2))
            pygame.draw.rect(surface, WHITE, (1, 4, 2, 5))
            pygame.draw.rect(surface, WHITE, (5, 4, 2, 6))
            pygame.draw.rect(surface, WHITE, (2, 6, 4, 2))
            pygame.draw.rect(surface, WHITE, (2, 10, 4, 2))
        elif char == ':':
            pygame.draw.rect(surface, WHITE, (3, 4, 2, 2))
            pygame.draw.rect(surface, WHITE, (3, 8, 2, 2))
        elif char == ' ':
            pass
    
    def render_text(self, screen, text, x, y, color, scale=1):
        current_x = x
        for char in text.upper():
            if char in self.chars:
                char_surface = self.chars[char].copy()
                char_surface.fill(color, special_flags=pygame.BLEND_MULT)
                if scale > 1:
                    char_surface = pygame.transform.scale(char_surface, 
                                                       (self.char_width * scale, self.char_height * scale))
                screen.blit(char_surface, (current_x, y))
                current_x += self.char_width * scale
            else:
                current_x += self.char_width * scale

class Bird:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.velocity = 0
        self.size = BIRD_SIZE
        self.angle = 0
        self.wing_animation = 0
    
    def update(self):
        self.velocity += GRAVITY
        self.y += self.velocity
        # Tilt bird based on velocity
        self.angle = min(30, max(-30, self.velocity * 2))
        self.wing_animation += 0.3
    
    def jump(self):
        self.velocity = JUMP_STRENGTH
        self.angle = -20
    
    def draw(self):
        center_x = int(self.x)
        center_y = int(self.y)
        
        # Body - better bird shape
        pygame.draw.circle(screen, YELLOW, (center_x, center_y), self.size)
        pygame.draw.circle(screen, ORANGE, (center_x, center_y), self.size - 5)
        
        # Wing animation
        wing_offset = int(math.sin(self.wing_animation) * 3)
        wing_points = [
            (center_x - 15, center_y - 5 + wing_offset),
            (center_x - 25, center_y + wing_offset),
            (center_x - 20, center_y + 10 + wing_offset),
            (center_x - 10, center_y + 5 + wing_offset)
        ]
        pygame.draw.polygon(screen, ORANGE, wing_points)
        
        # Eye
        eye_x = center_x + 5
        eye_y = center_y - 5
        pygame.draw.circle(screen, WHITE, (eye_x, eye_y), 6)
        pygame.draw.circle(screen, BLACK, (eye_x + 2, eye_y - 1), 3)
        
        # Beak
        beak_points = [
            (center_x + self.size - 5, center_y),
            (center_x + self.size + 10, center_y - 3),
            (center_x + self.size + 10, center_y + 3)
        ]
        pygame.draw.polygon(screen, ORANGE, beak_points)
    
    def get_rect(self):
        return pygame.Rect(self.x - self.size, self.y - self.size, 
                          self.size * 2, self.size * 2)

class Pipe:
    def __init__(self, x):
        self.x = x
        self.width = PIPE_WIDTH
        gap_position = random.randint(100, SCREEN_HEIGHT - 100 - PIPE_GAP)
        self.top_height = gap_position
        self.bottom_y = gap_position + PIPE_GAP
        self.bottom_height = SCREEN_HEIGHT - self.bottom_y
        self.passed = False
    
    def update(self):
        self.x -= PIPE_SPEED
    
    def draw(self):
        # Top pipe with border
        pygame.draw.rect(screen, DARK_GREEN, (self.x - 3, 0, self.width + 6, self.top_height))
        pygame.draw.rect(screen, GREEN, (self.x, 0, self.width, self.top_height))
        pygame.draw.rect(screen, DARK_GREEN, (self.x - 3, self.top_height - 20, self.width + 6, 20))
        
        # Bottom pipe with border
        pygame.draw.rect(screen, DARK_GREEN, (self.x - 3, self.bottom_y, self.width + 6, self.bottom_height))
        pygame.draw.rect(screen, GREEN, (self.x, self.bottom_y, self.width, self.bottom_height))
        pygame.draw.rect(screen, DARK_GREEN, (self.x - 3, self.bottom_y, self.width + 6, 20))
    
    def get_top_rect(self):
        return pygame.Rect(self.x, 0, self.width, self.top_height)
    
    def get_bottom_rect(self):
        return pygame.Rect(self.x, self.bottom_y, self.width, self.bottom_height)
    
    def is_off_screen(self):
        return self.x + self.width < 0

class Game:
    def __init__(self):
        self.bird = Bird(100, SCREEN_HEIGHT // 2)
        self.pipes = []
        self.score = 0
        self.high_score = 0
        self.game_over = False
        self.pipe_timer = 0
        self.restart_timer = 0
        self.font = BitmapFont()
        self.reset()
    
    def reset(self):
        self.bird = Bird(100, SCREEN_HEIGHT // 2)
        self.pipes = []
        self.score = 0
        self.game_over = False
        self.pipe_timer = 0
        self.restart_timer = 0
        # Add initial pipe
        self.pipes.append(Pipe(SCREEN_WIDTH))
    
    def update(self):
        if self.game_over:
            self.restart_timer += 1
            # Auto-restart after delay
            if self.restart_timer >= RESTART_DELAY:
                self.reset()
            return
        
        # Update bird
        self.bird.update()
        
        # Check boundaries
        if self.bird.y - self.bird.size < 0:
            self.bird.y = self.bird.size
            self.bird.velocity = 0
        if self.bird.y + self.bird.size > SCREEN_HEIGHT - 50:  # Ground level
            self.game_over = True
            if self.score > self.high_score:
                self.high_score = self.score
            return
        
        # Update pipes
        for pipe in self.pipes[:]:
            pipe.update()
            
            # Check collision
            bird_rect = self.bird.get_rect()
            if bird_rect.colliderect(pipe.get_top_rect()) or \
               bird_rect.colliderect(pipe.get_bottom_rect()):
                self.game_over = True
                if self.score > self.high_score:
                    self.high_score = self.score
                return
            
            # Check if passed pipe
            if not pipe.passed and pipe.x + pipe.width < self.bird.x:
                pipe.passed = True
                self.score += 1
            
            # Remove off-screen pipes
            if pipe.is_off_screen():
                self.pipes.remove(pipe)
        
        # Add new pipes
        self.pipe_timer += 1
        if self.pipe_timer >= PIPE_SPACING:
            self.pipes.append(Pipe(SCREEN_WIDTH))
            self.pipe_timer = 0
    
    def draw_background(self):
        # Gradient sky
        for y in range(SCREEN_HEIGHT - 50):
            color_ratio = y / (SCREEN_HEIGHT - 50)
            r = int(SKY_BLUE[0] * (1 - color_ratio) + DARK_BLUE[0] * color_ratio)
            g = int(SKY_BLUE[1] * (1 - color_ratio) + DARK_BLUE[1] * color_ratio)
            b = int(SKY_BLUE[2] * (1 - color_ratio) + DARK_BLUE[2] * color_ratio)
            pygame.draw.line(screen, (r, g, b), (0, y), (SCREEN_WIDTH, y))
    
    def draw_ground(self):
        # Ground with texture
        pygame.draw.rect(screen, BROWN, (0, SCREEN_HEIGHT - 50, SCREEN_WIDTH, 50))
        for i in range(0, SCREEN_WIDTH, 20):
            pygame.draw.line(screen, DARK_BROWN, (i, SCREEN_HEIGHT - 50), (i + 10, SCREEN_HEIGHT - 45), 2)
            pygame.draw.line(screen, DARK_BROWN, (i + 10, SCREEN_HEIGHT - 45), (i + 20, SCREEN_HEIGHT - 50), 2)
    
    def draw(self):
        # Background
        self.draw_background()
        
        # Pipes
        for pipe in self.pipes:
            pipe.draw()
        
        # Ground
        self.draw_ground()
        
        # Bird
        if not self.game_over:
            self.bird.draw()
        
        # Score using BitmapFont
        self.font.render_text(screen, f"SCORE: {self.score}", 10, 10, WHITE, 2)
        if self.high_score > 0:
            self.font.render_text(screen, f"HIGH: {self.high_score}", 10, 40, YELLOW, 2)
        
        # Game over message
        if self.game_over:
            self.font.render_text(screen, "GAME OVER", 
                                SCREEN_WIDTH//2 - 80, SCREEN_HEIGHT//2 - 50, RED, 3)
            self.font.render_text(screen, "RESTARTING...", 
                                SCREEN_WIDTH//2 - 70, SCREEN_HEIGHT//2 + 20, WHITE, 2)

def main():
    game = Game()
    running = True
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                # Multiple keyboard controls
                if event.key == pygame.K_SPACE or event.key == pygame.K_UP or \
                   event.key == pygame.K_w or event.key == pygame.K_RETURN:
                    if not game.game_over:
                        game.bird.jump()
                    else:
                        # Manual restart if player presses before auto-restart
                        game.reset()
                elif event.key == pygame.K_ESCAPE:
                    running = False
        
        game.update()
        game.draw()
        pygame.display.flip()
        clock.tick(FPS)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
