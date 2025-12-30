import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Game constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 700
GRID_SIZE = 30
GRID_WIDTH = 10
GRID_HEIGHT = 20
SIDEBAR_WIDTH = 200

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
CYAN = (0, 255, 255)
MAGENTA = (255, 0, 255)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)

# Tetromino shapes
SHAPES = [
    [[1, 1, 1, 1]],  # I
    [[1, 1], [1, 1]],  # O
    [[0, 1, 0], [1, 1, 1]],  # T
    [[1, 1, 0], [0, 1, 1]],  # S
    [[0, 1, 1], [1, 1, 0]],  # Z
    [[1, 0, 0], [1, 1, 1]],  # J
    [[0, 0, 1], [1, 1, 1]]   # L
]

# Tetromino colors
COLORS = [CYAN, YELLOW, MAGENTA, GREEN, RED, BLUE, ORANGE]

class Tetromino:
    def __init__(self):
        self.shape_idx = random.randint(0, len(SHAPES) - 1)
        self.shape = SHAPES[self.shape_idx]
        self.color = COLORS[self.shape_idx]
        self.x = GRID_WIDTH // 2 - len(self.shape[0]) // 2
        self.y = 0

    def rotate(self):
        # Transpose the shape matrix and reverse each row for clockwise rotation
        rows = len(self.shape)
        cols = len(self.shape[0])
        rotated = [[0 for _ in range(rows)] for _ in range(cols)]
        
        for r in range(rows):
            for c in range(cols):
                rotated[c][rows - 1 - r] = self.shape[r][c]
        
        return rotated

