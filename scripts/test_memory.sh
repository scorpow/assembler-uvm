#!/bin/bash

echo 'TEST 1 - копирование массива'
python3 src/assembler.py programs/copy_array.json build/copy_array.bin
python3 src/interpreter.py build/copy_array.bin build/copy_array.csv 100-114
cat build/copy_array.csv
echo

echo 'TEST 2 - адрес за границей памяти'
python3 src/assembler.py programs/errors/wrong_address.json build/error.bin
python3 src/interpreter.py build/error.bin build/error.csv 0-10
echo

echo 'TEST 3 - неверный диапазон'
python3 src/interpreter.py build/copy_array.bin build/error.csv 100-70000
echo

echo 'TEST 4 - файл не найден'
python3 src/interpreter.py build/no_file.bin build/error.csv 0-10
echo
