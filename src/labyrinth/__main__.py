import pygame
from labyrinth.objects.wall import Wall
from labyrinth.objects.object_enum import Object_color, Object_name
from labyrinth.map.map_interpreter import draw_lvl
from labyrinth.characters.player import Player
from labyrinth.objects.item import Item
from labyrinth.screens import ui


def main() -> None:
    # pygame setup
    pygame.init()
    ui.init_ui()
    screen = pygame.display.set_mode((1280, 720))#flags=pygame.FULLSCREEN)
    clock = pygame.time.Clock()
    running = True

    
    UI_WIDTH = 1000
    UI_HEIGHT = 700

    ui_surface = pygame.Surface((UI_WIDTH, UI_HEIGHT))


    ui_scale = min(
        screen.get_width() / UI_WIDTH,
        screen.get_height() / UI_HEIGHT
    )

    ui_scaled_size = (
        round(UI_WIDTH * ui_scale),
        round(UI_HEIGHT * ui_scale)
    )


    ui_offset = (
        (screen.get_width() - ui_scaled_size[0]) // 2,
        (screen.get_height() - ui_scaled_size[1]) // 2
    )

    def to_ui_coordinates(pos):
        x = int((pos[0] - ui_offset[0]) / ui_scale)
        y = int((pos[1] - ui_offset[1]) / ui_scale)
        return (x, y)

    
    state = "menu"

    
    start_button = pygame.Rect(375, 485, 250, 58)
    menu_exit_button = pygame.Rect(375, 560, 250, 58)

    
    play_button = pygame.Rect(375, 485, 250, 58)
    victory_exit_button = pygame.Rect(375, 560, 250, 58)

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
        mouse_pos = to_ui_coordinates(pygame.mouse.get_pos())
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

                click_pos = to_ui_coordinates(event.pos)

                if state == "menu":

                    if start_button.collidepoint(click_pos):
                        state = "playing"

                    if menu_exit_button.collidepoint(click_pos):
                        running = False

                if state == "victory":

                    if play_button.collidepoint(click_pos):
                        state = "playing"

                    if victory_exit_button.collidepoint(click_pos):
                        running = False

            #Temporary condition to show victory screen
            if event.type == pygame.KEYDOWN:

                if state == "playing" and event.key == pygame.K_F10:
                    state = "victory"
        


        if state == "menu":

            ui.draw_menu(
                ui_surface,
                mouse_pos,
                start_button,
                menu_exit_button
            )

            screen.fill((5, 8, 7))

            scaled_ui = pygame.transform.smoothscale(
                ui_surface,
                ui_scaled_size
            )

            screen.blit(scaled_ui, ui_offset)

            # fill the screen with a color to wipe away anything from last frame
            
        if state == "playing":
            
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

        if state == "victory":

            ui.draw_victory(
                ui_surface,
                mouse_pos,
                play_button,
                victory_exit_button
            )

            screen.fill((5, 8, 7))

            scaled_ui = pygame.transform.smoothscale(
                ui_surface,
                ui_scaled_size
            )

            screen.blit(scaled_ui, ui_offset)

        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(60)  # limits FPS to 60

    pygame.quit()


if __name__ == "__main__":
    main()
