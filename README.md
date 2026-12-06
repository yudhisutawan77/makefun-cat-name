# Your Cat's Name and Why It's Called That: One Line

![make.fun badge](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0.svg)
![rank](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/yudhisutawan77/makefun-cat-name/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/yudhisutawan77/makefun-cat-name/reward.svg)

Entry for the [make.fun](https://make.fun) bounty **"Your Cat's Name and Why It's Called That: One Line"** — a single line of plain text: the cat's name, and the real reason behind it.

## The entry

> Ojek, because he turned up at our gate at 2 a.m., meowed like a fare was due, and has been collecting chicken as payment ever since.

132 characters, one line.

## How it works

`main.py` writes that exact line to the grader's output file. Output resolution order:

1. `$ENTRY_OUT` (a file, or a directory → `entry.txt` inside it)
2. `$MAKEFUN_OUTPUT_DIR` → `entry.txt` inside it
3. `/output/entry.txt`
4. `./entry.txt` (last resort only)

Run it:

```sh
python3 -P -s main.py
```
