"""Menu and victory screens.

These screens are drawn on a fixed 1000x700 surface which __main__ scales
to the window size, so all coordinates in this module are in that space.
"""

import pygame


def init_ui():
    """Create the fonts. Must be called after pygame.init()."""
    global FONT_TITLE, FONT_SUBTITLE, FONT_BUTTON, FONT_SMALL

    FONT_TITLE = pygame.font.SysFont("georgia", 58, bold=True)
    FONT_SUBTITLE = pygame.font.SysFont("georgia", 25)
    FONT_BUTTON = pygame.font.SysFont("georgia", 27, bold=True)
    FONT_SMALL = pygame.font.SysFont("georgia", 19)

WHITE = (244, 239, 218)
DARK = (24, 35, 29)
BUTTON = (66, 83, 55)
BUTTON_HOVER = (105, 126, 75)
BUTTON_BORDER = (190, 173, 119)  # gold-ish outline used for panels and buttons


# --------------------------------------------------
# SHARED ELEMENTS
# --------------------------------------------------

def draw_text(surface, text, font, color, center):
    """Draw text centred on the given point."""
    image = font.render(text, True, color)
    rect = image.get_rect(center=center)
    surface.blit(image, rect)


def draw_button(surface, rect, text, mouse_pos):
    """Draw a button; it gets a lighter colour while the mouse hovers over it."""
    hovered = rect.collidepoint(mouse_pos)

    color = BUTTON_HOVER if hovered else BUTTON

    pygame.draw.rect(surface, (18, 27, 21), rect.move(0, 5), border_radius=12)
    pygame.draw.rect(surface, color, rect, border_radius=12)
    pygame.draw.rect(surface, BUTTON_BORDER, rect, 2, border_radius=12)

    draw_text(surface, text, FONT_BUTTON, WHITE, rect.center)


# --------------------------------------------------
# BACKGROUND: FOREST CLEARING
# --------------------------------------------------

