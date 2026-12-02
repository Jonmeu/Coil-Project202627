import pygame
from ..objects.object_enum import Object_name

class Player(pygame.sprite.Sprite):
    def __init__(self, pos_x: int, pos_y: int, size_x: int, size_y: int, color: tuple) -> None:
        super().__init__()
        self.image = pygame.Surface((size_x-6, size_y-6))
        self.image.fill(color)
        self.rect = self.image.get_rect(topleft=(pos_x, pos_y))
        self.inventory = [] # list of item 

    def draw(self, screen: pygame.Surface) -> None:
        screen.blit(self.image, self.rect)

    def check_collision(self, new_rect: pygame.Rect, lvl: list[str], TILE: int) -> bool:

        # Coordinates of the player's four corners
        corners = [
            (new_rect.left, new_rect.top),                # Top-left
            (new_rect.right - 1, new_rect.top),           # Top-right
            (new_rect.left, new_rect.bottom - 1),         # Bottom-left
            (new_rect.right - 1, new_rect.bottom - 1)     # Bottom-right
        ]

        for x, y in corners:

             # Convert pixel coordinates to map indices
            column = x // TILE
            row = y // TILE

            # Check map boundaries
            if row < 0 or row >= len(lvl):
                return True

            if column < 0 or column >= len(lvl[row]):
                return True

            # Check if the corner overlaps a hedge
            if lvl[row-1][column-1] == "#":
                return True

        return False

    def move(self, dx: int, dy: int, lvl: list[str], TILE: int) -> None:

        # Calculate the player's next position
        new_rect = self.rect.copy()

        new_rect.x += dx
        new_rect.y += dy

        # Check for collisions
        if not self.check_collision(new_rect, lvl, TILE):
            self.rect = new_rect



    def collect_item(self, item) -> None:
        self.inventory.append(item)

    def draw_inventory(self, screen: pygame.Surface, x: int, y: int, TILE: int) -> None:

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

            rect = pygame.Rect(
                pos_x,
                pos_y,
                item.size_x,
                item.size_y
            )

            pygame.draw.rect(screen, item.image, rect)

        # Draw torches
        for i, item in enumerate(torches):

            column = i % max_columns
            row = i // max_columns

            pos_x = x + column * cell_size
            pos_y = y + (coin_rows + row) * cell_size

            rect = pygame.Rect(
                pos_x,
                pos_y,
                item.size_x,
                item.size_y
            )

            pygame.draw.rect(screen, item.image, rect)

        # Draw the inventory border
        pygame.draw.rect(
            screen,
            (255, 215, 0),
            (x, y, inventory_width, inventory_height),
            4
        )

__all__ = ["Player"]