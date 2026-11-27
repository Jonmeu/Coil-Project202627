from enum import Enum, StrEnum

class Object_name(StrEnum):
    WALL = "Wall"
    ITEM_COIN = "Coin"


class Object_color(StrEnum):
    GRAY = "gray"
    GREEN = "green"
    RED = "red"
    YELLOW = "yellow"

__all__ = ["Object_name", "Object_color"]