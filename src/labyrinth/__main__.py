import pygame
from labyrinth.objects.wall import Wall
from labyrinth.objects.object_enum import Object_color


def main() -> None:
    # pygame setup
    pygame.init()
    screen = pygame.display.set_mode(flags=pygame.FULLSCREEN)
    clock = pygame.time.Clock()
    running = True

    wall = Wall(pos_x=0, pos_y=0, size_x=40, size_y=40, color=Object_color.GREEN)

    while running:
        # poll for events
        # pygame.QUIT event means the user clicked X to close your window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # fill the screen with a color to wipe away anything from last frame
        screen.fill("gray")

        wall.draw_wall(screen)

        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(60)  # limits FPS to 60

    pygame.quit()


if __name__ == "__main__":
    main()
