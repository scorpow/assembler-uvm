#!/bin/bash

echo 'TEST 1 - команда div'
python3 src/assembler.py programs/division.json build/division.bin
python3 src/interpreter.py build/division.bin build/division.csv 10-13
cat build/division.csv
echo

echo 'TEST 2 - деление на ноль'
python3 src/assembler.py programs/errors/division_by_zero.json build/error.bin
python3 src/interpreter.py build/error.bin build/error.csv 0-10
echo
