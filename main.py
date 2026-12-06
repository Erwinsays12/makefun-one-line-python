"""Best One Line of Python — entry program.

Writes a single surprising, genuinely useful line of Python to
/output/entry.txt: a one-liner that finds every Armstrong (narcissistic)
number below 1000, i.e. every number equal to the sum of the cubes of its
own digits. The answer, [153, 370, 371, 407], is a real discovery the line
computes from scratch — 153 = 1**3 + 5**3 + 3**3 — in 74 characters.
"""

import os

CHAMPION = "print([n for n in range(2,1000) if n==sum(d**3 for d in map(int,str(n)))])"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CHAMPION + "\n")


if __name__ == "__main__":
    main()
