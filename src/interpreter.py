"""Интерпретатор УВМ: выполняет программу и сохраняет дамп памяти."""

import argparse
import csv
import sys
from pathlib import Path

from commands import CONST, DIV, READ, WRITE, decode

MEMORY_SIZE = 65536


def divide(left, right):
    """Разделить нацело, остаток отбросить."""
    if not right:
        raise ValueError("деление на ноль")

    return left // right


class Machine:
    """Учебная виртуальная машина."""

    def __init__(self, code):
        """Загрузить машинный код в память команд."""
        self.code = code
        self.memory = [0] * MEMORY_SIZE

    def load(self, address):
        """Прочитать значение из памяти данных."""
        if address >= MEMORY_SIZE:
            raise ValueError(f"адрес за границей памяти: {address}")

        return self.memory[address]

    def store(self, address, value):
        """Записать значение в память данных."""
        if address >= MEMORY_SIZE:
            raise ValueError(f"адрес за границей памяти: {address}")

        self.memory[address] = value

    def execute(self, fields):
        """Выполнить одну команду."""
        opcode = fields["A"]

        if opcode == CONST:
            self.store(fields["B"], fields["C"])
        elif opcode == READ:
            self.store(fields["B"], self.load(fields["C"]))
        elif opcode == WRITE:
            address = self.load(fields["D"]) + fields["B"]
            self.store(address, self.load(fields["C"]))
        elif opcode == DIV:
            result = divide(self.load(fields["B"]), self.load(fields["D"]))
            self.store(self.load(fields["C"]), result)

    def run(self):
        """Выполнить все команды программы."""
        address = 0

        while address < len(self.code):
            try:
                fields, size = decode(self.code, address)
                self.execute(fields)
            except ValueError as error:
                raise ValueError(f"адрес команды {address}: {error}")

            address += size


def parse_arguments():
    """Прочитать аргументы командной строки."""
    parser = argparse.ArgumentParser(description="Интерпретатор УВМ")

    parser.add_argument("binary", help="путь к двоичному файлу")
    parser.add_argument("dump", help="путь к файлу дампа (CSV)")
    parser.add_argument("range", help="диапазон адресов, например 300-308")

    return parser.parse_args()


def parse_range(text):
    """Получить начальный и конечный адреса дампа."""
    start, _, end = text.partition("-")

    if not start.isdecimal() or not end.isdecimal():
        raise ValueError("диапазон должен иметь вид 300-308")

    start, end = int(start), int(end)

    if not start <= end < MEMORY_SIZE:
        raise ValueError(
            f"адреса должны идти по возрастанию от 0 до {MEMORY_SIZE - 1}"
        )

    return start, end


def write_dump(path, memory, start, end):
    """Сохранить ячейки памяти от start до end в формате CSV."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["address", "value"])

        for address in range(start, end + 1):
            writer.writerow([address, memory[address]])


def main():
    """Запустить интерпретатор."""
    args = parse_arguments()

    try:
        start, end = parse_range(args.range)
        machine = Machine(Path(args.binary).read_bytes())
        machine.run()
        write_dump(args.dump, machine.memory, start, end)
    except ValueError as error:
        sys.exit(f"Ошибка: {error}")
    except OSError as error:
        sys.exit(f"Ошибка: не удалось открыть файл {error.filename}")

    print("Дамп памяти сохранён в файл", args.dump)


if __name__ == "__main__":
    main()
