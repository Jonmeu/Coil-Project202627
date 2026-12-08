"""Level list in playing order.

Each entry has:
    file:       path of the map file, relative to the ``map`` package.
    view_range: how many tiles the player can see in the dark
                (each collected torch adds one more tile).
"""

LEVELS = [
    {"file": "lvl1/map1.txt", "view_range": 6},
    {"file": "lvl2/map2.txt", "view_range": 4},
    {"file": "lvl3/map3.txt", "view_range": 3},
]

__all__ = ["LEVELS"]
