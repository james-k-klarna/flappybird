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
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 700
FPS = 60

# Game difficulty levels
EASY = 0
MEDIUM = 1
HARD = 2
NIGHTMARE = 3

DIFFICULTY_SETTINGS = {
    EASY: {
        'gravity': 0.4,
        'jump_strength': -11,
        'pipe_speed': 2.5,
        'pipe_gap': 220,
        'pipe_spacing': 300,
        'pipe_width': 80,
        'name': 'EASY'
    },
    MEDIUM: {
        'gravity': 0.6,
        'jump_strength': -10,
        'pipe_speed': 3.5,
        'pipe_gap': 180,
        'pipe_spacing': 240,
        'pipe_width': 70,
        'name': 'MEDIUM'
    },
    HARD: {
        'gravity': 0.75,
        'jump_strength': -9,
        'pipe_speed': 4.5,
        'pipe_gap': 150,
        'pipe_spacing': 200,
        'pipe_width': 65,
        'name': 'HARD'
    },
    NIGHTMARE: {
        'gravity': 0.9,
        'jump_strength': -8.5,
        'pipe_speed': 5.5,
        'pipe_gap': 130,
        'pipe_spacing': 170,
        'pipe_width': 60,
        'name': 'NIGHTMARE'
    }
}

BIRD_SIZE = 35
RESTART_DELAY = 90

