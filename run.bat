@echo off
chcp 65001 >nul

set program=%~1
set range=%~2
if "%program%"=="" set program=programs/copy_array.json
if "%range%"=="" set range=100-114

python src/assembler.py "%program%" build/program.bin || exit /b 1
python src/interpreter.py build/program.bin build/dump.csv %range% || exit /b 1
type build\dump.csv
