import pygame

width = 1280
height = 720
pygame.init()

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Out of Sight")
clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    clock.tick(60)

pygame.quit()
    