# Halloween Colors
NIGHT_SKY = (20, 15, 40)
DARK_PURPLE = (40, 20, 60)
MOON_YELLOW = (255, 255, 200)
ORANGE = (255, 140, 0)
DARK_ORANGE = (200, 100, 0)
PUMPKIN_ORANGE = (255, 165, 0)
PURPLE = (139, 0, 139)
GREEN_WITCH = (34, 139, 34)
DARK_GREEN = (0, 80, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (200, 0, 0)
BROWN = (101, 67, 33)
GRAY = (128, 128, 128)
WITCH_HAT_BLACK = (20, 20, 30)
BROOM_BROWN = (139, 90, 43)

# Set up display
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Halloween Flappy Witch - Spooky Edition")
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
        elif char == 'N':
            pygame.draw.rect(surface, WHITE, (1, 2, 2, 10))
            pygame.draw.rect(surface, WHITE, (5, 2, 2, 10))
            pygame.draw.rect(surface, WHITE, (2, 3, 2, 2))
            pygame.draw.rect(surface, WHITE, (3, 5, 2, 2))
            pygame.draw.rect(surface, WHITE, (4, 7, 2, 2))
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

class WitchBird:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.velocity = 0
        self.size = BIRD_SIZE
        self.angle = 0
        self.broom_animation = 0
        self.hat_bob = 0
    
    def update(self, gravity):
        self.velocity += gravity
        self.y += self.velocity
        # Tilt based on velocity
        self.angle = min(25, max(-25, self.velocity * 1.5))
        self.broom_animation += 0.4
        self.hat_bob += 0.3
    
    def jump(self, jump_strength):
        self.velocity = jump_strength
        self.angle = -20
    
    def draw(self):
        center_x = int(self.x)
        center_y = int(self.y)
        
        # Broomstick
        broom_angle = math.sin(self.broom_animation) * 5
        broom_start_x = center_x - 40
        broom_start_y = center_y + 15
        broom_end_x = center_x - 60
        broom_end_y = center_y + 20 + broom_angle
        
        # Broom handle
        pygame.draw.line(screen, BROOM_BROWN, 
                        (broom_start_x, broom_start_y),
                        (broom_end_x, broom_end_y), 4)
        
        # Broom bristles
        bristle_points = [
            (broom_end_x, broom_end_y),
            (broom_end_x - 15, broom_end_y + 8),
            (broom_end_x - 10, broom_end_y + 5),
            (broom_end_x - 5, broom_end_y + 10)
        ]
        pygame.draw.polygon(screen, BROWN, bristle_points)
        
        # Witch body (sitting on broom)
        body_y = center_y + 10
        pygame.draw.circle(screen, (80, 40, 100), (center_x, body_y), self.size - 5)
        pygame.draw.circle(screen, (100, 50, 120), (center_x, body_y), self.size - 8)
        
        # Witch hat with animation
        hat_bob_offset = int(math.sin(self.hat_bob) * 2)
        hat_top_x = center_x
        hat_top_y = center_y - 25 + hat_bob_offset
        hat_bottom_left = (center_x - 18, center_y - 5 + hat_bob_offset)
        hat_bottom_right = (center_x + 18, center_y - 5 + hat_bob_offset)
        
        # Hat brim
        pygame.draw.polygon(screen, WITCH_HAT_BLACK, [
            hat_bottom_left,
            (center_x - 22, center_y + 2 + hat_bob_offset),
            (center_x + 22, center_y + 2 + hat_bob_offset),
            hat_bottom_right
        ])
        
        # Hat cone
        hat_points = [
            (hat_top_x, hat_top_y),
            hat_bottom_left,
            (center_x - 12, center_y - 3 + hat_bob_offset),
            (center_x, center_y - 10 + hat_bob_offset)
        ]
        pygame.draw.polygon(screen, WITCH_HAT_BLACK, hat_points)
        hat_points2 = [
            (hat_top_x, hat_top_y),
            hat_bottom_right,
            (center_x + 12, center_y - 3 + hat_bob_offset),
            (center_x, center_y - 10 + hat_bob_offset)
        ]
        pygame.draw.polygon(screen, WITCH_HAT_BLACK, hat_points2)
        
        # Face
        face_x = center_x
        face_y = center_y - 5
        pygame.draw.circle(screen, (220, 180, 180), (face_x, face_y), 12)
        
        # Eyes
        eye_y = face_y - 3
        pygame.draw.circle(screen, BLACK, (face_x - 5, eye_y), 3)
        pygame.draw.circle(screen, BLACK, (face_x + 5, eye_y), 3)
        
        # Nose
        nose_points = [
            (face_x, face_y + 2),
            (face_x - 3, face_y + 6),
            (face_x + 3, face_y + 6)
        ]
        pygame.draw.polygon(screen, (200, 150, 150), nose_points)
        
        # Cape/cloak
        cape_points = [
            (center_x - 20, body_y),
            (center_x - 25, body_y + 15),
            (center_x + 25, body_y + 15),
            (center_x + 20, body_y)
        ]
        pygame.draw.polygon(screen, (60, 20, 80), cape_points)
        
        # Magic sparkles
        sparkle_time = int(self.broom_animation * 2) % 8
        for i in range(3):
            sparkle_x = center_x + random.randint(-30, 30)
            sparkle_y = center_y + random.randint(-20, -10)
            if sparkle_time % 4 == i:
                pygame.draw.circle(screen, MOON_YELLOW, (sparkle_x, sparkle_y), 2)
    
    def get_rect(self):
        return pygame.Rect(self.x - self.size, self.y - self.size, 
                          self.size * 2, self.size * 2)

class PumpkinPipe:
    def __init__(self, x, difficulty):
        self.x = x
        settings = DIFFICULTY_SETTINGS[difficulty]
        self.width = settings['pipe_width']
        gap_position = random.randint(120, SCREEN_HEIGHT - 120 - settings['pipe_gap'])
        self.top_height = gap_position
        self.bottom_y = gap_position + settings['pipe_gap']
        self.bottom_height = SCREEN_HEIGHT - self.bottom_y
        self.passed = False
        self.pumpkin_face_offset = random.randint(0, 30)
        self.animation = 0
    
    def update(self, speed):
        self.x -= speed
        self.animation += 0.1
    
    def draw_pumpkin(self, x, y, width, height, is_top):
        # Pumpkin body
        pumpkin_color = PUMPKIN_ORANGE if int(self.animation) % 4 < 2 else DARK_ORANGE
        pygame.draw.ellipse(screen, pumpkin_color, 
                          (x, y, width, height))
        
        # Pumpkin ridges
        for i in range(3):
            ridge_x = x + (width // 4) * (i + 1)
            pygame.draw.line(screen, DARK_ORANGE, 
                           (ridge_x, y), (ridge_x, y + height), 2)
        
        # Glowing eyes (carved pumpkin)
        eye_size = 8
        glow_intensity = int(255 * (0.7 + 0.3 * math.sin(self.animation)))
        glow_color = (glow_intensity, glow_intensity // 2, 0)
        
        eye_y = y + height // 3 if is_top else y + height // 3
        left_eye_x = x + width // 3
        right_eye_x = x + (width * 2) // 3
        
        # Eye glow
        pygame.draw.circle(screen, glow_color, (left_eye_x, eye_y), eye_size + 2)
        pygame.draw.circle(screen, glow_color, (right_eye_x, eye_y), eye_size + 2)
        
        # Eye holes
        pygame.draw.circle(screen, BLACK, (left_eye_x, eye_y), eye_size)
        pygame.draw.circle(screen, BLACK, (right_eye_x, eye_y), eye_size)
        
        # Mouth
        mouth_y = y + (height * 2) // 3 if is_top else y + (height * 2) // 3
        mouth_points = [
            (x + width // 4, mouth_y),
            (x + width // 4 + 5, mouth_y + 8),
            (x + (width * 3) // 4 - 5, mouth_y + 8),
            (x + (width * 3) // 4, mouth_y)
        ]
        pygame.draw.polygon(screen, BLACK, mouth_points)
        
        # Stem
        stem_y = y - 8 if is_top else y + height
        pygame.draw.rect(screen, DARK_GREEN, 
                        (x + width // 2 - 3, stem_y, 6, 10))
    
    def draw(self):
        # Top pumpkin pipe
        self.draw_pumpkin(self.x, 0, self.width, self.top_height, True)
        
        # Bottom pumpkin pipe
        self.draw_pumpkin(self.x, self.bottom_y, self.width, self.bottom_height, False)
    
    def get_top_rect(self):
        return pygame.Rect(self.x, 0, self.width, self.top_height)
    
    def get_bottom_rect(self):
        return pygame.Rect(self.x, self.bottom_y, self.width, self.bottom_height)
    
    def is_off_screen(self):
        return self.x + self.width < 0

class Game:
    def __init__(self):
        self.difficulty = MEDIUM
        self.witch = WitchBird(150, SCREEN_HEIGHT // 2)
        self.pipes = []
        self.score = 0
        self.high_score = 0
        self.game_over = False
        self.pipe_timer = 0
        self.restart_timer = 0
        self.font = BitmapFont()
        self.moon_phase = 0
        self.stars = []
        self.init_stars()
        self.reset()
    
    def init_stars(self):
        for _ in range(50):
            self.stars.append({
                'x': random.randint(0, SCREEN_WIDTH),
                'y': random.randint(0, SCREEN_HEIGHT - 100),
                'size': random.randint(1, 3),
                'twinkle': random.uniform(0, math.pi * 2)
            })
    
    def reset(self):
        self.witch = WitchBird(150, SCREEN_HEIGHT // 2)
        self.pipes = []
        self.score = 0
        self.game_over = False
        self.pipe_timer = 0
        self.restart_timer = 0
        # Add initial pipe
        self.pipes.append(PumpkinPipe(SCREEN_WIDTH, self.difficulty))
    
    def change_difficulty(self, new_difficulty):
        if 0 <= new_difficulty <= NIGHTMARE:
            self.difficulty = new_difficulty
            self.reset()
    
    def update(self):
        if self.game_over:
            self.restart_timer += 1
            if self.restart_timer >= RESTART_DELAY:
                self.reset()
            return
        
        settings = DIFFICULTY_SETTINGS[self.difficulty]
        
        # Update witch
        self.witch.update(settings['gravity'])
        self.moon_phase += 0.01
        
        # Check boundaries
        if self.witch.y - self.witch.size < 0:
            self.witch.y = self.witch.size
            self.witch.velocity = 0
        if self.witch.y + self.witch.size > SCREEN_HEIGHT - 60:
            self.game_over = True
            if self.score > self.high_score:
                self.high_score = self.score
            return
        
        # Update pipes
        for pipe in self.pipes[:]:
            pipe.update(settings['pipe_speed'])
            
            # Check collision
            witch_rect = self.witch.get_rect()
            if witch_rect.colliderect(pipe.get_top_rect()) or \
               witch_rect.colliderect(pipe.get_bottom_rect()):
                self.game_over = True
                if self.score > self.high_score:
                    self.high_score = self.score
                return
            
            # Check if passed pipe
            if not pipe.passed and pipe.x + pipe.width < self.witch.x:
                pipe.passed = True
                self.score += 1
            
            # Remove off-screen pipes
            if pipe.is_off_screen():
                self.pipes.remove(pipe)
        
        # Add new pipes
        self.pipe_timer += 1
        if self.pipe_timer >= settings['pipe_spacing']:
            self.pipes.append(PumpkinPipe(SCREEN_WIDTH, self.difficulty))
            self.pipe_timer = 0
    
    def draw_night_sky(self):
        # Night sky gradient
        for y in range(SCREEN_HEIGHT - 60):
            color_ratio = y / (SCREEN_HEIGHT - 60)
            r = int(NIGHT_SKY[0] * (1 - color_ratio) + DARK_PURPLE[0] * color_ratio)
            g = int(NIGHT_SKY[1] * (1 - color_ratio) + DARK_PURPLE[1] * color_ratio)
            b = int(NIGHT_SKY[2] * (1 - color_ratio) + DARK_PURPLE[2] * color_ratio)
            pygame.draw.line(screen, (r, g, b), (0, y), (SCREEN_WIDTH, y))
        
        # Stars
        for star in self.stars:
            twinkle = int(255 * (0.5 + 0.5 * math.sin(star['twinkle'] + self.moon_phase * 5)))
            star_color = (twinkle, twinkle, twinkle)
            pygame.draw.circle(screen, star_color, 
                             (star['x'], star['y']), star['size'])
        
        # Moon
        moon_x = SCREEN_WIDTH - 120
        moon_y = 80
        moon_radius = 40
        pygame.draw.circle(screen, MOON_YELLOW, (moon_x, moon_y), moon_radius)
        # Moon phases
        phase_offset = int(self.moon_phase * 20) % 40
        pygame.draw.circle(screen, NIGHT_SKY, 
                         (moon_x - phase_offset // 2, moon_y), moon_radius)
    
    def draw_ground(self):
        # Dark ground with texture
        pygame.draw.rect(screen, (30, 20, 15), 
                        (0, SCREEN_HEIGHT - 60, SCREEN_WIDTH, 60))
        # Grass/tombstones texture
        for i in range(0, SCREEN_WIDTH, 25):
            # Simple grass tufts
            pygame.draw.line(screen, DARK_GREEN, 
                           (i, SCREEN_HEIGHT - 60), (i + 5, SCREEN_HEIGHT - 65), 2)
            pygame.draw.line(screen, DARK_GREEN, 
                           (i + 10, SCREEN_HEIGHT - 60), (i + 15, SCREEN_HEIGHT - 65), 2)
    
    def draw(self):
        # Background
        self.draw_night_sky()
        
        # Pipes (pumpkins)
        for pipe in self.pipes:
            pipe.draw()
        
        # Ground
        self.draw_ground()
        
        # Witch
        if not self.game_over:
            self.witch.draw()
        
        # UI
        settings = DIFFICULTY_SETTINGS[self.difficulty]
        self.font.render_text(screen, f"SCORE: {self.score}", 10, 10, ORANGE, 2)
        if self.high_score > 0:
            self.font.render_text(screen, f"HIGH: {self.high_score}", 10, 40, MOON_YELLOW, 2)
        self.font.render_text(screen, f"LEVEL: {settings['name']}", 10, 70, (200, 100, 255), 2)
        
        # Game over message
        if self.game_over:
            self.font.render_text(screen, "GAME OVER", 
                                SCREEN_WIDTH//2 - 100, SCREEN_HEIGHT//2 - 60, RED, 4)
            self.font.render_text(screen, "RESTARTING...", 
                                SCREEN_WIDTH//2 - 80, SCREEN_HEIGHT//2 + 30, ORANGE, 2)
        
        # Instructions
        if not self.game_over and self.score == 0:
            self.font.render_text(screen, "SPACE/UP/W to fly", 
                                10, SCREEN_HEIGHT - 90, WHITE, 1)
            self.font.render_text(screen, "1-4: Change difficulty", 
                                10, SCREEN_HEIGHT - 75, WHITE, 1)

def main():
    game = Game()
    running = True
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE or event.key == pygame.K_UP or \
                   event.key == pygame.K_w or event.key == pygame.K_RETURN:
                    if not game.game_over:
                        settings = DIFFICULTY_SETTINGS[game.difficulty]
                        game.witch.jump(settings['jump_strength'])
                    else:
                        game.reset()
                elif event.key == pygame.K_ESCAPE:
                    running = False
                # Difficulty selection
                elif event.key == pygame.K_1:
                    game.change_difficulty(EASY)
                elif event.key == pygame.K_2:
                    game.change_difficulty(MEDIUM)
                elif event.key == pygame.K_3:
                    game.change_difficulty(HARD)
                elif event.key == pygame.K_4:
                    game.change_difficulty(NIGHTMARE)
        
        game.update()
        game.draw()
        pygame.display.flip()
        clock.tick(FPS)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
