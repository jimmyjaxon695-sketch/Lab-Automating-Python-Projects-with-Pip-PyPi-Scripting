import os
import pytest
from datetime import datetime
from generate_log import generate_log

DATE_STR = datetime.now().strftime("%Y%m%d")
EXPECTED_FILENAME = f"log_{DATE_STR}.txt"

@pytest.fixture(autouse=True)
def cleanup():
    if os.path.exists(EXPECTED_FILENAME):
        os.remove(EXPECTED_FILENAME)
    yield
    if os.path.exists(EXPECTED_FILENAME):
        os.remove(EXPECTED_FILENAME)

def test_creates_file_with_correct_name():
    generate_log(["hello"])
    assert os.path.exists(EXPECTED_FILENAME)

def test_filename_follows_pattern():
    name = generate_log(["entry"])
    assert name == EXPECTED_FILENAME

def test_file_contents_match_input():
    entries = ["first entry", "second entry", "third entry"]
    generate_log(entries)
    with open(EXPECTED_FILENAME) as f:
        lines = [line.rstrip("\n") for line in f.readlines()]
    assert lines == entries

def test_raises_value_error_for_non_list():
    with pytest.raises(ValueError):
        generate_log("not a list")
    with pytest.raises(ValueError):
        generate_log(42)
    with pytest.raises(ValueError):
        generate_log({"key": "value"})

def test_empty_list_creates_valid_empty_file():
    generate_log([])
    assert os.path.exists(EXPECTED_FILENAME)
    with open(EXPECTED_FILENAME) as f:
        contents = f.read()
    assert contents == ""

def test_prints_confirmation_message(capsys):
    generate_log(["test"])
    captured = capsys.readouterr()
    assert EXPECTED_FILENAME in captured.out
