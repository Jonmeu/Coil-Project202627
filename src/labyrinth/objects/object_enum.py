from enum import Enum, StrEnum

class Object_name(StrEnum):
    WALL = "Wall"

class Object_color(StrEnum):
    GRAY = "gray"
    GREEN = "green"

__all__ = ["Object_name", "Object_color"]