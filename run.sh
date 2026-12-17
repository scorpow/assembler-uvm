#!/bin/bash
set -e

program=${1:-programs/task.json}
range=${2:-300-308}

python3 src/assembler.py "$program" build/program.bin
python3 src/interpreter.py build/program.bin build/dump.csv "$range"
cat build/dump.csv
