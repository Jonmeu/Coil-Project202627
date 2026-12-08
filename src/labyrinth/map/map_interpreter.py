"""Loading of the text based level maps.

A map file is a grid of characters, one row per line:

    #   wall (hedge)
    -   floor
    S   start tile of the player
    E   exit tile (reaching it finishes the level)
    c   coin lying on a floor tile
    t   torch lying on a floor tile
"""

from pathlib import Path


def draw_lvl(lvl_file: str):
    """Read a map file and return it as a list of rows (strings).

    Despite its name this function does not draw anything; it only loads
    the map. ``lvl_file`` is relative to this package's directory.
    """
    p = Path(__file__).parent
    file = open(p / lvl_file)
    lvl_content: str = file.read()
    # split() drops the line breaks and any trailing whitespace
    lvl: list = lvl_content.split()
    return lvl


def find_tile(lvl: list, symbol: str):
    """Return (row, column) of the first tile matching ``symbol``, or None."""
    for row_number, row in enumerate(lvl):
        for column_number, tile in enumerate(row):
            if tile == symbol:
                return row_number, column_number
    return None


__all__ = ["draw_lvl", "find_tile"]
