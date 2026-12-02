from enum import Enum, StrEnum

class Object_name(StrEnum):
    WALL = "Wall"

class Object_color(StrEnum):
    GRAY = "gray"
    GREEN = "green"
    DARK_GREEN = "darkgreen"
    FLOOR = "wheat"
    START = "dodgerblue"
    EXIT = "red"

__all__ = ["Object_name", "Object_color"]