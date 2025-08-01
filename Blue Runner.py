import pygame
import math

pygame.init()

WIDTH = 800
HEIGHT = 600
FPS = 60

BLUE = (30, 144, 255)
GREEN = (34, 139, 34)  
BROWN = (160, 82, 45)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (220, 20, 60)
YELLOW = (255, 215, 0)
PURPLE = (147, 112, 219)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)
small_font = pygame.font.Font(None, 24)

player_x = 100
player_y = 400
player_size = 32
player_speed_x = 0
player_speed_y = 0
player_move_speed = 5
player_jump_strength = 15
player_on_ground = False
player_facing_right = True
player_spinning = False
player_spin_power = 0

score = 0
lives = 3
current_level = 0
game_state = "playing"  # playing, level complete, game over, victory

level1_platforms = [
    [0, 550, 300, 50],
    [400, 450, 200, 30],
    [650, 350, 150, 30],
    [200, 300, 100, 30],
    [500, 200, 150, 30]
]

level1_rings = [
    [150, 500, False, 0], 
    [450, 400, False, 0],
    [700, 300, False, 0],
    [250, 250, False, 0],
    [550, 150, False, 0]
]

level1_enemies = [
    [450, 420, 1, -1, True],
    [700, 320, 1, -1, True]
]

level1_goal = [550, 140, 40, 60, 0]

level2_platforms = [
    [0, 550, 200, 50],
    [300, 500, 100, 30],
    [500, 400, 150, 30],
    [100, 350, 80, 30],
    [350, 280, 120, 30],
    [600, 200, 100, 30],
    [200, 150, 150, 30]
]

level2_rings = [
    [100, 500, False, 0],
    [350, 450, False, 0],
    [575, 350, False, 0],
    [140, 300, False, 0],
    [410, 230, False, 0],
    [650, 150, False, 0],
    [275, 100, False, 0]
]

level2_enemies = [
    [350, 450, 1.5, -1, True],
    [575, 350, 1.5, -1, True],
    [650, 170, 1.5, -1, True],
    [275, 120, 1, -1, True]
]

level2_goal = [275, 90, 40, 60, 0]

level3_platforms = [
    [0, 550, 150, 50],
    [200, 500, 80, 20],
    [350, 450, 60, 20],
    [480, 380, 100, 20],
    [150, 320, 70, 20],
    [300, 250, 90, 20],
    [500, 180, 80, 20],
    [650, 120, 150, 20],
    [100, 100, 60, 20]
]

level3_rings = [
    [75, 500, False, 0],
    [240, 450, False, 0],
    [380, 400, False, 0],
    [530, 330, False, 0],
    [185, 270, False, 0],
    [345, 200, False, 0],
    [540, 130, False, 0],
    [725, 70, False, 0],
    [130, 50, False, 0]
]

level3_enemies = [
    [240, 470, 2, -1, True],
    [380, 420, 2, -1, True],
    [530, 350, 2, -1, True],
    [345, 220, 1.5, -1, True],
    [540, 150, 2, -1, True],
    [725, 90, 1.5, -1, True]
]

level3_goal = [130, 40, 40, 60, 0]

all_platforms = [level1_platforms, level2_platforms, level3_platforms]
all_rings = [level1_rings, level2_rings, level3_rings]
all_enemies = [level1_enemies, level2_enemies, level3_enemies]
all_goals = [level1_goal, level2_goal, level3_goal]
all_player_starts = [[100, 400], [100, 400], [75, 400]]
all_bg_colors = [[135, 206, 235], [100, 150, 200], [50, 100, 150]]

def reset_level():
    global player_x, player_y, player_speed_x, player_speed_y, player_spinning, player_spin_power
    
    start_pos = all_player_starts[current_level]
    player_x = start_pos[0]
    player_y = start_pos[1] 
    player_speed_x = 0
    player_speed_y = 0
    player_spinning = False
    player_spin_power = 0
    
    rings = all_rings[current_level]
    for i in range(len(rings)):
        rings[i][2] = False
    
    enemies = all_enemies[current_level]
    for i in range(len(enemies)):
        enemies[i][3] = -1 
        enemies[i][4] = True

def restart_game():
    global score, lives, current_level, game_state
    score = 0
    lives = 3
    current_level = 0
    game_state = "playing"
    reset_level()

def next_level():
    global current_level, game_state
    current_level += 1
    if current_level >= len(all_platforms):
        game_state = "victory"
    else:
        game_state = "playing"
        reset_level()

