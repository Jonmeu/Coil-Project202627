"""Enumerations shared by all game objects: object names and colours."""

from enum import StrEnum


class Object_name(StrEnum):
    """Identifies the kind of an object on the map."""

    WALL = "Wall"
    ITEM_COIN = "Coin"
    ITEM_TORCH = "Torch"


class Object_color(StrEnum):
    """Named pygame colours used to draw tiles and walls."""

    GRAY = "gray"
    GREEN = "green"
    RED = "red"
    YELLOW = "yellow"
    ORANGE = "orange"
    DARK_GREEN = "darkgreen"
    FLOOR = "wheat"  # walkable floor tile ("-", "c", "t")
    START = "dodgerblue"  # start tile ("S")
    EXIT = "purple"  # exit tile ("E")


__all__ = ["Object_name", "Object_color"]
