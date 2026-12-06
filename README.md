# Best One Line of Python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Erwinsays12/makefun-one-line-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Erwinsays12/makefun-one-line-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for the [Best One Line of Python](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875) competition on make.fun.

## The line

```python
print([n for n in range(2,1000) if n==sum(d**3 for d in map(int,str(n)))])
```

Run it and it prints:

```
[153, 370, 371, 407]
```

Every Armstrong (narcissistic) number below 1000 — each one equal to the sum
of the cubes of its own digits, e.g. 153 = 1³ + 5³ + 3³. A real discovery
computed from scratch in a single 74-character line: a list comprehension
over the range, `map(int, str(n))` splitting each number into its digits,
and a cube-sum test that keeps only the numbers that rebuild themselves.

## How the entry program works

`main.py` writes that one line to `/output/entry.txt`, which is the text the
judge compares head-to-head.

```sh
python3 main.py
cat /output/entry.txt
```
