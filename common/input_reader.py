from pathlib import Path

def get_str_lines(str_path: str) -> list[str]:   
    return Path(str_path).read_text(encoding="utf-8").splitlines()

def get_int_lines(str_path: str) -> list[int]:   
    return [int(x) for x in get_str_lines(str_path)]

def get_str_grid(str_path: str) -> list[list[str]]:   
    return [list(line) for line in get_str_lines(str_path)]

def get_int_grid(str_path: str) -> list[list[int]]:
    return [[int(x) for x in line] for line in get_str_grid(str_path)]