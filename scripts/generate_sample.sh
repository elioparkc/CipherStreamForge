#!/usr/bin/env bash

set -euo pipefail

# run a quick demonstration of the cipher stream generator
python -m src.cli 4 --seed 101 > ../exports/sample-streams.txt
