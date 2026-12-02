from dataclasses import dataclass, field
from .object import Object
from .object_enum import Object_name, Object_color
import pygame

@dataclass
class Wall(Object):
    name: Object_name = field(default=Object_name.WALL, init=False)
    mutable: bool = field(default=True, init=False)
    interactive: bool = field(default=False, init=False)
    pos_x: int
    pos_y: int
    size_x: int
    size_y: int
    color: Object_color

    def draw_wall(self, screen: pygame.Surface, pos_x, pos_y) -> None:
        rect = pygame.Rect(pos_x, pos_y, self.size_x, self.size_y)
        pygame.draw.rect(surface=screen, color=self.color, rect=rect)
        pygame.draw.rect(surface=screen, color=Object_color.DARK_GREEN, rect=rect, width=2)


__all__ = ["Wall"]