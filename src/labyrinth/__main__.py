from pathlib import Path
import pygame
from labyrinth.objects.wall import Wall
from labyrinth.objects.object_enum import Object_color, Object_name
from labyrinth.map.map_interpreter import draw_lvl, find_tile
from labyrinth.map.levels import LEVELS
from labyrinth.characters.player import Player
from labyrinth.objects.item import Item
from labyrinth.screens import ui


def read_env() -> dict:
    settings = {}
    env_file = Path(__file__).parents[2] / ".env"
    if env_file.exists():
        for line in env_file.read_text().splitlines():
            if "=" in line:
                key, value = line.split("=", 1)
                settings[key.strip()] = value.strip()
    return settings


def main() -> None:
    env = read_env()
    DEV = env.get("DEV", "false").lower() == "true"
    SPEED = int(env.get("SPEED", "7"))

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

    def is_visible(pos_x, pos_y):
        if not darkness:
            return True
        row = pos_y // TILE
        column = pos_x // TILE
        player_row = player.rect.centery // TILE
        player_column = player.rect.centerx // TILE
        sight = view_range + 3 * player.torches_collected_on_current_level()
        return (row - player_row) ** 2 + (column - player_column) ** 2 <= sight ** 2


    state = "menu"


    start_button = pygame.Rect(375, 485, 250, 58)
    menu_exit_button = pygame.Rect(375, 560, 250, 58)


    play_button = pygame.Rect(375, 485, 250, 58)
    victory_exit_button = pygame.Rect(375, 560, 250, 58)

    #PLAYER_SPEED = 36

    level_number = 0
    level_changed = True
    player = Player(pos_x=0, pos_y=0)
    darkness = True
    last_move_time = 0
    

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
                        level_number += 1
                        if level_number == len(LEVELS):
                            level_number = 0
                            player = Player(pos_x=0, pos_y=0)
                        level_changed = True
                        state = "playing"

                    if victory_exit_button.collidepoint(click_pos):
                        running = False

            #Temporary condition to show victory screen
            if DEV and event.type == pygame.KEYDOWN:

                if state == "playing" and event.key == pygame.K_F10:
                    state = "victory"

                if event.key == pygame.K_1:
                    level_number = 0
                    level_changed = True
                if event.key == pygame.K_2:
                    level_number = 1
                    level_changed = True
                if event.key == pygame.K_3:
                    level_number = 2
                    level_changed = True
                if event.key == pygame.K_d:
                    darkness = not darkness


        if level_changed:
            lvl: list = draw_lvl(LEVELS[level_number]["file"])
            view_range: int = LEVELS[level_number]["view_range"]
            TILE = screen.get_height() // (len(lvl) + 2)
            #TILE = TILE - TILE % PLAYER_SPEED
            PLAYER_SPEED = TILE 
            wall = Wall(pos_x=0, pos_y=0, size_x=TILE, size_y=TILE, color=Object_color.GREEN)

            start_row, start_column = find_tile(lvl, "S")
            # set the player's position to the starting tile
            player.new_position(pos_x=(start_column + 1) * TILE, pos_y=(start_row + 1) * TILE, size=TILE)
            player.inventory.clear()
            #create items - must be created after lvl is drawn, because items are created based on lvl
            coins = []
            torches = []

            for row_index, row in enumerate(lvl):
                for column_index, tile in enumerate(row):

                    pos_x = (column_index + 1) * TILE
                    pos_y = (row_index + 1) * TILE

                    if tile == "c":
                        coin = Item(
                            name=Object_name.ITEM_COIN,
                            pos_x=pos_x,
                            pos_y=pos_y,
                            size_x=TILE,
                            size_y=TILE
                        )

                        coins.append(coin)
                    if tile == "t":
                        torch = Item(
                            name=Object_name.ITEM_TORCH,
                            pos_x=pos_x,
                            pos_y=pos_y,
                            size_x=TILE,
                            size_y=TILE
                        )

                        torches.append(torch)
            player.available_coins += len(coins)
            player.available_torches += len(torches)
            level_changed = False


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

            screen.fill("black")

            pos_row: int = 1
            pos_column: int = 1
            for row in lvl:
                for column in row:
                    pos_x = pos_column * TILE
                    pos_y = pos_row * TILE
                    if is_visible(pos_x, pos_y):
                        if column == "#":
                            wall.draw_wall(screen, pos_x=pos_x, pos_y=pos_y)
                        else:
                            color = Object_color.FLOOR
                            if column == "S":
                                color = Object_color.START
                            if column == "E":
                                color = Object_color.EXIT
                            pygame.draw.rect(screen, color, pygame.Rect(pos_x, pos_y, TILE, TILE))
                    pos_column+=1
                pos_column = 1
                pos_row+=1
            pos_row = 1

            # capture key presses
            keys = pygame.key.get_pressed()

            dx = 0
            dy = 0

            if keys[pygame.K_UP]:
                dy = -PLAYER_SPEED

            elif keys[pygame.K_DOWN]:
                dy = PLAYER_SPEED

            elif keys[pygame.K_LEFT]:
                dx = -PLAYER_SPEED

            elif keys[pygame.K_RIGHT]:
                dx = PLAYER_SPEED

            # move the player based on key presses and check for collisions
            if pygame.time.get_ticks() - last_move_time >= 1000 // SPEED:
                if dx != 0 or dy != 0:
                    player.move(dx, dy, lvl, TILE)
                    last_move_time = pygame.time.get_ticks()

            player.draw(screen)

            # draw items and check for collisions with the player
            for coin in coins:
                if is_visible(coin.pos_x, coin.pos_y):
                    coin.draw_item(screen)
                if player.rect.colliderect(pygame.Rect(coin.pos_x, coin.pos_y, coin.size_x, coin.size_y)) and not coin.collected:
                    coin.collected = True
                    player.collect_item(coin)

            for torch in torches:
                if is_visible(torch.pos_x, torch.pos_y):
                    torch.draw_item(screen)
                if player.rect.colliderect(pygame.Rect(torch.pos_x, torch.pos_y, torch.size_x, torch.size_y)) and not torch.collected:
                    torch.collected = True
                    player.collect_item(torch)

            # draw the player's inventory on the right side of the screen
            player.draw_inventory(screen, (len(lvl[0])+ 5)*TILE, TILE, TILE)

            level_text = f"Level {level_number + 1} / {len(LEVELS)}"
            level_text_center = ((len(lvl[0]) + 5) * TILE + 5 * TILE // 2, len(lvl) * TILE + TILE // 2)
            ui.draw_text(screen, level_text, ui.FONT_BUTTON, ui.WHITE, level_text_center)

            player_row = player.rect.centery // TILE - 1
            player_column = player.rect.centerx // TILE - 1
            if lvl[player_row][player_column] == "E":
                state = "victory"

        if state == "victory":

            ui.draw_victory(
                ui_surface,
                mouse_pos,
                play_button,
                victory_exit_button,
                last_level=level_number == len(LEVELS) - 1
            )

            screen.fill((5, 8, 7))

            scaled_ui = pygame.transform.smoothscale(
                ui_surface,
                ui_scaled_size
            )

            screen.blit(scaled_ui, ui_offset)

        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(20)  # limits FPS to 20

    pygame.quit()


if __name__ == "__main__":
    main()
