from pathlib import Path
from common.input_reader import get_int_lines

INPUT_FILE = Path(__file__).with_name("input.txt")

lines = get_int_lines(INPUT_FILE)