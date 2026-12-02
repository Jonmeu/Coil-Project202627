from enum import Enum, StrEnum

class Object_name(StrEnum):
    WALL = "Wall"
    ITEM_COIN = "Coin"
    ITEM_TORCH = "Torch"


class Object_color(StrEnum):
    GRAY = "gray"
    GREEN = "green"
    RED = "red"
    YELLOW = "yellow"
    ORANGE = "orange"
    DARK_GREEN = "darkgreen"
    FLOOR = "wheat"
    START = "dodgerblue"
    EXIT = "purple"

__all__ = ["Object_name", "Object_color"]
