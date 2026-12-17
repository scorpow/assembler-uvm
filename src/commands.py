"""Описание команд учебной виртуальной машины."""

CONST = 0
WRITE = 1
DIV = 12
READ = 14

# Поле: буква в спецификации, имя в программе, первый бит, число бит
COMMANDS = {
    "const": {
        "opcode": CONST,
        "size": 8,
        "fields": [("B", "to", 4, 26), ("C", "value", 30, 32)],
    },
    "read": {
        "opcode": READ,
        "size": 7,
        "fields": [("B", "to", 4, 26), ("C", "from", 30, 26)],
    },
    "write": {
        "opcode": WRITE,
        "size": 9,
        "fields": [
            ("B", "offset", 4, 12),
            ("C", "from", 16, 26),
            ("D", "pointer", 42, 26),
        ],
    },
    "div": {
        "opcode": DIV,
        "size": 11,
        "fields": [
            ("B", "left", 4, 26),
            ("C", "pointer", 30, 26),
            ("D", "right", 56, 26),
        ],
    },
}


def find_command(opcode):
    """Найти описание команды по значению поля A."""
    for command in COMMANDS.values():
        if command["opcode"] == opcode:
            return command

    raise ValueError(f"неизвестный код команды: {opcode}")


def encode(fields):
    """Перевести поля команды в байты."""
    command = find_command(fields["A"])
    value = fields["A"]

    for letter, _, start, _ in command["fields"]:
        value |= fields[letter] << start

    return value.to_bytes(command["size"], "little")
