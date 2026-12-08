"""Info sidebar shown on the right side of the screen while playing.

It shows the current level and the coins and torches the player has
collected. All data comes in through a SidebarInfo, so this module does
not need to know about the game loop.
"""

from dataclasses import dataclass
from functools import lru_cache

import pygame

from labyrinth.objects.item import load_item_image
from labyrinth.objects.object_enum import Object_name
from labyrinth.screens.ui import BUTTON_BORDER, WHITE

# Width of the sidebar in pixels; the map is scaled to fit next to it
SIDEBAR_WIDTH = 280

# Colours (matching the palette of the menu screens in ui.py)
BACKGROUND = (16, 24, 19)
PANEL = (24, 35, 29)
PANEL_BORDER = (58, 72, 52)
GOLD = BUTTON_BORDER
TEXT = WHITE
TEXT_DIM = (150, 156, 136)
BAR_BACKGROUND = (40, 52, 42)
COIN_COLOR = (230, 190, 70)
TORCH_COLOR = (235, 130, 50)

PADDING = 14
SECTION_GAP = 12
ICON_SIZE = 40


@dataclass
class SidebarInfo:
    """Everything the sidebar displays in one frame."""

    level_number: int  # 0-based index into LEVELS
    level_count: int
    coins_collected: int  # on the current level
    coins_total: int  # coins placed on the current level
    torches_collected: int  # on the current level
    torches_total: int  # torches placed on the current level
    run_coins: int  # coins collected over all levels of this run


def init_sidebar() -> None:
    """Create the fonts. Must be called after pygame.init()."""
    global FONT_TITLE, FONT_HEADER, FONT_VALUE, FONT_SMALL
    FONT_TITLE = pygame.font.SysFont("georgia", 26, bold=True)
    FONT_HEADER = pygame.font.SysFont("georgia", 13, bold=True)
    FONT_VALUE = pygame.font.SysFont("georgia", 26, bold=True)
    FONT_SMALL = pygame.font.SysFont("georgia", 14)


@lru_cache
def _icon(name: Object_name, size: int) -> pygame.Surface:
    """Item image scaled to ``size``; cached so it is scaled only once."""
    return pygame.transform.smoothscale(load_item_image(name), (size, size))


def _blit_text(surface, text, font, color, pos, anchor="topleft") -> None:
    """Draw text with the given anchor point (e.g. "topleft", "midright")."""
    image = font.render(text, True, color)
    surface.blit(image, image.get_rect(**{anchor: pos}))


def _panel(surface, x: int, y: int, width: int, height: int, title: str) -> int:
    """Draw a panel with a header and return the y where its content starts."""
    rect = pygame.Rect(x, y, width, height)
    pygame.draw.rect(surface, PANEL, rect, border_radius=10)
    pygame.draw.rect(surface, PANEL_BORDER, rect, 1, border_radius=10)
    _blit_text(surface, title, FONT_HEADER, GOLD, (x + 12, y + 10))
    return y + 34


def _draw_bar(surface, rect: pygame.Rect, fraction: float, color) -> None:
    """Draw a horizontal progress bar filled to ``fraction`` (0..1)."""
    radius = rect.height // 2
    pygame.draw.rect(surface, BAR_BACKGROUND, rect, border_radius=radius)
    if fraction > 0:
        filled = rect.copy()
        filled.width = max(rect.height, round(rect.width * min(fraction, 1.0)))
        pygame.draw.rect(surface, color, filled, border_radius=radius)


def _item_panel(surface, x, y, width, title, name, collected, total, color, note) -> int:
    """Panel for one item type: icon, "collected / total", progress bar and a note.

    Returns the height of the panel.
    """
    height = 124
    top = _panel(surface, x, y, width, height, title)
    surface.blit(_icon(name, ICON_SIZE), (x + 12, top))
    _blit_text(surface, f"{collected} / {total}", FONT_VALUE, TEXT,
               (x + 12 + ICON_SIZE + 12, top + ICON_SIZE // 2), "midleft")
    fraction = collected / total if total else 0
    _draw_bar(surface, pygame.Rect(x + 12, top + ICON_SIZE + 10, width - 24, 8), fraction, color)
    _blit_text(surface, note, FONT_SMALL, TEXT_DIM, (x + 12, top + ICON_SIZE + 24))
    return height


def draw_sidebar(screen: pygame.Surface, rect: pygame.Rect, info: SidebarInfo) -> None:
    """Draw the complete sidebar into ``rect`` of ``screen``."""
    pygame.draw.rect(screen, BACKGROUND, rect)
    pygame.draw.line(screen, GOLD, rect.topleft, rect.bottomleft, 2)

    x = rect.x + PADDING
    width = rect.width - 2 * PADDING
    y = rect.y + PADDING

    _blit_text(screen, "Labyrinth", FONT_TITLE, TEXT, (x, y))
    y += 46

    # ---- Current level with one dot per level ----
    top = _panel(screen, x, y, width, 80, "LEVEL")
    _blit_text(screen, f"{info.level_number + 1} / {info.level_count}", FONT_VALUE, TEXT, (x + 12, top - 2))
    for i in range(info.level_count):
        center = (x + width - 20 - (info.level_count - 1 - i) * 20, top + 14)
        if i < info.level_number:  # finished
            pygame.draw.circle(screen, GOLD, center, 7)
        elif i == info.level_number:  # current
            pygame.draw.circle(screen, TEXT, center, 7)
        else:  # still to come
            pygame.draw.circle(screen, PANEL_BORDER, center, 7, 2)
    y += 80 + SECTION_GAP

    # ---- Coins ----
    y += _item_panel(screen, x, y, width, "COINS", Object_name.ITEM_COIN,
                     info.coins_collected, info.coins_total, COIN_COLOR,
                     f"All levels: {info.run_coins}") + SECTION_GAP

    # ---- Torches ----
    _item_panel(screen, x, y, width, "TORCHES", Object_name.ITEM_TORCH,
                info.torches_collected, info.torches_total, TORCH_COLOR,
                "+1 view range per torch")


__all__ = ["SIDEBAR_WIDTH", "SidebarInfo", "init_sidebar", "draw_sidebar"]
