"""Описание команд учебной виртуальной машины."""

CONST = 0
WRITE = 1
DIV = 12
READ = 14

# Поле: буква в спецификации, имя в программе, первый бит, число бит
COMMANDS = {
    "const": {
        "opcode": CONST,
        "fields": [("B", "to", 4, 26), ("C", "value", 30, 32)],
    },
    "read": {
        "opcode": READ,
        "fields": [("B", "to", 4, 26), ("C", "from", 30, 26)],
    },
    "write": {
        "opcode": WRITE,
        "fields": [
            ("B", "offset", 4, 12),
            ("C", "from", 16, 26),
            ("D", "pointer", 42, 26),
        ],
    },
    "div": {
        "opcode": DIV,
        "fields": [
            ("B", "left", 4, 26),
            ("C", "pointer", 30, 26),
            ("D", "right", 56, 26),
        ],
    },
}
