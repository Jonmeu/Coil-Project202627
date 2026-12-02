import pygame
from labyrinth.objects.wall import Wall
from labyrinth.objects.object_enum import Object_color
from labyrinth.map.map_interpreter import draw_lvl, find_tile
from labyrinth.map.levels import LEVELS


def main() -> None:
    # pygame setup
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))#flags=pygame.FULLSCREEN)
    clock = pygame.time.Clock()
    running = True

    level_number = 0
    level_changed = True

    while running:
        # poll for events
        # pygame.QUIT event means the user clicked X to close your window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    level_number = 0
                    level_changed = True
                if event.key == pygame.K_2:
                    level_number = 1
                    level_changed = True
                if event.key == pygame.K_3:
                    level_number = 2
                    level_changed = True

        if level_changed:
            lvl: list = draw_lvl(LEVELS[level_number]["file"])
            view_range: int = LEVELS[level_number]["view_range"]
            TILE = min(1280 // len(lvl[0]), 720 // len(lvl))
            wall = Wall(pos_x=0, pos_y=0, size_x=TILE, size_y=TILE, color=Object_color.GREEN)
            player_row, player_column = find_tile(lvl, "S")
            level_changed = False

        # fill the screen with a color to wipe away anything from last frame
        screen.fill("black")

        pos_row: int = 0
        pos_column: int = 0
        for row in lvl:
            for column in row:
                distance = (pos_row - player_row) ** 2 + (pos_column - player_column) ** 2
                if distance <= view_range ** 2:
                    if column == "#":
                        wall.draw_wall(screen, pos_x=pos_column * TILE, pos_y=pos_row * TILE)
                    else:
                        color = Object_color.FLOOR
                        if column == "S":
                            color = Object_color.START
                        if column == "E":
                            color = Object_color.EXIT
                        rect = pygame.Rect(pos_column * TILE, pos_row * TILE, TILE, TILE)
                        pygame.draw.rect(screen, color, rect)
                pos_column+=1
            pos_column = 0
            pos_row+=1


        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(60)  # limits FPS to 60

    pygame.quit()


if __name__ == "__main__":
    main()
