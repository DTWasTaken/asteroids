import pygame

from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player

def main():
    # pygame initialization
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    # Create pygame groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    # Assign classes to groups
    Player.containers = (updatable, drawable)

    # Create objects
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)


    while True:
        # log
        log_state()

        # catch game quit event
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # fill screen background with black
        screen.fill("black")

        # update updatables
        updatable.update(dt)

        # draw drawables
        for item in drawable:
            item.draw(screen)

        # forget what this does
        pygame.display.flip()

        # tick the clock
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
