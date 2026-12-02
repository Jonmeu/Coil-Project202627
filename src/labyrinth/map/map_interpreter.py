from pathlib import Path

def draw_lvl(lvl_file: str):
    p = Path(__file__).parent
    file = open(p / lvl_file)
    lvl_content: str = file.read()
    lvl: list = lvl_content.split()
    return lvl

def find_tile(lvl: list, symbol: str):
    for row_number, row in enumerate(lvl):
        for column_number, tile in enumerate(row):
            if tile == symbol:
                return row_number, column_number
    return None

# print(draw_lvl(p / "lvl1" / "map1.txt"))

__all__ = ["draw_lvl", "find_tile"]