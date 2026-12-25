#!/usr/bin/env python3
"""slopep: slope of a ramp as a percentage."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: rise_cm, run_cm."""
    return round(a/b*100,1)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: slopep.py rise_cm run_cm")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "percent")
