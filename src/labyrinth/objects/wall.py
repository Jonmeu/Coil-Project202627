"""Wall (hedge) tiles of the labyrinth."""

from dataclasses import dataclass, field

import pygame

from .object import Object
from .object_enum import Object_color, Object_name


@dataclass
class Wall(Object):
    """A solid hedge tile that blocks the player.

    A single Wall instance is reused to draw every "#" tile of the level,
    so the position is passed to draw_wall() instead of being stored.
    """

    name: Object_name = field(default=Object_name.WALL, init=False)
    mutable: bool = field(default=True, init=False)
    interactive: bool = field(default=False, init=False)
    pos_x: int
    pos_y: int
    size_x: int
    size_y: int
    color: Object_color

    def draw_wall(self, screen: pygame.Surface, pos_x, pos_y) -> None:
        """Draw the wall at the given pixel position with a dark green outline."""
        rect = pygame.Rect(pos_x, pos_y, self.size_x, self.size_y)
        pygame.draw.rect(surface=screen, color=self.color, rect=rect)
        pygame.draw.rect(surface=screen, color=Object_color.DARK_GREEN, rect=rect, width=2)


__all__ = ["Wall"]
