@echo off
chcp 65001 >nul

echo TEST 1 - команда div
python src/assembler.py programs/division.json build/division.bin
python src/interpreter.py build/division.bin build/division.csv 10-13
type build\division.csv
echo.

echo TEST 2 - деление на ноль
python src/assembler.py programs/errors/division_by_zero.json build/error.bin
python src/interpreter.py build/error.bin build/error.csv 0-10
echo.

pause
