from pathlib import Path

def get_raw_text(path: str | Path) -> list[str]:
    return Path(path).read_text(encoding="utf-8").rstrip();

def get_str_lines(path: str | Path) -> list[str]:
    return Path(path).read_text(encoding="utf-8").splitlines()

def get_int_lines(path: str | Path) -> list[int]:
    return [int(x) for x in get_str_lines(path)]

def get_str_grid(path: str | Path) -> list[list[str]]:
    return [list(line) for line in get_str_lines(path)]

def get_int_grid(path: str | Path) -> list[list[int]]:
    return [[int(x) for x in line] for line in get_str_grid(path)]