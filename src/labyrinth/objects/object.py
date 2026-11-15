from dataclasses import dataclass
from .object_enum import Object_name

@dataclass
class Object():
    name: Object_name
    mutable: bool
    interactive: bool

__all__ = ["Object"]