@echo off
chcp 65001 >nul

echo TEST 1 - тестовая задача
python src/assembler.py programs/task.json build/task.bin
python src/interpreter.py build/task.bin build/task.csv 300-308
type build\task.csv
echo.

echo TEST 2 - деление без остатка
python src/assembler.py programs/example_1.json build/example_1.bin
python src/interpreter.py build/example_1.bin build/example_1.csv 30-38
type build\example_1.csv
echo.

echo TEST 3 - деление с остатком
python src/assembler.py programs/example_2.json build/example_2.bin
python src/interpreter.py build/example_2.bin build/example_2.csv 1020-1028
type build\example_2.csv
echo.

echo TEST 4 - большие числа
python src/assembler.py programs/example_3.json build/example_3.bin
python src/interpreter.py build/example_3.bin build/example_3.csv 700-708
type build\example_3.csv
echo.

pause
