"""Тесты ассемблера."""

import pytest

from assembler import (
    assemble,
    format_bytes,
    read_source,
    translate,
    write_binary,
)


def test_spec_fields():
    program = translate(read_source("programs/spec_test.json"))

    assert program == [
        {"A": 0, "B": 34, "C": 212},
        {"A": 14, "B": 11, "C": 572},
        {"A": 1, "B": 569, "C": 3, "D": 863},
        {"A": 12, "B": 394, "C": 924, "D": 357},
    ]


def test_spec_bytes():
    program = translate(read_source("programs/spec_test.json"))

    assert assemble(program) == bytes([
        0x20, 0x02, 0x00, 0x00, 0x35, 0x00, 0x00, 0x00,
        0xBE, 0x00, 0x00, 0x00, 0x8F, 0x00, 0x00,
        0x91, 0x23, 0x03, 0x00, 0x00, 0x7C, 0x0D, 0x00, 0x00,
        0xAC, 0x18, 0x00, 0x00, 0xE7, 0x00, 0x00, 0x65, 0x01, 0x00, 0x00,
    ])


def test_format_bytes():
    assert format_bytes(bytes([0x20, 0x02])) == "0x20, 0x02"


def test_write_binary(tmp_path):
    path = tmp_path / "build" / "program.bin"
    write_binary(path, b"\x20\x02")

    assert path.read_bytes() == b"\x20\x02"


def test_operand_limits():
    max_address = 2 ** 26 - 1
    max_value = 2 ** 32 - 1
    command = {"command": "const", "to": max_address, "value": max_value}

    assert translate([command]) == [{"A": 0, "B": max_address, "C": max_value}]


@pytest.mark.parametrize("command", [
    "const",
    {},
    {"command": "jump"},
    {"command": ["const"]},
    {"command": "const", "to": 1},
    {"command": "const", "to": 1, "value": 2, "offset": 3},
    {"command": "const", "to": 1, "value": -1},
    {"command": "const", "to": 1, "value": 2 ** 32},
    {"command": "const", "to": 2 ** 26, "value": 1},
    {"command": "const", "to": 1, "value": "5"},
    {"command": "const", "to": 1, "value": 5.0},
    {"command": "const", "to": 1, "value": True},
    {"command": "write", "from": 1, "pointer": 2, "offset": 4096},
])
def test_wrong_command(command):
    with pytest.raises(ValueError):
        translate([command])


def test_error_contains_command_number():
    program = read_source("programs/errors/unknown_command.json")

    with pytest.raises(ValueError, match="команда 2"):
        translate(program)


def test_wrong_json():
    with pytest.raises(ValueError):
        read_source("programs/errors/bad_json.json")


def test_program_is_not_list(tmp_path):
    path = tmp_path / "program.json"
    path.write_text("{}", encoding="utf-8")

    with pytest.raises(ValueError):
        read_source(path)
