"""Base class for everything that can be placed on the map."""

from dataclasses import dataclass

from .object_enum import Object_name


@dataclass
class Object:
    """Common attributes of all map objects.

    Attributes:
        name: What kind of object this is (wall, coin, torch, ...).
        mutable: Whether the object can change during the game.
        interactive: Whether the player can interact with it (e.g. pick it up).
    """

    name: Object_name
    mutable: bool
    interactive: bool


__all__ = ["Object"]
