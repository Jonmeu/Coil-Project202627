from pathlib import Path

def draw_lvl(lvl_file: str):
    p = Path(__file__).parent
    file = open(p / lvl_file)
    lvl_content: str = file.read()
    lvl: list = lvl_content.split()
    return lvl

# print(draw_lvl(p / "lvl1" / "map1.txt"))

__all__ = ["draw_lvl"]