def draw_gradient_bg():
    bg_color = all_bg_colors[current_level]
    for y in range(HEIGHT):
        brightness = y / HEIGHT
        r = min(255, max(0, int(bg_color[0] + bg_color[0] * brightness * 0.3)))
        g = min(255, max(0, int(bg_color[1] + bg_color[1] * brightness * 0.3)))
        b = min(255, max(0, int(bg_color[2] + bg_color[2] * brightness * 0.3)))
        pygame.draw.line(screen, (r, g, b), (0, y), (WIDTH, y))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key == pygame.K_r and game_state == "game_over":
                restart_game()
            elif event.key == pygame.K_RETURN and game_state == "level_complete":
                next_level()
    
    if game_state == "playing":
        keys = pygame.key.get_pressed()
        
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            if not player_spinning:
                player_speed_x = -player_move_speed
                player_facing_right = False
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            if not player_spinning:
                player_speed_x = player_move_speed
                player_facing_right = True
        else:
            if not player_spinning:
                player_speed_x *= 0.8
        
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            if player_on_ground:
                player_spinning = True
                player_spin_power = min(player_spin_power + 0.5, 20)
        else:
            if player_spinning and player_spin_power > 0:
                direction = 1 if player_facing_right else -1
                player_speed_x = direction * player_spin_power
                player_spinning = False
                player_spin_power = 0
        
        if (keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]) and player_on_ground:
            player_speed_y = -player_jump_strength
            player_on_ground = False
        
        player_speed_y += 0.8
        
        if player_speed_x > 15:
            player_speed_x = 15
        elif player_speed_x < -15:
            player_speed_x = -15
        if player_speed_y > 20:
            player_speed_y = 20
        elif player_speed_y < -20:
            player_speed_y = -20
        
        player_x += player_speed_x
        player_y += player_speed_y
        
        player_rect = pygame.Rect(player_x, player_y, player_size, player_size)
        player_on_ground = False
        platforms = all_platforms[current_level]
        
        for platform in platforms:
            platform_rect = pygame.Rect(platform[0], platform[1], platform[2], platform[3])
            if player_rect.colliderect(platform_rect):
                if player_speed_y > 0 and player_rect.bottom <= platform_rect.bottom:
                    player_y = platform[1] - player_size
                    player_speed_y = 0
                    player_on_ground = True
                elif player_speed_y < 0 and player_rect.top >= platform_rect.top:
                    player_y = platform[1] + platform[3]
                    player_speed_y = 0
                elif player_speed_x > 0:
                    player_x = platform[0] - player_size
                    player_speed_x = 0
                elif player_speed_x < 0:
                    player_x = platform[0] + platform[2]
                    player_speed_x = 0
        
        if player_x < 0:
            player_x = 0
        elif player_x > WIDTH - player_size:
            player_x = WIDTH - player_size
        
        if player_y > HEIGHT:
            lives -= 1
            if lives <= 0:
                game_state = "game_over"
            else:
                reset_level()
        
        rings = all_rings[current_level]
        for ring in rings:
            ring[3] += 5
            if not ring[2]:
                ring_rect = pygame.Rect(ring[0] - 10, ring[1] - 10, 20, 20)
                if player_rect.colliderect(ring_rect):
                    ring[2] = True
                    score += 10
        
        enemies = all_enemies[current_level]
        for enemy in enemies:
            if not enemy[4]:  # not alive
                continue
                
            enemy[0] += enemy[2] * enemy[3]
            
            enemy_rect = pygame.Rect(enemy[0], enemy[1], 24, 24)
            has_platform = False
            
            for platform in platforms:
                platform_rect = pygame.Rect(platform[0], platform[1], platform[2], platform[3])
                if (enemy_rect.bottom >= platform_rect.top and 
                    enemy_rect.bottom <= platform_rect.bottom + 10 and
                    enemy_rect.centerx >= platform_rect.left and 
                    enemy_rect.centerx <= platform_rect.right):
                    has_platform = True
                    break
            
            if not has_platform or enemy[0] <= 50 or enemy[0] >= WIDTH - 50:
                enemy[3] *= -1
            
            if enemy[4] and player_rect.colliderect(enemy_rect):
                if player_speed_y > 0:
                    enemy[4] = False  # kill enemy
                    player_speed_y = -10
                    score += 50
                else:
                    lives -= 1
                    if lives <= 0:
                        game_state = "game_over"
                    else:
                        reset_level()
        
        goal = all_goals[current_level]
        goal[4] += 3
        goal_rect = pygame.Rect(goal[0], goal[1], goal[2], goal[3])
        if player_rect.colliderect(goal_rect):
            score += 200
            game_state = "level_complete"
    
    draw_gradient_bg()
    
    platforms = all_platforms[current_level]
    for platform in platforms:
        color = GREEN if current_level == 0 else (BROWN if current_level == 1 else PURPLE)
        pygame.draw.rect(screen, color, (platform[0], platform[1], platform[2], platform[3]))
        pygame.draw.rect(screen, BLACK, (platform[0], platform[1], platform[2], platform[3]), 2)
    
    rings = all_rings[current_level]
    for ring in rings:
        if not ring[2]:
            bounce = math.sin(math.radians(ring[3])) * 3
            ring_y = int(ring[1] + bounce)
            pygame.draw.circle(screen, YELLOW, (int(ring[0]), ring_y), 8)
            pygame.draw.circle(screen, BLACK, (int(ring[0]), ring_y), 8, 2)
            pygame.draw.circle(screen, BLACK, (int(ring[0]), ring_y), 4)
    
    enemies = all_enemies[current_level]
    for enemy in enemies:
        if enemy[4]:
            enemy_rect = pygame.Rect(enemy[0], enemy[1], 24, 24)
            pygame.draw.ellipse(screen, RED, enemy_rect)
            pygame.draw.ellipse(screen, BLACK, enemy_rect, 2)
    
    goal = all_goals[current_level]
    center_x = goal[0] + goal[2] // 2
    center_y = goal[1] + goal[3] // 2
    for i in range(4):
        angle = goal[4] + i * 90
        x_pos = center_x + math.cos(math.radians(angle)) * 15
        y_pos = center_y + math.sin(math.radians(angle)) * 10
        pygame.draw.circle(screen, PURPLE, (int(x_pos), int(y_pos)), 8)
    
    center_x = int(player_x + player_size // 2)
    center_y = int(player_y + player_size // 2)
    
    if player_spinning:
        for i in range(3):
            pygame.draw.circle(screen, BLUE, (center_x, center_y), 16 - i * 3)
    else:
        pygame.draw.circle(screen, BLUE, (center_x, center_y), 16)
        eye_x = center_x + (5 if player_facing_right else -5)
        pygame.draw.circle(screen, WHITE, (eye_x, center_y - 3), 3)
        pygame.draw.circle(screen, BLACK, (eye_x + (1 if player_facing_right else -1), center_y - 3), 2)
    
    score_text = font.render(f"score {score}", True, WHITE)
    lives_text = font.render(f"Lives{lives}", True, WHITE)
    level_text = font.render(f"current_level {current_level + 1}", True, WHITE)
    
    pygame.draw.rect(screen, BLACK, (5, 5, 220, 80))
    pygame.draw.rect(screen, WHITE, (5, 5, 220, 80), 2)
    
    screen.blit(score_text, (10, 10))
    screen.blit(lives_text, (10, 35))
    screen.blit(level_text, (10, 60))
    
    help_text = small_font.render("WASD: Move, Space: Jump, Down: Spin", True, WHITE)
    pygame.draw.rect(screen, BLACK, (5, HEIGHT - 30, 350, 25))
    screen.blit(help_text, (10, HEIGHT - 25))
    
    if game_state == "level_complete":
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))
        
        complete_text = font.render("Level Complete!", True, YELLOW)
        bonus_text = font.render("Bonus: +200", True, WHITE)
        continue_text = small_font.render("Press Enter to continue", True, WHITE)
        
        screen.blit(complete_text, (WIDTH//2 - complete_text.get_width()//2, HEIGHT//2 - 40))
        screen.blit(bonus_text, (WIDTH//2 - bonus_text.get_width()//2, HEIGHT//2))
        screen.blit(continue_text, (WIDTH//2 - continue_text.get_width()//2, HEIGHT//2 + 40))
    
    elif game_state == "game_over":
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))
        
        game_over_text = font.render("Game Over", True, RED)
        final_score_text = font.render(f"Final Score: {score}", True, WHITE)
        restart_text = small_font.render("Press R to restart", True, WHITE)
        
        screen.blit(game_over_text, (WIDTH//2 - game_over_text.get_width()//2, HEIGHT//2 - 40))
        screen.blit(final_score_text, (WIDTH//2 - final_score_text.get_width()//2, HEIGHT//2))
        screen.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, HEIGHT//2 + 40))
    
    elif game_state == "victory":
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(YELLOW)
        screen.blit(overlay, (0, 0))
        
        victory_text = font.render("Congratulations!", True, PURPLE)
        complete_text = font.render("All levels completed!", True, BLACK)
        final_score_text = font.render(f"Final Score:  {score}", True, BLACK)
        
        screen.blit(victory_text, (WIDTH//2 - victory_text.get_width()//2, HEIGHT//2 - 60))
        screen.blit(complete_text, (WIDTH//2 - complete_text.get_width()//2, HEIGHT//2 - 20))
        screen.blit(final_score_text, (WIDTH//2 - final_score_text.get_width()//2, HEIGHT//2 + 20))
    
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()