def draw_tree(surface, x, y, size):
    """Draw a simple stylised pine tree made of a few polygons."""
    # Shadow
    pygame.draw.ellipse(
        surface, (25, 37, 27),
        (x - size * 0.48, y + size * 0.72, size * 0.96, size * 0.25)
    )

    # Trunk
    trunk_width = max(8, int(size * 0.18))
    pygame.draw.rect(
        surface, (83, 58, 38),
        (x - trunk_width // 2, y + size * 0.45, trunk_width, size * 0.55)
    )

    # Crown - three layers
    pygame.draw.polygon(
        surface, (28, 58, 39),
        [(x, y - size * 0.65),
         (x - size * 0.52, y + size * 0.15),
         (x + size * 0.52, y + size * 0.15)]
    )
    pygame.draw.polygon(
        surface, (38, 78, 48),
        [(x, y - size * 0.35),
         (x - size * 0.62, y + size * 0.42),
         (x + size * 0.62, y + size * 0.42)]
    )
    pygame.draw.polygon(
        surface, (48, 91, 55),
        [(x, y - size * 0.05),
         (x - size * 0.70, y + size * 0.68),
         (x + size * 0.70, y + size * 0.68)]
    )


def draw_forest(surface):
    """Draw the forest background with a clearing in the middle of the screen."""
    surface.fill((27, 45, 34))

    # Soft patches of light in the forest
    pygame.draw.ellipse(surface, (39, 62, 42), (-120, 40, 420, 260))
    pygame.draw.ellipse(surface, (35, 58, 39), (650, 20, 480, 300))
    pygame.draw.ellipse(surface, (34, 55, 37), (250, 470, 520, 300))

    # Trees along the edges - the centre stays free
    trees = [
        (45, 105, 125), (155, 35, 105), (280, 75, 90),
        (420, 20, 100), (580, 35, 105), (750, 55, 115),
        (930, 80, 135), (1010, 260, 120),
        (30, 330, 135), (75, 570, 130), (220, 675, 120),
        (420, 690, 105), (650, 690, 115), (850, 660, 135),
        (970, 520, 130)
    ]

    for x, y, size in trees:
        draw_tree(surface, x, y, size)

    # Clearing
    pygame.draw.ellipse(surface, (25, 37, 27), (175, 145, 650, 480))
    pygame.draw.ellipse(surface, (105, 119, 75), (185, 130, 630, 470))
    pygame.draw.ellipse(surface, (125, 133, 84), (230, 165, 540, 390))

    # Small tufts of grass
    grass_marks = [
        (280, 250), (350, 195), (690, 230), (740, 390),
        (300, 470), (650, 520), (460, 555), (550, 190),
        (245, 365), (755, 300)
    ]
    for x, y in grass_marks:
        pygame.draw.line(surface, (75, 103, 56), (x, y), (x - 5, y - 10), 3)
        pygame.draw.line(surface, (75, 103, 56), (x, y), (x + 5, y - 12), 3)


def draw_menu_background(surface):
    """Draw the dark start screen background with a faint glow in the centre."""
    surface.fill((5, 8, 7))

    surface_width, surface_height = surface.get_size()
    glow = pygame.Surface((surface_width, surface_height), pygame.SRCALPHA)
    pygame.draw.ellipse(glow, (34, 43, 29, 42), (285, 220, 430, 280))
    pygame.draw.ellipse(glow, (47, 53, 34, 28), (345, 260, 310, 190))
    surface.blit(glow, (0, 0))


def draw_hatch(surface, is_open, y_offset=0):
    """Draw a hatch at ground level; when open it leads into the darkness below."""
    x, y = 410, 315+y_offset
    width, height = 180, 112

    # A small patch of soil around the hatch - no raised frame.
    pygame.draw.ellipse(
        surface, (55, 62, 40),
        (x - 22, y - 10, width + 44, height + 28)
    )
    pygame.draw.ellipse(
        surface, (91, 94, 58),
        (x - 14, y - 6, width + 28, height + 19), 2
    )

    if not is_open:
        # The closed lid lies flush with the ground.
        hatch_rect = pygame.Rect(x, y, width, height)
        pygame.draw.rect(surface, (28, 27, 21), hatch_rect.inflate(8, 8), border_radius=4)
        pygame.draw.rect(surface, (91, 61, 38), hatch_rect, border_radius=3)
        pygame.draw.rect(surface, (145, 105, 65), hatch_rect.inflate(-4, -4), 2, border_radius=2)

        board_colors = [
            (124, 84, 49), (137, 94, 55),
            (116, 77, 45), (132, 89, 51),
        ]
        board_height = height // 4
        for i, board_color in enumerate(board_colors):
            board_y = y + i * board_height
            board = pygame.Rect(x + 5, board_y + 3, width - 10, board_height - 2)
            pygame.draw.rect(surface, board_color, board)
            if i > 0:
                pygame.draw.line(
                    surface, (68, 48, 32),
                    (x + 5, board_y + 2), (x + width - 5, board_y + 2), 2
                )

        # Subtle wood grain.
        for grain_x, grain_y, length in (
            (x + 24, y + 18, 38), (x + 91, y + 43, 52),
            (x + 35, y + 73, 44), (x + 112, y + 96, 35),
        ):
            pygame.draw.line(
                surface, (91, 62, 39),
                (grain_x, grain_y), (grain_x + length, grain_y - 2), 1
            )

        # Flat metal braces and the handle.
        for brace_y in (y + 18, y + height - 18):
            pygame.draw.line(
                surface, (72, 72, 61),
                (x + 12, brace_y + 1), (x + width - 12, brace_y + 1), 5
            )
            pygame.draw.line(
                surface, (151, 151, 128),
                (x + 12, brace_y), (x + width - 12, brace_y), 2
            )
        for bolt_x in (x + 19, x + width - 19):
            for bolt_y in (y + 18, y + height - 18):
                pygame.draw.circle(surface, (53, 49, 38), (bolt_x, bolt_y), 4)
                pygame.draw.circle(surface, (190, 181, 145), (bolt_x, bolt_y), 2)

        pygame.draw.ellipse(surface, (49, 48, 36), (x + 79, y + 45, 22, 18), 3)
        pygame.draw.arc(
            surface, (190, 181, 145),
            (x + 80, y + 44, 20, 17), 3.2, 6.1, 2
        )

    else:
        # The lid is flipped open towards the top of the clearing and lies flat on the grass.
        # It is drawn first so that its lower edge disappears under the rim of the opening.
        lid_points = [
            (x + 9, y + 5),
            (x + 22, y - 91),
            (x + width - 22, y - 91),
            (x + width - 9, y + 5),
        ]
        pygame.draw.polygon(surface, (45, 37, 27), [
            (lid_points[0][0] + 4, lid_points[0][1] + 4),
            (lid_points[1][0] + 4, lid_points[1][1] + 4),
            (lid_points[2][0] + 4, lid_points[2][1] + 4),
            (lid_points[3][0] + 4, lid_points[3][1] + 4),
        ])
        pygame.draw.polygon(surface, (112, 76, 44), lid_points)
        pygame.draw.polygon(surface, (153, 111, 69), lid_points, 3)

        # Split the lid into boards and add subtle grain.
        for offset in (0.25, 0.50, 0.75):
            left_x = int(x + 9 + (13 * offset))
            right_x = int(x + width - 9 - (13 * offset))
            line_y = int(y + 5 - (96 * offset))
            pygame.draw.line(
                surface, (67, 47, 31),
                (left_x, line_y), (right_x, line_y), 2
            )
            pygame.draw.line(
                surface, (151, 108, 65),
                (left_x + 3, line_y - 2), (right_x - 3, line_y - 2), 1
            )

        # Hinges at the edge of the opening.
        for hinge_x in (x + 38, x + width - 38):
            pygame.draw.line(
                surface, (76, 75, 61),
                (hinge_x, y + 1), (hinge_x, y + 13), 5
            )
            pygame.draw.circle(surface, (170, 161, 130), (hinge_x, y + 5), 3)

        # Thin rim of soil and the dark opening leading underground.
        opening_outer = pygame.Rect(x - 2, y - 2, width + 4, height + 4)
        pygame.draw.rect(surface, (67, 48, 31), opening_outer, border_radius=6)
        pygame.draw.rect(surface, (139, 103, 64), opening_outer, 2, border_radius=6)

        opening = pygame.Rect(x + 7, y + 7, width - 14, height - 14)
        pygame.draw.rect(surface, (12, 15, 13), opening, border_radius=4)
        pygame.draw.rect(surface, (5, 7, 6), opening.inflate(-18, -14), border_radius=3)

        # The ladder gradually fades into the darkness.
        pygame.draw.line(surface, (105, 78, 49), (x + 57, y + 22), (x + 62, y + height - 12), 5)
        pygame.draw.line(surface, (105, 78, 49), (x + 123, y + 22), (x + 118, y + height - 12), 5)
        for rung_y, rung_color in (
            (y + 39, (174, 135, 85)),
            (y + 59, (133, 101, 65)),
            (y + 79, (91, 71, 48)),
        ):
            pygame.draw.line(
                surface, rung_color,
                (x + 59, rung_y), (x + 121, rung_y), 4
            )

        # A few blades of grass at the edge of the hatch.
        for gx, gy in ((x - 12, y + 15), (x - 18, y + 84),
                       (x + width + 5, y + height + 5), (x + width + 12, y - 4)):
            pygame.draw.line(surface, (70, 96, 53), (gx, gy), (gx - 4, gy - 8), 2)
            pygame.draw.line(surface, (70, 96, 53), (gx, gy), (gx + 4, gy - 7), 2)


# --------------------------------------------------
# START SCREEN
# --------------------------------------------------

def draw_menu(surface, mouse_pos, start_button, instructions_button, exit_button):
    """Draw the start screen with the closed hatch and the START / EXIT buttons."""
    draw_menu_background(surface)
    draw_hatch(surface, is_open=False, y_offset=-80)

    # Subtle panel behind the title
    title_panel = pygame.Rect(245, 35, 510, 115)
    pygame.draw.rect(surface, (22, 35, 27), title_panel, border_radius=18)
    pygame.draw.rect(surface, BUTTON_BORDER, title_panel, 2, border_radius=18)

    draw_text(surface, "Labyrinth", FONT_TITLE, WHITE, (500, 88))
    draw_text(
        surface, "Don't lose your way and escape.",
        FONT_SUBTITLE, WHITE, (500, 180)
    )

    draw_button(surface, start_button, "START", mouse_pos)
    draw_button(surface, instructions_button, "HOW TO PLAY", mouse_pos)
    draw_button(surface, exit_button, "EXIT", mouse_pos)

    draw_text(
        surface, "Discover what lies beyond the trial...",
        FONT_SMALL, WHITE, (500, 635)
    )

# --------------------------------------------------
# INSTRUCTIONS SCREEN
# --------------------------------------------------

def draw_instructions(surface, mouse_pos, back_button):
    """Draw the instructions screen using the same dark visual theme as the menu."""
    draw_menu_background(surface)
    draw_hatch(surface, is_open=False)

    # Use a large panel to keep all instructions readable and within the screen.
    panel = pygame.Rect(145, 105, 710, 510)
    pygame.draw.rect(surface, (22, 35, 27), panel, border_radius=18)
    pygame.draw.rect(surface, BUTTON_BORDER, panel, 2, border_radius=18)

    draw_text(surface, "HOW TO PLAY", FONT_TITLE, WHITE, (500, 155))
    pygame.draw.line(surface, BUTTON_BORDER, (220, 195), (780, 195), 2)

    # Movement instructions.
    draw_text(surface, "MOVE THROUGH THE MAZE", FONT_BUTTON, BUTTON_BORDER, (500, 235))
    draw_text(surface, "Use the arrow keys or WASD to move.", FONT_SMALL, WHITE, (500, 270))

    # Explain what each collectible does.
    draw_text(surface, "COLLECTIBLE ITEMS", FONT_BUTTON, BUTTON_BORDER, (500, 330))
    draw_text(surface, "Collect items along your route.", FONT_SMALL, WHITE, (500, 365))
    draw_text(surface, "TORCHES - Expand your vision.", FONT_SMALL, WHITE, (500, 400))
    draw_text(surface, "COINS - Measure your success.", FONT_SMALL, WHITE, (500, 430))

    # Explain the objective.
    draw_text(surface, "FIND THE EXIT", FONT_BUTTON, BUTTON_BORDER, (500, 485))
    draw_text(
        surface, "Find the hidden hatch and escape the labyrinth.",
        FONT_SMALL, WHITE, (500, 520)
    )

    draw_button(surface, back_button, "BACK TO MENU", mouse_pos)


# --------------------------------------------------
# VICTORY SCREEN
# --------------------------------------------------

def draw_victory(surface, mouse_pos, play_button, exit_button, coins_collected, torches_collected, last_level=True):
    """Draw the screen shown after reaching an exit.

    After the last level the texts congratulate the player and offer a new
    game; otherwise they lead on to the next level.
    """
    if last_level:
        title = "YOU ESCAPED!"
        subtitle = "Beyond the labyrinth, forest awaits."
        button_text = "PLAY AGAIN"
    else:
        title = "WELL DONE!"
        subtitle = "A deeper labyrinth is waiting for you."
        button_text = "NEXT LEVEL"

    draw_forest(surface)
    draw_hatch(surface, is_open=True)

    # Panel with the message
    panel = pygame.Rect(245, 35, 510, 145)
    pygame.draw.rect(surface, (22, 35, 27), panel, border_radius=18)
    pygame.draw.rect(surface, BUTTON_BORDER, panel, 2, border_radius=18)

    draw_text(surface, title, FONT_TITLE, WHITE, (500, 91))
    draw_text(
        surface, subtitle,
        FONT_SUBTITLE, WHITE, (500, 145)
    )

    # Collected items
    coin_box = pygame.Rect(270, 220, 210, 75)
    torch_box = pygame.Rect(520, 220, 210, 75)

    pygame.draw.rect(surface, DARK, coin_box, border_radius=10)
    pygame.draw.rect(surface, DARK, torch_box, border_radius=10)
    pygame.draw.rect(surface, BUTTON_BORDER, coin_box, 2, border_radius=10)
    pygame.draw.rect(surface, BUTTON_BORDER, torch_box, 2, border_radius=10)

    draw_text(
        surface, "COINS", FONT_SMALL, WHITE,
        (coin_box.centerx, coin_box.centery - 13)
    )
    draw_text(
        surface, str(coins_collected), FONT_BUTTON, WHITE,
        (coin_box.centerx, coin_box.centery + 17)
    )

    draw_text(
        surface, "TORCHES", FONT_SMALL, WHITE,
        (torch_box.centerx, torch_box.centery - 13)
    )
    draw_text(
        surface, str(torches_collected), FONT_BUTTON, WHITE,
        (torch_box.centerx, torch_box.centery + 17)
    )

    draw_button(surface, play_button, button_text, mouse_pos)
    draw_button(surface, exit_button, "EXIT", mouse_pos)

    draw_text(
        surface, "The forest will remember your triumph.",
        FONT_SMALL, WHITE, (500, 635)
    )


# --------------------------------------------------
# TEMPORARY SCREEN - FOR TESTING (currently unused)
# --------------------------------------------------

def draw_playing_placeholder(surface):
    """Stand-in for the maze from before it was integrated."""
    draw_forest(surface)
    draw_text(surface, "MAZE GAME GOES HERE", FONT_TITLE, WHITE, (500, 280))
    draw_text(
        surface, "Press SPACE to simulate reaching the exit",
        FONT_SUBTITLE, WHITE, (500, 350)
    )
    draw_text(
        surface, "This is only a temporary test screen.",
        FONT_SMALL, WHITE, (500, 400)
    )

