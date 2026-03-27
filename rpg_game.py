import pygame
import random

# Initialize pygame
pygame.init()

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Player Class
class Player:
    def __init__(self, name):
        self.name = name
        self.health = 100
        self.attack_power = 10
        self.position = [SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2]

    def move(self, dx, dy):
        self.position[0] += dx
        self.position[1] += dy

    def attack(self, enemy):
        enemy.health -= self.attack_power

# Enemy Class
class Enemy:
    def __init__(self, name):
        self.name = name
        self.health = 50
        self.attack_power = 5

    def attack(self, player):
        player.health -= self.attack_power

# Game Loop
def main():
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Lost Miner Style RPG")
    clock = pygame.time.Clock()

    player = Player("Hero")
    enemy = Enemy("Goblin")

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Movement controls
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player.move(-5, 0)
        if keys[pygame.K_RIGHT]:
            player.move(5, 0)
        if keys[pygame.K_UP]:
            player.move(0, -5)
        if keys[pygame.K_DOWN]:
            player.move(0, 5)

        # Attack logic (for demonstration, player attacks enemy on spacebar press)
        if keys[pygame.K_SPACE]:
            player.attack(enemy)
            print(f"{player.name} attacked {enemy.name}!")

        # Clear screen
        screen.fill(BLACK)

        # Render player and enemy
        pygame.draw.rect(screen, GREEN, (player.position[0], player.position[1], 50, 50))
        pygame.draw.rect(screen, RED, (enemy.position[0], enemy.position[1], 50, 50))

        if enemy.health <= 0:
            print(f"{enemy.name} defeated!")
            running = False

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()