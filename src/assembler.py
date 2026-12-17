"""Ассемблер УВМ: переводит программу на JSON в машинный код."""

import argparse
import json
import sys

from commands import COMMANDS


def parse_arguments():
    """Прочитать аргументы командной строки."""
    parser = argparse.ArgumentParser(description="Ассемблер УВМ")

    parser.add_argument("source", help="путь к тексту программы (JSON)")
    parser.add_argument("output", help="путь к двоичному файлу-результату")
    parser.add_argument(
        "--test",
        action="store_true",
        help="режим тестирования"
    )

    return parser.parse_args()


def read_source(path):
    """Прочитать JSON-файл и вернуть список команд."""
    with open(path, "rb") as file:
        try:
            program = json.load(file)
        except ValueError:
            raise ValueError(f"файл не является корректным JSON: {path}")

    if not isinstance(program, list):
        raise ValueError("программа должна быть списком команд")

    return program


def check_names(command, fields):
    """Проверить, что заданы все операнды и нет лишних."""
    expected = {"command"} | {name for _, name, _, _ in fields}

    for name in sorted(expected - set(command)):
        raise ValueError(f"не указан операнд {name}")

    for name in sorted(set(command) - expected):
        raise ValueError(f"лишний операнд {name}")


def check_operand(name, value, bits):
    """Проверить, что операнд помещается в своё поле."""
    if type(value) is not int:
        raise ValueError(f"операнд {name} должен быть целым числом")

    max_value = 2 ** bits - 1

    if not 0 <= value <= max_value:
        raise ValueError(f"операнд {name} должен быть от 0 до {max_value}")


def translate_command(command):
    """Перевести одну команду в словарь с полями A, B, C, D."""
    if not isinstance(command, dict):
        raise ValueError(f"неверная запись команды: {command}")

    name = command.get("command")

    if not isinstance(name, str) or name not in COMMANDS:
        raise ValueError(f"неизвестная команда: {name}")

    fields = COMMANDS[name]["fields"]
    check_names(command, fields)
    result = {"A": COMMANDS[name]["opcode"]}

    for letter, operand, _, bits in fields:
        check_operand(operand, command[operand], bits)
        result[letter] = command[operand]

    return result


def translate(program):
    """Перевести программу в промежуточное представление."""
    result = []

    for number, command in enumerate(program, start=1):
        try:
            result.append(translate_command(command))
        except ValueError as error:
            raise ValueError(f"команда {number}: {error}")

    return result


def format_fields(fields):
    """Записать поля команды так же, как в спецификации УВМ."""
    return ", ".join(f"{name}={value}" for name, value in fields.items())


def main():
    """Запустить ассемблер."""
    args = parse_arguments()

    try:
        program = translate(read_source(args.source))
    except ValueError as error:
        sys.exit(f"Ошибка: {error}")
    except OSError as error:
        sys.exit(f"Ошибка: не удалось открыть файл {error.filename}")

    print("Переведено команд:", len(program))

    if args.test:
        for fields in program:
            print(format_fields(fields))


if __name__ == "__main__":
    main()
