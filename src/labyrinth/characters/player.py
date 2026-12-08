"""The player character: sprite, movement, collision and inventory."""

from pathlib import Path

import pygame
from ..objects.object_enum import Object_name


# Sprite file (inside characters/img/) for every viewing direction
_PLAYER_IMAGE_FILES = {
    "up": "player_up.png",
    "down": "player_down.png",
    "left": "player_left.png",
    "right": "player_right.png",
}


class Player(pygame.sprite.Sprite):
    """The character controlled with the arrow keys.

    Pixel positions on screen are offset by one tile from the map indices,
    because the map is drawn with a one tile margin at the top and left:
    map tile (row, column) is drawn at ((column + 1) * TILE, (row + 1) * TILE).
    """

    def __init__(self, pos_x: int, pos_y: int) -> None:
        super().__init__()
        image_directory = Path(__file__).parent / "img"
        # Unscaled sprites; they are scaled to the tile size in new_position()
        self.original_images = {
            direction: pygame.image.load(str(image_directory / image_file))
            for direction, image_file in _PLAYER_IMAGE_FILES.items()
        }
        self.direction = "down"
        self.direction_images = self.original_images.copy()
        self.image = self.direction_images[self.direction]
        self.rect = self.image.get_rect(topleft=(pos_x, pos_y))

        # Totals over the whole run (all levels played since the last restart)
        self.available_coins = 0
        self.available_torches = 0
        self.collected_coins = 0
        self.collected_torches = 0

        # Items collected on the current level; cleared when a level starts
        self.inventory = []

    def torches_collected_on_current_level(self) -> int:
        """Number of torches picked up on this level (each one extends the view range)."""
        return sum(
            1 for item in self.inventory
            if item.name == Object_name.ITEM_TORCH
        )

    def draw(self, screen: pygame.Surface) -> None:
        screen.blit(self.image, self.rect)

    def new_position(self, pos_x: int, pos_y: int, size: int) -> None:
        """Place the player at a pixel position and rescale the sprites to ``size``.

        Called when a level is loaded, because every level has its own tile size.
        """
        self.direction_images = {
            direction: pygame.transform.scale(image, (size, size))
            for direction, image in self.original_images.items()
        }
        self.image = self.direction_images[self.direction]
        self.rect = self.image.get_rect(topleft=(pos_x, pos_y))

    def check_collision(self, new_rect: pygame.Rect, lvl: list[str], TILE: int) -> bool:
        """Return True if ``new_rect`` would leave the map or overlap a wall."""

        # Coordinates of the player's four corners
        corners = [
            (new_rect.left, new_rect.top),                # Top-left
            (new_rect.right - 1, new_rect.top),           # Top-right
            (new_rect.left, new_rect.bottom - 1),         # Bottom-left
            (new_rect.right - 1, new_rect.bottom - 1)     # Bottom-right
        ]

        for x, y in corners:

            # Convert pixel coordinates to screen tile indices
            column = x // TILE
            row = y // TILE

            # Check map boundaries
            if row < 0 or row >= len(lvl):
                return True

            if column < 0 or column >= len(lvl[row]):
                return True

            # Check if the corner overlaps a hedge
            # (-1 because of the one tile margin around the map)
            if lvl[row-1][column-1] == "#":
                return True

        return False

    def move(self, dx: int, dy: int, lvl: list[str], TILE: int) -> None:
        """Turn the player towards (dx, dy) and move there if the way is free."""
        if dy < 0:
            self.direction = "up"
        elif dy > 0:
            self.direction = "down"
        elif dx < 0:
            self.direction = "left"
        elif dx > 0:
            self.direction = "right"

        self.image = self.direction_images[self.direction]

        # Calculate the player's next position
        new_rect = self.rect.copy()

        new_rect.x += dx
        new_rect.y += dy

        # Only move if the new position does not collide with a wall
        if not self.check_collision(new_rect, lvl, TILE):
            self.rect = new_rect



    def collect_item(self, item) -> None:
        """Put an item into the inventory and update the run totals."""
        self.inventory.append(item)
        if item.name == Object_name.ITEM_COIN:
            self.collected_coins += 1
        elif item.name == Object_name.ITEM_TORCH:
            self.collected_torches += 1

    def draw_inventory(self, screen: pygame.Surface, x: int, y: int, TILE: int) -> None:
        """Draw the collected items as a grid at (x, y): coins first, torches below."""

        # Separate inventory items into groups
        coins = [
            item for item in self.inventory
            if item.name == Object_name.ITEM_COIN
        ]

        torches = [
            item for item in self.inventory
            if item.name == Object_name.ITEM_TORCH
        ]

        # Set the size of a single inventory slot
        cell_size = TILE

        # Maximum number of items per row
        max_columns = 5

        # Calculate the required number of rows
        coin_rows = max(1, (len(coins) + max_columns - 1) // max_columns)
        torch_rows = max(1, (len(torches) + max_columns - 1) // max_columns)

        # Calculate inventory dimensions
        inventory_width = cell_size * max_columns
        inventory_height = cell_size * (coin_rows + torch_rows)

        # Draw the inventory background
        pygame.draw.rect(
            screen,
            (30, 30, 30),
            (x, y, inventory_width, inventory_height)
        )

        # Draw coins
        for i, item in enumerate(coins):

            column = i % max_columns
            row = i // max_columns

            pos_x = x + column * cell_size
            pos_y = y + row * cell_size

            screen.blit(item.image, (pos_x, pos_y))

        # Draw torches
        for i, item in enumerate(torches):

            column = i % max_columns
            row = i // max_columns

            pos_x = x + column * cell_size
            pos_y = y + (coin_rows + row) * cell_size

            screen.blit(item.image, (pos_x, pos_y))

        # Draw the inventory border
        pygame.draw.rect(
            screen,
            (255, 215, 0),
            (x, y, inventory_width, inventory_height),
            4
        )

__all__ = ["Player"]