"""Collectable items (coins and torches)."""

from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

import pygame

from .object import Object
from .object_enum import Object_name


# Image file (inside objects/img/) for every item type
_ITEM_IMAGE_FILES = {
    Object_name.ITEM_COIN: "coin_1.png",
    Object_name.ITEM_TORCH: "new_torch.png",
}


@lru_cache
def load_item_image(name: Object_name) -> pygame.Surface:
    """Load the unscaled image of an item type.

    The result is cached, so every image file is read from disk only once.
    """
    try:
        image_file = _ITEM_IMAGE_FILES[name]
    except KeyError as exc:
        raise ValueError(f"No image configured for item {name!r}") from exc

    image_path = Path(__file__).parent / "img" / image_file
    return pygame.image.load(str(image_path))


@dataclass
class Item(Object):
    """An item lying on the map that the player can pick up.

    Once collected it is no longer drawn on the map; the player keeps a
    reference to it in the inventory.
    """

    name: Object_name
    mutable: bool = field(default=True, init=False)
    interactive: bool = field(default=True, init=False)

    pos_x: int
    pos_y: int
    size_x: int
    size_y: int
    image: pygame.Surface = field(init=False, repr=False)

    collected: bool = field(default=False, init=False)

    def __post_init__(self) -> None:
        # Scale the shared source image to the tile size of the current level
        source_image = load_item_image(self.name)
        self.image = pygame.transform.scale(source_image, (self.size_x, self.size_y))

    def draw_item(self, screen: pygame.Surface) -> None:
        """Draw the item on the map unless it has already been collected."""
        if not self.collected:
            screen.blit(self.image, (self.pos_x, self.pos_y))

__all__ = ["Item", "load_item_image"]