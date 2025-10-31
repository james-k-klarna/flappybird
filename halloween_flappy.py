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
        'pipe_spacing': 180,
        'pipe_width': 80,
        'name': 'EASY'
    },
    MEDIUM: {
        'gravity': 0.6,
        'jump_strength': -10,
        'pipe_speed': 3.5,
        'pipe_gap': 180,
        'pipe_spacing': 150,
        'pipe_width': 70,
        'name': 'MEDIUM'
    },
    HARD: {
        'gravity': 0.75,
        'jump_strength': -9,
        'pipe_speed': 4.5,
        'pipe_gap': 150,
        'pipe_spacing': 120,
        'pipe_width': 65,
        'name': 'HARD'
    },
    NIGHTMARE: {
        'gravity': 0.9,
        'jump_strength': -8.5,
        'pipe_speed': 5.5,
        'pipe_gap': 130,
        'pipe_spacing': 100,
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
        
        # Enhanced broomstick with better detail
        broom_angle = math.sin(self.broom_animation) * 5
        broom_start_x = center_x - 40
        broom_start_y = center_y + 15
        broom_end_x = center_x - 60
        broom_end_y = center_y + 20 + broom_angle
        
        # Broom handle with shading
        pygame.draw.line(screen, BROOM_BROWN, 
                        (broom_start_x, broom_start_y),
                        (broom_end_x, broom_end_y), 5)
        # Handle highlight
        pygame.draw.line(screen, (160, 110, 55), 
                        (broom_start_x - 1, broom_start_y),
                        (broom_end_x - 1, broom_end_y), 2)
        
        # Enhanced broom bristles
        bristle_points = [
            (broom_end_x, broom_end_y),
            (broom_end_x - 18, broom_end_y + 10),
            (broom_end_x - 12, broom_end_y + 6),
            (broom_end_x - 8, broom_end_y + 10),
            (broom_end_x - 4, broom_end_y + 8),
            (broom_end_x, broom_end_y + 12)
        ]
        pygame.draw.polygon(screen, BROWN, bristle_points)
        # Bristle detail
        pygame.draw.polygon(screen, (120, 80, 40), [
            (broom_end_x - 12, broom_end_y + 6),
            (broom_end_x - 8, broom_end_y + 10),
            (broom_end_x - 4, broom_end_y + 8)
        ])
        
        # Witch body (sitting on broom) - profile view facing right with better shading
        body_y = center_y + 10
        # Body ellipse (side view) with shadow
        pygame.draw.ellipse(screen, (80, 40, 100), 
                          (center_x - 16, body_y - 13, 22, 26))
        pygame.draw.ellipse(screen, (100, 50, 120), 
                          (center_x - 14, body_y - 11, 18, 22))
        # Body highlight
        pygame.draw.ellipse(screen, (120, 70, 140), 
                          (center_x - 12, body_y - 9, 14, 18))
        
        # Enhanced witch hat with animation - side view, more prominent
        hat_bob_offset = int(math.sin(self.hat_bob) * 2)
        hat_top_x = center_x + 15
        hat_top_y = center_y - 35 + hat_bob_offset
        hat_bottom_left = (center_x - 16, center_y - 5 + hat_bob_offset)
        hat_bottom_right = (center_x + 16, center_y - 5 + hat_bob_offset)
        
        # Hat brim (side view) - more prominent with better shadow
        # Shadow layer
        pygame.draw.polygon(screen, (5, 5, 10), [
            hat_bottom_left,
            (center_x - 20, center_y + 5 + hat_bob_offset),
            (center_x + 20, center_y + 5 + hat_bob_offset),
            hat_bottom_right
        ])
        # Main brim
        brim_points = [
            hat_bottom_left,
            (center_x - 18, center_y + 3 + hat_bob_offset),
            (center_x + 18, center_y + 3 + hat_bob_offset),
            hat_bottom_right,
            (center_x + 14, center_y - 2 + hat_bob_offset)
        ]
        pygame.draw.polygon(screen, WITCH_HAT_BLACK, brim_points)
        # Brim highlight
        pygame.draw.line(screen, (50, 50, 60), 
                        (center_x - 16, center_y - 2 + hat_bob_offset),
                        (center_x + 16, center_y - 2 + hat_bob_offset), 2)
        # Brim bottom edge highlight
        pygame.draw.line(screen, (30, 30, 40), 
                        (center_x - 18, center_y + 3 + hat_bob_offset),
                        (center_x + 18, center_y + 3 + hat_bob_offset), 1)
        
        # Hat cone (side view - pointing forward/right) - taller and more dramatic
        # Back of hat
        hat_back_points = [
            (center_x - 14, center_y - 5 + hat_bob_offset),
            (center_x - 10, center_y - 15 + hat_bob_offset),
            (center_x - 5, center_y - 25 + hat_bob_offset),
            (hat_top_x - 3, hat_top_y + 2)
        ]
        pygame.draw.polygon(screen, (10, 10, 15), hat_back_points)
        
        # Main hat cone - taller and more pointed
        hat_points = [
            (hat_top_x, hat_top_y),
            hat_bottom_right,
            (center_x + 12, center_y - 8 + hat_bob_offset),
            (center_x + 8, center_y - 20 + hat_bob_offset),
            (center_x + 4, center_y - 30 + hat_bob_offset)
        ]
        pygame.draw.polygon(screen, WITCH_HAT_BLACK, hat_points)
        
        # Hat front highlight (side facing viewer)
        hat_highlight_points = [
            (hat_top_x - 1, hat_top_y),
            (center_x + 12, center_y - 8 + hat_bob_offset),
            (center_x + 8, center_y - 20 + hat_bob_offset)
        ]
        pygame.draw.polygon(screen, (40, 40, 50), hat_highlight_points)
        
        # Hat tip accent
        pygame.draw.circle(screen, (60, 60, 70), (hat_top_x, hat_top_y), 2)
        
        # Hat band/decoration (optional purple band)
        band_y = center_y - 10 + hat_bob_offset
        pygame.draw.line(screen, PURPLE, 
                        (center_x - 8, band_y),
                        (center_x + 10, band_y), 2)
        pygame.draw.line(screen, (160, 0, 160), 
                        (center_x - 7, band_y),
                        (center_x + 9, band_y), 1)
        
        # Face (profile view facing right) with better shading
        face_x = center_x + 6
        face_y = center_y - 5
        # Head circle from side with shadow
        pygame.draw.circle(screen, (200, 160, 160), (face_x - 1, face_y + 1), 11)
        pygame.draw.circle(screen, (220, 180, 180), (face_x, face_y), 10)
        # Head highlight
        pygame.draw.circle(screen, (240, 200, 200), (face_x - 2, face_y - 2), 6)
        
        # Eye (profile - single eye visible) with sparkle
        eye_x = face_x + 4
        eye_y = face_y - 2
        pygame.draw.circle(screen, BLACK, (eye_x, eye_y), 3)
        # Eye highlight
        pygame.draw.circle(screen, WHITE, (eye_x + 1, eye_y - 1), 1)
        
        # Nose (profile - pointy nose facing right) with shading
        nose_points = [
            (face_x + 9, face_y),
            (face_x + 5, face_y - 3),
            (face_x + 4, face_y),
            (face_x + 5, face_y + 3)
        ]
        pygame.draw.polygon(screen, (180, 130, 130), nose_points)
        pygame.draw.polygon(screen, (200, 150, 150), [
            (face_x + 8, face_y),
            (face_x + 5, face_y - 2),
            (face_x + 5, face_y + 2)
        ])
        
        # Cape/cloak (flowing behind, side view) with texture
        cape_points = [
            (center_x - 22, body_y - 6),
            (center_x - 28, body_y + 16),
            (center_x - 18, body_y + 20),
            (center_x + 16, body_y + 16),
            (center_x + 12, body_y - 6)
        ]
        pygame.draw.polygon(screen, (50, 15, 70), cape_points)
        pygame.draw.polygon(screen, (60, 20, 80), [
            (center_x - 20, body_y - 5),
            (center_x - 25, body_y + 15),
            (center_x - 15, body_y + 18),
            (center_x + 15, body_y + 15),
            (center_x + 10, body_y - 5)
        ])
        # Cape highlight
        pygame.draw.line(screen, (80, 40, 100), 
                        (center_x + 10, body_y - 5),
                        (center_x + 15, body_y + 15), 2)
        
        # Enhanced magic sparkles with glow
        sparkle_time = int(self.broom_animation * 2) % 8
        for i in range(4):
            sparkle_x = center_x + random.randint(-35, 35)
            sparkle_y = center_y + random.randint(-25, -10)
            if sparkle_time % 4 == i:
                # Sparkle glow
                pygame.draw.circle(screen, (255, 255, 150), (sparkle_x, sparkle_y), 4)
                pygame.draw.circle(screen, MOON_YELLOW, (sparkle_x, sparkle_y), 2)
                pygame.draw.circle(screen, WHITE, (sparkle_x, sparkle_y), 1)
    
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
        # Base pumpkin color with slight variation
        base_color = PUMPKIN_ORANGE
        shadow_color = DARK_ORANGE
        highlight_color = (255, 180, 50)
        
        # Draw rectangular jack-o'-lantern body with depth/shadow effect
        # Main body rectangle
        pygame.draw.rect(screen, base_color, (x, y, width, height))
        
        # Add depth with shadow on one side
        shadow_width = width // 8
        pygame.draw.rect(screen, shadow_color, (x, y, shadow_width, height))
        
        # Highlight on the opposite side
        highlight_x = x + width - shadow_width
        pygame.draw.rect(screen, highlight_color, (highlight_x, y, shadow_width, height))
        
        # Vertical ridges for texture (more realistic)
        for i in range(1, 4):
            ridge_x = x + (width // 4) * i
            # Subtle shadow lines
            pygame.draw.line(screen, shadow_color, 
                           (ridge_x, y + 2), (ridge_x, y + height - 2), 1)
            # Highlight lines
            pygame.draw.line(screen, highlight_color, 
                           (ridge_x + 1, y + 2), (ridge_x + 1, y + height - 2), 1)
        
        # Glowing eyes (carved pumpkin) - more dramatic glow
        eye_size = 10
        glow_intensity = int(255 * (0.8 + 0.2 * math.sin(self.animation * 1.5)))
        glow_color = (glow_intensity, glow_intensity // 1.5, 0)
        
        eye_y = y + height // 3
        left_eye_x = x + width // 3
        right_eye_x = x + (width * 2) // 3
        
        # Outer glow effect (multiple layers)
        for glow_layer in range(3, 0, -1):
            glow_alpha = glow_intensity // (glow_layer * 2)
            glow_radius = eye_size + (glow_layer * 3)
            glow_color_layer = (glow_alpha, glow_alpha // 2, 0)
            pygame.draw.circle(screen, glow_color_layer, (left_eye_x, eye_y), glow_radius)
            pygame.draw.circle(screen, glow_color_layer, (right_eye_x, eye_y), glow_radius)
        
        # Eye holes - triangular/angular for more classic jack-o'-lantern look
        # Left eye
        left_eye_points = [
            (left_eye_x - 3, eye_y - 4),
            (left_eye_x - 6, eye_y),
            (left_eye_x - 3, eye_y + 4),
            (left_eye_x + 3, eye_y + 2),
            (left_eye_x + 3, eye_y - 2)
        ]
        pygame.draw.polygon(screen, BLACK, left_eye_points)
        
        # Right eye
        right_eye_points = [
            (right_eye_x + 3, eye_y - 4),
            (right_eye_x + 6, eye_y),
            (right_eye_x + 3, eye_y + 4),
            (right_eye_x - 3, eye_y + 2),
            (right_eye_x - 3, eye_y - 2)
        ]
        pygame.draw.polygon(screen, BLACK, right_eye_points)
        
        # Inner glow from eyes
        pygame.draw.circle(screen, glow_color, (left_eye_x, eye_y), 4)
        pygame.draw.circle(screen, glow_color, (right_eye_x, eye_y), 4)
        
        # Mouth - jagged teeth for classic look
        mouth_y = y + (height * 2) // 3
        mouth_width = width // 2
        mouth_left = x + width // 4
        mouth_right = mouth_left + mouth_width
        
        # Draw jagged mouth opening
        tooth_width = mouth_width // 6
        mouth_points = []
        
        # Top of mouth (jagged)
        current_x = mouth_left
        mouth_points.append((current_x, mouth_y))
        for i in range(3):
            current_x += tooth_width
            if i % 2 == 0:
                mouth_points.append((current_x, mouth_y - 6))  # Tooth up
            else:
                mouth_points.append((current_x, mouth_y))  # Gap down
        mouth_points.append((mouth_right, mouth_y))
        
        # Bottom of mouth (jagged)
        for i in range(3, 0, -1):
            current_x -= tooth_width
            if i % 2 == 0:
                mouth_points.append((current_x, mouth_y + 8))  # Tooth down
            else:
                mouth_points.append((current_x, mouth_y + 4))  # Gap up
        
        pygame.draw.polygon(screen, BLACK, mouth_points)
        
        # Inner glow from mouth
        mouth_center_y = mouth_y + 4
        pygame.draw.rect(screen, glow_color, 
                        (mouth_left + 3, mouth_center_y - 2, mouth_width - 6, 4))
        
        # Stem on top (for top pipes) or bottom (for bottom pipes)
        stem_y = y - 12 if is_top else y + height
        stem_width = 8
        stem_height = 14
        
        # Stem with shadow
        pygame.draw.rect(screen, DARK_GREEN, 
                        (x + width // 2 - stem_width // 2, stem_y, stem_width, stem_height))
        pygame.draw.rect(screen, (0, 100, 0), 
                        (x + width // 2 - stem_width // 2, stem_y, stem_width, stem_height // 2))
        
        # Small stem highlight
        pygame.draw.line(screen, (0, 150, 0), 
                        (x + width // 2 - stem_width // 2 + 1, stem_y),
                        (x + width // 2 - stem_width // 2 + 1, stem_y + stem_height), 1)
    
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
        self.game_started = False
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
        self.game_started = False
        self.pipe_timer = 0
        self.restart_timer = 0
        # Add initial pipe
        self.pipes.append(PumpkinPipe(SCREEN_WIDTH, self.difficulty))
    
    def change_difficulty(self, new_difficulty):
        if 0 <= new_difficulty <= NIGHTMARE:
            self.difficulty = new_difficulty
            self.reset()
    
    def update(self):
        if self.game_over or not self.game_started:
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
        # Night sky gradient with richer colors
        for y in range(SCREEN_HEIGHT - 60):
            color_ratio = y / (SCREEN_HEIGHT - 60)
            # Darker at top, slightly lighter at bottom
            r = int(NIGHT_SKY[0] * (1 - color_ratio * 0.3) + DARK_PURPLE[0] * color_ratio)
            g = int(NIGHT_SKY[1] * (1 - color_ratio * 0.3) + DARK_PURPLE[1] * color_ratio)
            b = int(NIGHT_SKY[2] * (1 - color_ratio * 0.3) + DARK_PURPLE[2] * color_ratio)
            pygame.draw.line(screen, (r, g, b), (0, y), (SCREEN_WIDTH, y))
        
        # Enhanced stars with better twinkling
        for star in self.stars:
            twinkle = int(200 * (0.6 + 0.4 * math.sin(star['twinkle'] + self.moon_phase * 5)))
            star_color = (twinkle, twinkle, min(255, twinkle + 30))
            # Draw star with slight glow
            pygame.draw.circle(screen, star_color, 
                             (star['x'], star['y']), star['size'] + 1)
            # Bright core
            if star['size'] > 1:
                pygame.draw.circle(screen, (255, 255, 255), 
                                 (star['x'], star['y']), 1)
        
        # Enhanced moon with better detail
        moon_x = SCREEN_WIDTH - 120
        moon_y = 80
        moon_radius = 42
        
        # Moon glow
        for glow in range(3):
            glow_radius = moon_radius + (glow * 8)
            glow_alpha = 30 - (glow * 8)
            glow_color = (MOON_YELLOW[0] // (glow + 2), 
                         MOON_YELLOW[1] // (glow + 2), 
                         MOON_YELLOW[2] // (glow + 2))
            pygame.draw.circle(screen, glow_color, (moon_x, moon_y), glow_radius)
        
        # Main moon body
        pygame.draw.circle(screen, MOON_YELLOW, (moon_x, moon_y), moon_radius)
        
        # Moon craters for texture
        pygame.draw.circle(screen, (240, 240, 180), (moon_x - 10, moon_y - 5), 5)
        pygame.draw.circle(screen, (240, 240, 180), (moon_x + 12, moon_y + 8), 4)
        pygame.draw.circle(screen, (240, 240, 180), (moon_x + 5, moon_y + 15), 3)
        
        # Moon phases
        phase_offset = int(self.moon_phase * 20) % 40
        pygame.draw.circle(screen, NIGHT_SKY, 
                         (moon_x - phase_offset // 2, moon_y), moon_radius)
    
    def draw_ground(self):
        # Dark ground with better texture and depth
        ground_top = SCREEN_HEIGHT - 60
        
        # Main ground rectangle
        pygame.draw.rect(screen, (25, 15, 10), 
                        (0, ground_top, SCREEN_WIDTH, 60))
        
        # Ground texture layer
        for i in range(0, SCREEN_WIDTH, 20):
            # Darker patches for texture
            if i % 40 == 0:
                pygame.draw.rect(screen, (20, 12, 8), 
                               (i, ground_top + 10, 15, 50))
        
        # Enhanced grass/tombstones texture
        for i in range(0, SCREEN_WIDTH, 25):
            # Multiple grass tufts with variation
            grass_height = 6 + (i % 3)
            # Grass tuft 1
            pygame.draw.polygon(screen, DARK_GREEN, [
                (i, ground_top),
                (i + 4, ground_top - grass_height),
                (i + 2, ground_top - grass_height + 2),
                (i + 6, ground_top - 2)
            ])
            # Grass tuft 2
            pygame.draw.polygon(screen, (0, 90, 0), [
                (i + 12, ground_top),
                (i + 16, ground_top - grass_height + 1),
                (i + 14, ground_top - grass_height + 3),
                (i + 18, ground_top - 1)
            ])
        
        # Ground highlight line
        pygame.draw.line(screen, (35, 25, 15), 
                        (0, ground_top), (SCREEN_WIDTH, ground_top), 2)
    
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
            self.font.render_text(screen, "PRESS SPACE TO START", 
                                SCREEN_WIDTH//2 - 100, SCREEN_HEIGHT//2 + 30, ORANGE, 2)
        
        # Instructions
        if not self.game_over and not self.game_started:
            self.font.render_text(screen, "PRESS SPACE TO START", 
                                SCREEN_WIDTH//2 - 100, SCREEN_HEIGHT//2 - 40, ORANGE, 2)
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
                    if game.game_over:
                        game.reset()
                    elif not game.game_started:
                        game.game_started = True
                    else:
                        settings = DIFFICULTY_SETTINGS[game.difficulty]
                        game.witch.jump(settings['jump_strength'])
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
