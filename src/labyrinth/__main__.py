import pygame
from labyrinth.objects.wall import Wall
from labyrinth.objects.object_enum import Object_color
from labyrinth.map.map_interpreter import draw_lvl


def main() -> None:
    # pygame setup
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))#flags=pygame.FULLSCREEN)
    clock = pygame.time.Clock()
    running = True

    lvl: list = draw_lvl("lvl1/map1.txt")
    TILE = 36
    wall = Wall(pos_x=0, pos_y=0, size_x=TILE, size_y=TILE, color=Object_color.GREEN)

    while running:
        # poll for events
        # pygame.QUIT event means the user clicked X to close your window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # fill the screen with a color to wipe away anything from last frame
        screen.fill("gray")

        pos_row: int = 1
        pos_column: int = 1
        for row in lvl:
            for column in row:
                if column == "#":
                    wall.draw_wall(screen, pos_x=pos_column * TILE, pos_y=pos_row * TILE)
                pos_column+=1
            pos_column = 1
            pos_row+=1
        pos_row = 1


        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(60)  # limits FPS to 60

    pygame.quit()


if __name__ == "__main__":
    main()
