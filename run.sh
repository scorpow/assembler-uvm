#!/bin/bash
set -e

program=${1:-programs/copy_array.json}
range=${2:-100-114}

python3 src/assembler.py "$program" build/program.bin
python3 src/interpreter.py build/program.bin build/dump.csv "$range"
cat build/dump.csv
