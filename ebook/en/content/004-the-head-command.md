# The `head` command

The `head` command prints the first lines of a file.

## What it does

`head` shows the start of a file without opening the whole file. By default, it prints the first 10 lines. This is useful to check what a file contains, to look at the column names of a CSV file, or to see the first results of another command.

If you give `head` more than one file, it prints a header line with the file name before each one. If you give no file, `head` reads from standard input, which means it can take the output of another command through a pipe (`|`).

## Syntax

```bash
head [OPTIONS] [FILE...]
```

- `OPTIONS` change how many lines or bytes are printed.
- `FILE` is one or more files to read. If you leave it out, `head` reads standard input.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-n NUM` | `--lines=NUM` | Prints the first `NUM` lines instead of 10 |
| `-n -NUM` | `--lines=-NUM` | Prints everything except the last `NUM` lines |
| `-c NUM` | `--bytes=NUM` | Prints the first `NUM` bytes instead of lines |
| `-q` | `--quiet` | Never prints the file name headers |
| `-v` | `--verbose` | Always prints the file name headers, even for one file |

## Examples

### 1. Show the first 10 lines

```bash
head numbers.txt
```

Example output:

```text
line 1
line 2
line 3
line 4
line 5
line 6
line 7
line 8
line 9
line 10
```

### 2. Show a different number of lines

```bash
head -n 3 numbers.txt
```

Example output:

```text
line 1
line 2
line 3
```

You can also write the short form `head -3 numbers.txt`.

### 3. Show the start of several files

```bash
head -n 2 fruits.txt vegetables.txt
```

Example output:

```text
==> fruits.txt <==
apple
banana

==> vegetables.txt <==
carrot
potato
```

### 4. Show everything except the last lines

A minus sign before the number means "all but the last `NUM` lines".

```bash
head -n -17 numbers.txt
```

Example output:

```text
line 1
line 2
line 3
```

The file has 20 lines, so `head` prints the first 3.

### 5. Show the first lines of another command's output

```bash
ls -t ~/Downloads | head -n 5
```

This shows the 5 files you changed most recently in `~/Downloads`.

### 6. Check the column names of a CSV file

```bash
head -n 1 sales.csv
```

Example output:

```text
date,product,quantity,price
```

### 7. Show the first bytes of a file

```bash
head -c 20 numbers.txt
```

Example output:

```text
line 1
line 2
line 3
```

The 20 bytes include the new line characters at the end of each line.

## Tips and common mistakes

- `head` reads only the start of the file, so it is fast even on very large files.
- `head -n 0` prints nothing. To see all lines except the first one, use `tail -n +2` instead.
- Sizes such as `-c 1K` (1024 bytes) and `-c 1M` also work.

## Try it yourself

1. Run `head /etc/passwd` to see the first user accounts on your system.
2. Run `head -n 3 /etc/os-release`.
3. Run `ps aux | head -n 5` to see the first lines of the process list.

## Going further

- Combine `head` and `tail` to print one part of a file. For example, `head -n 20 file.txt | tail -n 5` prints lines 16 to 20.
- `head -z` works with lines that end with a NUL character instead of a new line, which is useful together with `find -print0`.

## Related commands

- `tail`: shows the last lines of a file.
- `cat`: prints a whole file.
- `less`: shows a long file one screen at a time.
- `wc`: counts the lines, words and bytes in a file.