class TetrisGame:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Tetris")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 36)
        self.small_font = pygame.font.SysFont(None, 24)
        
        self.reset_game()
        
    def reset_game(self):
        self.grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        self.current_piece = Tetromino()
        self.next_piece = Tetromino()
        self.game_over = False
        self.score = 0
        self.level = 1
        self.lines_cleared = 0
        self.fall_speed = 0.5  # seconds per grid cell
        self.fall_time = 0
        
    def valid_position(self, shape, x, y):
        for r, row in enumerate(shape):
            for c, cell in enumerate(row):
                if cell:
                    # Check if position is within grid boundaries
                    if x + c < 0 or x + c >= GRID_WIDTH or y + r >= GRID_HEIGHT:
                        return False
                    # Check if position is not occupied (and is within the grid vertically)
                    if y + r >= 0 and self.grid[y + r][x + c]:
                        return False
        return True
    
    def merge_piece(self):
        for r, row in enumerate(self.current_piece.shape):
            for c, cell in enumerate(row):
                if cell and self.current_piece.y + r >= 0:
                    self.grid[self.current_piece.y + r][self.current_piece.x + c] = self.current_piece.color
    
    def clear_lines(self):
        lines_to_clear = []
        for r in range(GRID_HEIGHT):
            if all(self.grid[r]):
                lines_to_clear.append(r)
        
        for line in lines_to_clear:
            del self.grid[line]
            self.grid.insert(0, [0 for _ in range(GRID_WIDTH)])
        
        # Update score
        cleared = len(lines_to_clear)
        if cleared > 0:
            self.lines_cleared += cleared
            self.score += [100, 300, 500, 800][min(cleared - 1, 3)] * self.level
            self.level = self.lines_cleared // 10 + 1
            self.fall_speed = max(0.05, 0.5 - (self.level - 1) * 0.05)
    
    def draw_grid(self):
        # Draw the main game grid
        grid_left = (SCREEN_WIDTH - SIDEBAR_WIDTH - GRID_WIDTH * GRID_SIZE) // 2
        grid_top = (SCREEN_HEIGHT - GRID_HEIGHT * GRID_SIZE) // 2
        
        # Draw grid background
        pygame.draw.rect(self.screen, GRAY, (grid_left - 2, grid_top - 2, 
                                           GRID_WIDTH * GRID_SIZE + 4, 
                                           GRID_HEIGHT * GRID_SIZE + 4), 2)
        
        for r in range(GRID_HEIGHT):
            for c in range(GRID_WIDTH):
                color = self.grid[r][c]
                if color:
                    pygame.draw.rect(self.screen, color, 
                                   (grid_left + c * GRID_SIZE, 
                                    grid_top + r * GRID_SIZE, 
                                    GRID_SIZE, GRID_SIZE))
                    pygame.draw.rect(self.screen, WHITE, 
                                   (grid_left + c * GRID_SIZE, 
                                    grid_top + r * GRID_SIZE, 
                                    GRID_SIZE, GRID_SIZE), 1)
        
        # Draw current piece
        for r, row in enumerate(self.current_piece.shape):
            for c, cell in enumerate(row):
                if cell:
                    pygame.draw.rect(self.screen, self.current_piece.color, 
                                   (grid_left + (self.current_piece.x + c) * GRID_SIZE, 
                                    grid_top + (self.current_piece.y + r) * GRID_SIZE, 
                                    GRID_SIZE, GRID_SIZE))
                    pygame.draw.rect(self.screen, WHITE, 
                                   (grid_left + (self.current_piece.x + c) * GRID_SIZE, 
                                    grid_top + (self.current_piece.y + r) * GRID_SIZE, 
                                    GRID_SIZE, GRID_SIZE), 1)
    
    def draw_sidebar(self):
        sidebar_left = SCREEN_WIDTH - SIDEBAR_WIDTH
        
        # Draw next piece preview
        next_text = self.font.render("Next:", True, WHITE)
        self.screen.blit(next_text, (sidebar_left + 20, 50))
        
        preview_left = sidebar_left + 50
        preview_top = 100
        
        for r, row in enumerate(self.next_piece.shape):
            for c, cell in enumerate(row):
                if cell:
                    pygame.draw.rect(self.screen, self.next_piece.color, 
                                   (preview_left + c * GRID_SIZE, 
                                    preview_top + r * GRID_SIZE, 
                                    GRID_SIZE, GRID_SIZE))
                    pygame.draw.rect(self.screen, WHITE, 
                                   (preview_left + c * GRID_SIZE, 
                                    preview_top + r * GRID_SIZE, 
                                    GRID_SIZE, GRID_SIZE), 1)
        
        # Draw score
        score_text = self.font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (sidebar_left + 20, 200))
        
        # Draw level
        level_text = self.font.render(f"Level: {self.level}", True, WHITE)
        self.screen.blit(level_text, (sidebar_left + 20, 250))
        
        # Draw lines cleared
        lines_text = self.font.render(f"Lines: {self.lines_cleared}", True, WHITE)
        self.screen.blit(lines_text, (sidebar_left + 20, 300))
        
        # Draw controls
        controls_y = 400
        controls = [
            "Controls:",
            "← → : Move",
            "↑ : Rotate",
            "↓ : Soft Drop",
            "Space : Hard Drop",
            "R : Restart",
            "ESC : Quit"
        ]
        
        for i, text in enumerate(controls):
            ctrl_text = self.small_font.render(text, True, WHITE)
            self.screen.blit(ctrl_text, (sidebar_left + 20, controls_y + i * 30))
    
    def draw_game_over(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        game_over_text = self.font.render("GAME OVER", True, RED)
        restart_text = self.small_font.render("Press R to restart", True, WHITE)
        
        text_rect = game_over_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 30))
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 30))
        
        self.screen.blit(game_over_text, text_rect)
        self.screen.blit(restart_text, restart_rect)
    
    def draw(self):
        self.screen.fill(BLACK)
        self.draw_grid()
        self.draw_sidebar()
        
        if self.game_over:
            self.draw_game_over()
        
        pygame.display.flip()
    
    def new_piece(self):
        self.current_piece = self.next_piece
        self.next_piece = Tetromino()
        
        # Check if the new piece can be placed
        if not self.valid_position(self.current_piece.shape, self.current_piece.x, self.current_piece.y):
            self.game_over = True
    
    def hard_drop(self):
        while self.valid_position(self.current_piece.shape, self.current_piece.x, self.current_piece.y + 1):
            self.current_piece.y += 1
        self.merge_piece()
        self.clear_lines()
        self.new_piece()
    
    def run(self):
        last_time = pygame.time.get_ticks()
        
        while True:
            current_time = pygame.time.get_ticks()
            delta_time = (current_time - last_time) / 1000.0  # Convert to seconds
            last_time = current_time
            
            if not self.game_over:
                self.fall_time += delta_time
                
                # Handle falling
                if self.fall_time >= self.fall_speed:
                    self.fall_time = 0
                    if self.valid_position(self.current_piece.shape, self.current_piece.x, self.current_piece.y + 1):
                        self.current_piece.y += 1
                    else:
                        self.merge_piece()
                        self.clear_lines()
                        self.new_piece()
            
            # Handle events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()
                    
                    if self.game_over and event.key == pygame.K_r:
                        self.reset_game()
                    
                    if not self.game_over:
                        if event.key == pygame.K_LEFT:
                            if self.valid_position(self.current_piece.shape, self.current_piece.x - 1, self.current_piece.y):
                                self.current_piece.x -= 1
                        
                        elif event.key == pygame.K_RIGHT:
                            if self.valid_position(self.current_piece.shape, self.current_piece.x + 1, self.current_piece.y):
                                self.current_piece.x += 1
                        
                        elif event.key == pygame.K_DOWN:
                            if self.valid_position(self.current_piece.shape, self.current_piece.x, self.current_piece.y + 1):
                                self.current_piece.y += 1
                        
                        elif event.key == pygame.K_UP:
                            rotated = self.current_piece.rotate()
                            if self.valid_position(rotated, self.current_piece.x, self.current_piece.y):
                                self.current_piece.shape = rotated
                        
                        elif event.key == pygame.K_SPACE:
                            self.hard_drop()
                        
                        elif event.key == pygame.K_r and not self.game_over:
                            self.reset_game()
            
            self.draw()
            self.clock.tick(60)

if __name__ == "__main__":
    game = TetrisGame()
    game.run()