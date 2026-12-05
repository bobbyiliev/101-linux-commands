# The `shuf` command

The `shuf` command prints lines of input in a random order.

## What it does

`shuf` works like shuffling a deck of cards. It reads lines, mixes them, and prints them in a random order. Each time you run it, the order is different. The original file does not change.

`shuf` can get its input in three ways:

- From a file, or from standard input if you give no file.
- From the arguments on the command line, with `-e`.
- From a range of numbers, with `-i`, for example `1-100`.

You use `shuf` to pick a random line from a file, to choose a random winner from a list of names, to make random test data, or to print a list in a different order each time. `shuf` is part of GNU coreutils, so it is installed on most Linux systems.

## Syntax

```bash
shuf [OPTIONS] [FILE]
shuf -e [OPTIONS] [ARG...]
shuf -i LO-HI [OPTIONS]
```

- `OPTIONS` change how many lines are printed and where they go.
- `FILE` is the file to shuffle. If you leave it out, or use `-`, `shuf` reads standard input.
- `ARG` is a value to shuffle. With `-e`, each argument is one line.
- `LO-HI` is a range of whole numbers, from `LO` to `HI`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-n COUNT` | `--head-count=COUNT` | Prints at most `COUNT` lines |
| `-e` | `--echo` | Treats each argument as an input line |
| `-i LO-HI` | `--input-range=LO-HI` | Treats each number from `LO` to `HI` as an input line |
| `-r` | `--repeat` | Allows the same line to be picked more than once |
| `-o FILE` | `--output=FILE` | Writes the result to `FILE` instead of the terminal |
| `-z` | `--zero-terminated` | Uses the NUL character to end lines instead of a newline |

## Examples

For these examples, create a file with five names:

```bash
printf "alex\nmaria\nsam\nlena\nomar\n" > names.txt
```

### 1. Shuffle the lines of a file

```bash
shuf names.txt
```

Example output:

```text
maria
alex
lena
sam
omar
```

Run the command again and the order changes.

### 2. Pick one random line

```bash
shuf -n 1 names.txt
```

Example output:

```text
omar
```

This is a simple way to choose a random winner from a list.

### 3. Shuffle values given on the command line

```bash
shuf -e red green blue
```

Example output:

```text
green
blue
red
```

### 4. Pick random numbers from a range

```bash
shuf -i 1-10 -n 3
```

Example output:

```text
3
8
1
```

Each number from 1 to 10 appears at most once, so the three numbers are always different.

### 5. Allow repeated values

```bash
shuf -r -n 5 -e heads tails
```

Example output:

```text
heads
heads
tails
tails
tails
```

With `-r`, `shuf` can pick the same line again, like flipping a coin five times. Without `-n`, `-r` runs forever. Press `Ctrl+C` to stop it.

### 6. Shuffle the output of another command

```bash
seq 5 | shuf
```

Example output:

```text
4
1
2
5
3
```

`seq 5` prints the numbers from 1 to 5, and `shuf` mixes them.

### 7. Save the result to a file

```bash
shuf names.txt -o mixed.txt
```

The shuffled lines go into `mixed.txt`. With `-o`, you can also write back to the input file (`shuf names.txt -o names.txt`), because `shuf` reads all the input before it writes.

## Tips and common mistakes

- `shuf` with no file and no options waits for you to type lines. Type a few lines, then press `Ctrl+D` to see them shuffled.
- `-n` larger than the number of lines is not an error. `shuf` prints all the lines once.
- `shuf names.txt > names.txt` empties the file, because the shell clears it before `shuf` reads it. Use `-o` instead.
- `shuf` is fine for games, tests and samples. Do not use it to create passwords or keys. Use a tool made for that, such as `openssl rand`.

## Try it yourself

1. Run `shuf -i 1-6 -n 1` a few times to roll a dice.
2. Run `ls | shuf -n 1` to pick a random file in the current directory.
3. Create a file with five tasks and use `shuf` to decide the order in which you do them.

## Going further

- `--random-source=FILE` reads random data from a file. If you use the same file each time, you get the same order each time, which helps when you test scripts.
- `shuf -n 100 big.csv` takes a random sample of 100 lines from a large file, for example to test a script on a small part of the data.

## Related commands

- `sort`: sorts lines. `sort -R` also mixes lines, but puts identical lines next to each other.
- `seq`: prints a sequence of numbers.
- `head`: prints the first lines of its input.
- `uniq`: removes repeated lines that follow each other.
