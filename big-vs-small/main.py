# Example file showing a basic pygame "game loop"
import pygame

# pygame setup
pygame.init()

WIDTH = 1280
HEIGHT = 720
CIRCLE_COLOR = (255, 111, 97)  # coral, as (red, green, blue) from 0 to 255
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
running = True
pygame.display.set_caption("My first game!")


while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # update

   

    # draw

    screen.fill("black")
    pygame.draw.circle(screen, CIRCLE_COLOR, (WIDTH // 2, HEIGHT // 2), 80)
    pygame.draw.circle(screen, "red", (WIDTH // 2+80, HEIGHT // 2), 80)


    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()
