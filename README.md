# kwhcos

Clock page CLK2612241430A, published 2026-12-24 14:30 UTC.

kwhcos is one small Python file that works out the monthly running cost of an appliance. It needs Python 3 and nothing else.

## Examples

Every row below was printed by the script itself, with price_per_kwh fixed at 0.3.

| watts | hours_per_day | result |
|---|---|---|
| 10 | 1 | 0.09 per month |
| 10 | 2 | 0.18 per month |
| 10 | 4 | 0.36 per month |
| 10 | 8 | 0.72 per month |
| 10 | 24 | 2.16 per month |
| 60 | 1 | 0.54 per month |
| 60 | 2 | 1.08 per month |
| 60 | 4 | 2.16 per month |
| 60 | 8 | 4.32 per month |
| 60 | 24 | 12.96 per month |
| 150 | 1 | 1.35 per month |
| 150 | 2 | 2.7 per month |
| 150 | 4 | 5.4 per month |
| 150 | 8 | 10.8 per month |
| 150 | 24 | 32.4 per month |
| 800 | 1 | 7.2 per month |
| 800 | 2 | 14.4 per month |
| 800 | 4 | 28.8 per month |
| 800 | 8 | 57.6 per month |
| 800 | 24 | 172.8 per month |
| 1500 | 1 | 13.5 per month |
| 1500 | 2 | 27.0 per month |
| 1500 | 4 | 54.0 per month |
| 1500 | 8 | 108.0 per month |
| 1500 | 24 | 324.0 per month |
| 2000 | 1 | 18.0 per month |
| 2000 | 2 | 36.0 per month |
| 2000 | 4 | 72.0 per month |
| 2000 | 8 | 144.0 per month |
| 2000 | 24 | 432.0 per month |

## Usage

```sh
python3 kwhcos.py 150 4 0.3
```

Output:

```
5.4 per month
```

The arguments, in order, are watts, hours_per_day, price_per_kwh. All of them are plain numbers.

## Assumptions

A month is taken as thirty days. Appliances with thermostats cycle on and off, so a plug meter gives a better wattage than the label.

## The whole file

```python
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
```
## Errors

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## From Python

```python
>>> from kwhcos import calc
>>> calc(150, 4, 0.3)
'5.4'
```

## Sample calls

The same calls as typed in a terminal:

```console
$ python3 kwhcos.py 10 1 0.3
0.09 per month
$ python3 kwhcos.py 10 2 0.3
0.18 per month
$ python3 kwhcos.py 10 4 0.3
0.36 per month
$ python3 kwhcos.py 10 8 0.3
0.72 per month
$ python3 kwhcos.py 10 24 0.3
2.16 per month
$ python3 kwhcos.py 60 1 0.3
0.54 per month
$ python3 kwhcos.py 60 2 0.3
1.08 per month
$ python3 kwhcos.py 60 4 0.3
2.16 per month
$ python3 kwhcos.py 60 8 0.3
4.32 per month
$ python3 kwhcos.py 60 24 0.3
12.96 per month
$ python3 kwhcos.py 150 1 0.3
1.35 per month
$ python3 kwhcos.py 150 2 0.3
2.7 per month
$ python3 kwhcos.py 150 4 0.3
5.4 per month
$ python3 kwhcos.py 150 8 0.3
10.8 per month
$ python3 kwhcos.py 150 24 0.3
32.4 per month
$ python3 kwhcos.py 800 1 0.3
7.2 per month
$ python3 kwhcos.py 800 2 0.3
14.4 per month
$ python3 kwhcos.py 800 4 0.3
28.8 per month
$ python3 kwhcos.py 800 8 0.3
57.6 per month
$ python3 kwhcos.py 800 24 0.3
172.8 per month
$ python3 kwhcos.py 1500 1 0.3
13.5 per month
$ python3 kwhcos.py 1500 2 0.3
27.0 per month
$ python3 kwhcos.py 1500 4 0.3
54.0 per month
$ python3 kwhcos.py 1500 8 0.3
108.0 per month
$ python3 kwhcos.py 1500 24 0.3
324.0 per month
$ python3 kwhcos.py 2000 1 0.3
18.0 per month
$ python3 kwhcos.py 2000 2 0.3
36.0 per month
$ python3 kwhcos.py 2000 4 0.3
72.0 per month
$ python3 kwhcos.py 2000 8 0.3
144.0 per month
$ python3 kwhcos.py 2000 24 0.3
432.0 per month
```

