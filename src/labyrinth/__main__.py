import pygame
from labyrinth.objects.wall import Wall
from labyrinth.objects.object_enum import Object_color, Object_name
from labyrinth.map.map_interpreter import draw_lvl
from labyrinth.characters.player import Player
from labyrinth.objects.item import Item


def main() -> None:
    # pygame setup
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))#flags=pygame.FULLSCREEN)
    clock = pygame.time.Clock()
    running = True

    lvl: list = draw_lvl("lvl1/map1.txt")
    TILE = 36
    wall = Wall(pos_x=0, pos_y=0, size_x=TILE, size_y=TILE, color=Object_color.GREEN)
    player = Player(pos_x=TILE*2, pos_y=TILE*2, size_x=TILE, size_y=TILE, color=Object_color.RED)
    coin1 = Item(name=Object_name.ITEM_COIN ,pos_x=TILE*5, pos_y=TILE*5, size_x=TILE, size_y=TILE, image=Object_color.YELLOW)
    coin2 = Item(name=Object_name.ITEM_COIN ,pos_x=TILE*5, pos_y=TILE*5, size_x=TILE, size_y=TILE, image=Object_color.YELLOW)
    coin3 = Item(name=Object_name.ITEM_COIN ,pos_x=TILE*5, pos_y=TILE*5, size_x=TILE, size_y=TILE, image="pink")
    player.collect_item(coin2)
    player.collect_item(coin3)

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

        # player 
        player.draw(screen)

        coin1.draw_item(screen)
        player.draw_inventory(screen, width=TILE)

        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(60)  # limits FPS to 60

    pygame.quit()


if __name__ == "__main__":
    main()
