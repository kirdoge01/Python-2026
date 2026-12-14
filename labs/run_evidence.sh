#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
PY="${PYTHON:-python}"
mkdir -p evidence
{
 echo '$ python lab1/procedural.py 1 -5 4'; "$PY" lab1/procedural.py 1 -5 4
 echo '$ python lab1/oop.py 1 -2 1'; "$PY" lab1/oop.py 1 -2 1
 echo '$ python lab1/functional.py 1 3 5'; "$PY" lab1/functional.py 1 3 5
 echo '$ python lab1/functional.py BAD -5 4   (введено: 1)'; printf '1\n' | "$PY" lab1/functional.py BAD -5 4
} >evidence/lab1.txt
{
 echo '$ python -m pip show colorama'; "$PY" -m pip show colorama | grep -E '^Name:|^Version:'
 echo '$ python lab2/main.py'; "$PY" lab2/main.py
} >evidence/lab2.txt
for f in field gen_random unique sort print_result cm_timer; do
 { echo "\$ python lab3-4/lab_python_fp/$f.py"; "$PY" "lab3-4/lab_python_fp/$f.py"; } >"evidence/fp-$f.txt"
done
{
 echo '$ python lab3-4/lab_python_fp/process_data.py lab3-4/lab_python_fp/data_light.json --seed 23'
 "$PY" lab3-4/lab_python_fp/process_data.py lab3-4/lab_python_fp/data_light.json --seed 23
} >evidence/fp-process_data.txt
for n in 5 6; do
 { echo "\$ python -m lab$n.bot --demo"; "$PY" -m "lab$n.bot" --demo; } >"evidence/lab$n.txt"
done
"$PY" test_labs.py > evidence/tests.txt 2>&1
