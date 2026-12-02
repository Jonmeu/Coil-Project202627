from dataclasses import dataclass, field
from.object import Object
from .object_enum import Object_name, Object_color
import pygame

@dataclass
class Item(Object):
    # item is killed after being collected by the player
    name: Object_name
    mutable: bool = field(default=True, init=False)
    interactive: bool = field(default=True, init=False)

    pos_x: int
    pos_y: int
    size_x: int
    size_y: int
    image: Object_color

    collected: bool = field(default=False, init=False)
    
    def draw_item(self, screen: pygame.Surface) -> None:
        if not self.collected:
            rect = pygame.Rect(self.pos_x, self.pos_y, self.size_x, self.size_y)
            pygame.draw.rect(surface=screen, color=self.image, rect=rect)

__all__ = ["Item"]