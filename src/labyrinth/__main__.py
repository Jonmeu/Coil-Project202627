"""Entry point of the Labyrinth game: window setup and the main game loop.

The game has three states:
    "menu"     start screen with START / EXIT buttons
    "playing"  the maze, drawn tile by tile, with the info sidebar on the right
    "victory"  shown after reaching the exit; leads to the next level or restarts
"""

from pathlib import Path
import pygame
from labyrinth.objects.wall import Wall
from labyrinth.objects.object_enum import Object_color, Object_name
from labyrinth.map.map_interpreter import draw_lvl, find_tile
from labyrinth.map.levels import LEVELS
from labyrinth.characters.player import Player
from labyrinth.objects.item import Item
from labyrinth.screens import ui
from labyrinth.screens import sidebar


# Movement keys: every direction works with the arrow keys and with WASD
MOVE_UP_KEYS = (pygame.K_UP, pygame.K_w)
MOVE_DOWN_KEYS = (pygame.K_DOWN, pygame.K_s)
MOVE_LEFT_KEYS = (pygame.K_LEFT, pygame.K_a)
MOVE_RIGHT_KEYS = (pygame.K_RIGHT, pygame.K_d)


def any_pressed(keys, key_list) -> bool:
    """Return True if at least one key of ``key_list`` is held down.

    ``keys`` is the result of pygame.key.get_pressed().
    """
    return any(keys[key] for key in key_list)


