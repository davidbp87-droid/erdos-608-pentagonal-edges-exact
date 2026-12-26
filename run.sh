#!/bin/sh
set -e
cd "$(dirname "$0")"
nice -n 10 python3 code/compute_p.py 5 6 7 8
nice -n 10 python3 code/upper_bounds.py
nice -n 10 python3 code/verify_p.py
