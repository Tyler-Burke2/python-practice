import random
import pygame

pygame.init()

BLACK = (0,0,0)
GREEN = (0,255,0)
RED = (255,0,0)
WHITE = (255,255,255)
WINDOW_SIZE = 600
CELL_SIZE = 30
GRID_COUNT = 20

screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()
snake = [(10,10),(9,10),(8,10)]
direction = (1,0)
food = random.randint(0, GRID_COUNT - 1), random.randint(0, GRID_COUNT - 1)
score = 0
font = pygame.font.SysFont(None, 36)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != (0,1):
                direction = (0,-1)
            if event.key == pygame.K_DOWN and direction != (0,-1):
                direction = (0,1)
            if event.key == pygame.K_RIGHT and direction != (-1,0):
                direction = (1,0)
            if event.key == pygame.K_LEFT and direction != (1,0):
                direction = (-1,0)
        if event.type == pygame.QUIT:
            running = False
    head_x, head_y = snake[0]
    tail_x, tail_y = snake[-1]
    dir_x, dir_y = direction
    new_head = (head_x + dir_x, head_y + dir_y)
    new_tail = (tail_x + dir_x, tail_y + dir_y)
    snake.insert(0, new_head)
    if new_head != food:
        snake.pop()
    else:
        food = random.randint(0, GRID_COUNT - 1), random.randint(0, GRID_COUNT - 1)
        score += 1
    new_x, new_y = new_head
    if new_x < 0 or new_x >= GRID_COUNT or new_y < 0 or new_y >= GRID_COUNT:
        running = False
    elif new_head in snake[1:]:
        running = False
    screen.fill(BLACK)
    for x,y in snake:
        pygame.draw.rect(screen, GREEN, (x * CELL_SIZE,y * CELL_SIZE, CELL_SIZE, CELL_SIZE))
    food_x, food_y = food
    pygame.draw.rect(screen, RED, (food_x * CELL_SIZE, food_y * CELL_SIZE, CELL_SIZE, CELL_SIZE))
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10,10))
    pygame.display.update()
    clock.tick(10)