def read_env() -> dict:
    """Read KEY=VALUE pairs from the .env file in the project root (if it exists)."""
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
    # DEV enables debug keys (F10, 1-3, L); SPEED is the number of moves per second
    DEV = env.get("DEV", "false").lower() == "true"
    SPEED = int(env.get("SPEED", "7"))

    # pygame setup
    pygame.init()
    ui.init_ui()
    sidebar.init_sidebar()
    screen = pygame.display.set_mode((1280, 720))#flags=pygame.FULLSCREEN)
    clock = pygame.time.Clock()
    running = True


    # Menu and victory screens are drawn on a fixed size surface and then
    # scaled (keeping the aspect ratio) and centred in the window.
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
        """Convert window coordinates (e.g. the mouse) to UI surface coordinates."""
        x = int((pos[0] - ui_offset[0]) / ui_scale)
        y = int((pos[1] - ui_offset[1]) / ui_scale)
        return (x, y)

    def is_visible(pos_x, pos_y):
        """Return True if the tile at this pixel position is inside the player's
        circle of light (or darkness is off)."""
        if not darkness:
            return True
        row = pos_y // TILE
        column = pos_x // TILE
        player_row = player.rect.centery // TILE
        player_column = player.rect.centerx // TILE
        sight = view_range + player.torches_collected_on_current_level()
        return (row - player_row) ** 2 + (column - player_column) ** 2 <= sight ** 2


    state = "menu"

    # Buttons in UI surface coordinates
    start_button = pygame.Rect(375, 420, 250, 54)
    instructions_button = pygame.Rect(375, 490, 250, 54)
    menu_exit_button = pygame.Rect(375, 560, 250, 54)

    back_button = pygame.Rect(375, 550, 250, 54)


    play_button = pygame.Rect(375, 485, 250, 58)
    victory_exit_button = pygame.Rect(375, 560, 250, 58)

    #PLAYER_SPEED = 36

    # The sidebar always takes the right edge of the window
    sidebar_rect = pygame.Rect(
        screen.get_width() - sidebar.SIDEBAR_WIDTH, 0,
        sidebar.SIDEBAR_WIDTH, screen.get_height()
    )

    level_number = 0  # index into LEVELS
    level_changed = True  # True -> (re)load the level at the start of the next frame
    player = Player(pos_x=0, pos_y=0)
    darkness = True  # can be toggled with L in DEV mode
    last_move_time = 0  # ticks of the last move, used to limit the movement speed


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
                        level_changed = True
                        state = "playing"

                    if instructions_button.collidepoint(click_pos):
                        state = "instructions"

                    if menu_exit_button.collidepoint(click_pos):
                        running = False

                if state == "instructions":                    
                    if back_button.collidepoint(click_pos):
                        state = "menu"

                if state == "victory":

                    if play_button.collidepoint(click_pos):
                        level_number += 1
                        # After the last level start a new run from level 1
                        if level_number == len(LEVELS):
                            level_number = 0
                            player = Player(pos_x=0, pos_y=0)
                        level_changed = True
                        state = "playing"

                    if victory_exit_button.collidepoint(click_pos):
                        running = False

            # Debug keys, only active when DEV=true in .env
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
                # L ("light") toggles the darkness. It is not D, because
                # D is used for moving right (WASD).
                if event.key == pygame.K_l:
                    darkness = not darkness


        # ---- Load a level ----
        if level_changed:
            lvl: list = draw_lvl(LEVELS[level_number]["file"])
            view_range: int = LEVELS[level_number]["view_range"]
            # Tile size: the map plus a one tile margin on each side has to fit
            # in the window height and in the width left of the sidebar
            TILE = min(
                screen.get_height() // (len(lvl) + 2),
                sidebar_rect.left // (len(lvl[0]) + 2)
            )
            #TILE = TILE - TILE % PLAYER_SPEED
            # The player always moves exactly one tile per step
            PLAYER_SPEED = TILE
            wall = Wall(pos_x=0, pos_y=0, size_x=TILE, size_y=TILE, color=Object_color.GREEN)

            start_row, start_column = find_tile(lvl, "S")
            # set the player's position to the starting tile
            player.new_position(pos_x=(start_column + 1) * TILE, pos_y=(start_row + 1) * TILE, size=TILE)
            player.inventory.clear()
            # Create the items - this has to happen after the map is loaded and
            # the tile size is known, because items are placed by map tile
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
            # Count what this level offers for the run totals
            player.available_coins += len(coins)
            player.available_torches += len(torches)
            level_changed = False


        # ---- Start screen ----
        if state == "menu":

            ui.draw_menu(
                ui_surface,
                mouse_pos,
                start_button,
                instructions_button,
                menu_exit_button
            )

        # ---- Instructions screen ----
        elif state == "instructions":
            ui.draw_instructions(
                ui_surface,
                mouse_pos,
                back_button
            )
        # Draw menu and instructions screens
        if state in ("menu", "instructions"):
            screen.fill((5, 8, 7))

            scaled_ui = pygame.transform.smoothscale(
                ui_surface,
                ui_scaled_size
            )

            screen.blit(scaled_ui, ui_offset)


        # ---- Maze ----
        if state == "playing":

            # Wipe away everything from the last frame
            screen.fill("black")

            # Draw the visible tiles; the map starts one tile from the top-left corner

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

            # Capture key presses: arrow keys or WASD. Only one direction is
            # used at a time; if several are held, up wins over down over
            # left over right.
            keys = pygame.key.get_pressed()

            dx = 0
            dy = 0

            if any_pressed(keys, MOVE_UP_KEYS):
                dy = -PLAYER_SPEED

            elif any_pressed(keys, MOVE_DOWN_KEYS):
                dy = PLAYER_SPEED

            elif any_pressed(keys, MOVE_LEFT_KEYS):
                dx = -PLAYER_SPEED

            elif any_pressed(keys, MOVE_RIGHT_KEYS):
                dx = PLAYER_SPEED

            # Move the player at most SPEED times per second; walls block the move
            if pygame.time.get_ticks() - last_move_time >= 1000 // SPEED:
                if dx != 0 or dy != 0:
                    player.move(dx, dy, lvl, TILE)
                    last_move_time = pygame.time.get_ticks()

            player.draw(screen)

            # Draw the items and pick them up when the player stands on them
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

            # Info sidebar on the right: current level, coins and torches
            sidebar.draw_sidebar(screen, sidebar_rect, sidebar.SidebarInfo(
                level_number=level_number,
                level_count=len(LEVELS),
                coins_collected=player.count_items(Object_name.ITEM_COIN),
                coins_total=len(coins),
                torches_collected=player.count_items(Object_name.ITEM_TORCH),
                torches_total=len(torches),
                run_coins=player.collected_coins,
            ))

            # The level is finished when the player stands on the exit tile
            player_row = player.rect.centery // TILE - 1
            player_column = player.rect.centerx // TILE - 1
            if lvl[player_row][player_column] == "E":
                state = "victory"

        # ---- Victory screen ----
        if state == "victory":

            # Get the cumulative totals for the whole run.
            coins_collected = player.collected_coins
            torches_collected = player.collected_torches

            ui.draw_victory(
                ui_surface,
                mouse_pos,
                play_button,
                victory_exit_button,
                coins_collected=coins_collected,
                torches_collected=torches_collected,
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
