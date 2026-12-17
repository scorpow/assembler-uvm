@echo off
chcp 65001 >nul

echo TEST 1 - копирование массива
python src/assembler.py programs/copy_array.json build/copy_array.bin
python src/interpreter.py build/copy_array.bin build/copy_array.csv 100-114
type build\copy_array.csv
echo.

echo TEST 2 - адрес за границей памяти
python src/assembler.py programs/errors/wrong_address.json build/error.bin
python src/interpreter.py build/error.bin build/error.csv 0-10
echo.

echo TEST 3 - неверный диапазон
python src/interpreter.py build/copy_array.bin build/error.csv 100-70000
echo.

echo TEST 4 - файл не найден
python src/interpreter.py build/no_file.bin build/error.csv 0-10
echo.

pause
