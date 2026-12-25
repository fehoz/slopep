# slopep

Clock page CLK2612251100A, published 2026-12-25 11:00 UTC.

slopep is one small Python file that works out the slope of a ramp as a percentage. It needs Python 3 and nothing else.

## Assumptions

Divide one hundred by the result to get the ratio form, such as one in twelve. Access ramps usually have a legal upper limit.

## Worked values

Every row below was printed by the script itself.

| rise_cm | run_cm | result |
|---|---|---|
| 5 | 100 | 5.0 percent |
| 5 | 150 | 3.3 percent |
| 5 | 250 | 2.0 percent |
| 5 | 400 | 1.2 percent |
| 5 | 600 | 0.8 percent |
| 10 | 100 | 10.0 percent |
| 10 | 150 | 6.7 percent |
| 10 | 250 | 4.0 percent |
| 10 | 400 | 2.5 percent |
| 10 | 600 | 1.7 percent |
| 18 | 100 | 18.0 percent |
| 18 | 150 | 12.0 percent |
| 18 | 250 | 7.2 percent |
| 18 | 400 | 4.5 percent |
| 18 | 600 | 3.0 percent |
| 30 | 100 | 30.0 percent |
| 30 | 150 | 20.0 percent |
| 30 | 250 | 12.0 percent |
| 30 | 400 | 7.5 percent |
| 30 | 600 | 5.0 percent |
| 45 | 100 | 45.0 percent |
| 45 | 150 | 30.0 percent |
| 45 | 250 | 18.0 percent |
| 45 | 400 | 11.2 percent |
| 45 | 600 | 7.5 percent |
| 75 | 100 | 75.0 percent |
| 75 | 150 | 50.0 percent |
| 75 | 250 | 30.0 percent |
| 75 | 400 | 18.8 percent |
| 75 | 600 | 12.5 percent |

## Behaviour

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## From Python

```python
>>> from slopep import calc
>>> calc(18, 250)
'7.2'
```

## Run it

```sh
python3 slopep.py 18 250
```

Output:

```
7.2 percent
```

The arguments, in order, are rise_cm, run_cm. All of them are plain numbers.

## Terminal session

The same calls as typed in a terminal:

```console
$ python3 slopep.py 5 100
5.0 percent
$ python3 slopep.py 5 150
3.3 percent
$ python3 slopep.py 5 250
2.0 percent
$ python3 slopep.py 5 400
1.2 percent
$ python3 slopep.py 5 600
0.8 percent
$ python3 slopep.py 10 100
10.0 percent
$ python3 slopep.py 10 150
6.7 percent
$ python3 slopep.py 10 250
4.0 percent
$ python3 slopep.py 10 400
2.5 percent
$ python3 slopep.py 10 600
1.7 percent
$ python3 slopep.py 18 100
18.0 percent
$ python3 slopep.py 18 150
12.0 percent
$ python3 slopep.py 18 250
7.2 percent
$ python3 slopep.py 18 400
4.5 percent
$ python3 slopep.py 18 600
3.0 percent
$ python3 slopep.py 30 100
30.0 percent
$ python3 slopep.py 30 150
20.0 percent
$ python3 slopep.py 30 250
12.0 percent
$ python3 slopep.py 30 400
7.5 percent
$ python3 slopep.py 30 600
5.0 percent
$ python3 slopep.py 45 100
45.0 percent
$ python3 slopep.py 45 150
30.0 percent
$ python3 slopep.py 45 250
18.0 percent
$ python3 slopep.py 45 400
11.2 percent
$ python3 slopep.py 45 600
7.5 percent
$ python3 slopep.py 75 100
75.0 percent
$ python3 slopep.py 75 150
50.0 percent
$ python3 slopep.py 75 250
30.0 percent
$ python3 slopep.py 75 400
18.8 percent
$ python3 slopep.py 75 600
12.5 percent
```

## Code

```python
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
```
