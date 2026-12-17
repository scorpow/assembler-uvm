"""Тесты интерпретатора."""

import pytest

from assembler import assemble, read_source, translate
from commands import decode, encode
from interpreter import Machine, divide, parse_range, write_dump


def run_program(program):
    machine = Machine(assemble(translate(program)))
    machine.run()
    return machine


@pytest.mark.parametrize("fields, size", [
    ({"A": 0, "B": 34, "C": 2 ** 32 - 1}, 8),
    ({"A": 14, "B": 2 ** 26 - 1, "C": 572}, 7),
    ({"A": 1, "B": 4095, "C": 3, "D": 2 ** 26 - 1}, 9),
    ({"A": 12, "B": 394, "C": 924, "D": 357}, 11),
])
def test_decode(fields, size):
    assert decode(encode(fields), 0) == (fields, size)


def test_const_and_read():
    machine = run_program([
        {"command": "const", "to": 34, "value": 212},
        {"command": "read", "to": 11, "from": 34},
    ])

    assert machine.memory[34] == 212
    assert machine.memory[11] == 212


def test_write():
    machine = run_program([
        {"command": "const", "to": 3, "value": 87},
        {"command": "const", "to": 863, "value": 1000},
        {"command": "write", "from": 3, "pointer": 863, "offset": 569},
    ])

    assert machine.memory[1569] == 87


def test_copy_array():
    machine = run_program(read_source("programs/copy_array.json"))

    assert machine.memory[100:105] == [5, 12, 87, 400, 2047]
    assert machine.memory[110:115] == [5, 12, 87, 400, 2047]


@pytest.mark.parametrize("left, right, expected", [
    (100, 5, 20),
    (100, 7, 14),
    (5, 10, 0),
    (0, 3, 0),
    (4294967295, 2, 2147483647),
])
def test_divide(left, right, expected):
    assert divide(left, right) == expected


def test_division_program():
    machine = run_program(read_source("programs/division.json"))

    assert machine.memory[10:14] == [20, 14, 0, 2147483647]


def test_division_by_zero():
    program = read_source("programs/errors/division_by_zero.json")

    with pytest.raises(ValueError, match="деление на ноль"):
        run_program(program)


@pytest.mark.parametrize("command", [
    {"command": "const", "to": 65536, "value": 1},
    {"command": "read", "to": 1, "from": 65536},
])
def test_wrong_address(command):
    with pytest.raises(ValueError, match="за границей памяти"):
        run_program([command])


def test_unknown_opcode():
    with pytest.raises(ValueError, match="неизвестный код"):
        Machine(b"\x05").run()


def test_incomplete_command():
    with pytest.raises(ValueError, match="неполную команду"):
        Machine(b"\x20\x02").run()


def test_parse_range():
    assert parse_range("300-308") == (300, 308)
    assert parse_range("0-65535") == (0, 65535)


@pytest.mark.parametrize("text", ["", "5", "a-b", "8-5", "0-65536", "-1-5"])
def test_wrong_range(text):
    with pytest.raises(ValueError):
        parse_range(text)


def test_dump(tmp_path):
    path = tmp_path / "build" / "dump.csv"
    write_dump(path, [0, 7, 8, 9], 1, 2)

    assert path.read_text() == "address,value\n1,7\n2,8\n"
