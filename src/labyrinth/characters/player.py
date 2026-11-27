import pygame

class Player(pygame.sprite.Sprite):
    def __init__(self, pos_x: int, pos_y: int, size_x: int, size_y: int, color: tuple) -> None:
        super().__init__()
        self.image = pygame.Surface((size_x, size_y))
        self.image.fill(color)
        self.rect = self.image.get_rect(topleft=(pos_x, pos_y))
        self.inventory = [] # list of item 
       #

    def draw(self, screen: pygame.Surface) -> None:
        screen.blit(self.image, self.rect)

    def collect_item(self, item) -> None:
        # Logic to collect an item and add it to the inventory, 
        # Used after change of player position and collision with item
        self.inventory.append(item)
        item.collected = True  # Mark the item as collected

    def check_collision():
        # Logic to check for collisions with walls or other objects
        pass

    def draw_inventory(self, screen: pygame.Surface, width: int) -> None:
        x = 0
        y = 0
        pygame.draw.rect(screen, (30, 30, 30), (x, y, width*len(self.inventory), width))  # Draw inventory background 
        for i, item in enumerate(self.inventory):
            rect = pygame.Rect(x, y, item.size_x, item.size_y)
            pygame.draw.rect(surface=screen, color=item.image, rect=rect)
            x += width  # Move right for the next item
        pygame.draw.rect(screen, (255, 215, 0), (0, y, width*len(self.inventory), width), 4)  # Draw inventory border
                
        # Logic to draw the player's inventory on the screen

__all__ = ["Player"]