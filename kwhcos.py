#!/usr/bin/env python3
"""kwhcos: monthly running cost of an appliance."""
import sys
from math import ceil


def calc(a, b, c):
    """Arguments: watts, hours_per_day, price_per_kwh."""
    return round(a*b*30/1000*c,2)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: kwhcos.py watts hours_per_day price_per_kwh")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "per month")
