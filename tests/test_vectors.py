"""Тесты программ для тестовой задачи."""

import pytest

from assembler import assemble, read_source, translate
from interpreter import Machine

VECTOR_SIZE = 9


@pytest.mark.parametrize("name, start, expected", [
    ("task", 300, [90, 40, 23, 15, 10, 6, 4, 2, 1]),
    ("example_1", 30, [10, 9, 8, 7, 6, 5, 4, 3, 2]),
    ("example_2", 1020, [3, 3, 0, 0, 9, 15, 30, 1, 0]),
    ("example_3", 700, [
        4294967295, 2147483647, 1000, 256, 135, 123456, 24, 142857, 65536,
    ]),
])
def test_vector(name, start, expected):
    program = read_source(f"programs/{name}.json")
    machine = Machine(assemble(translate(program)))
    machine.run()

    assert machine.memory[start:start + VECTOR_SIZE] == expected
