# The `uniq` command

The `uniq` command removes or counts repeated lines that are next to each other in a file or in command output.

## What it does

`uniq` reads its input line by line. When the same line appears several times in a row, `uniq` prints it only once. Options let you count how often each line appears, or show only the repeated lines or only the lines that appear once.

`uniq` only compares a line with the line right before it. Duplicate lines that are not next to each other are not removed. For this reason, you almost always use `sort` first, so that identical lines end up next to each other: `sort FILE | uniq`.

`uniq` prints the result and does not change the input file.

## Syntax

```bash
uniq [OPTIONS] [INPUT [OUTPUT]]
```

- `OPTIONS` change what `uniq` prints.
- `INPUT` is the file to read. If you leave it out, `uniq` reads from standard input (for example, from a pipe).
- `OUTPUT` is an optional file to write the result to. If you leave it out, `uniq` prints to the screen.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-c` | `--count` | Puts the number of times each line appears in front of it |
| `-d` | `--repeated` | Prints only lines that appear more than once, one time each |
| `-u` | `--unique` | Prints only lines that appear exactly once |
| `-i` | `--ignore-case` | Ignores upper and lower case when comparing lines |
| `-f N` | `--skip-fields=N` | Ignores the first `N` fields (words) of each line when comparing |
| `-s N` | `--skip-chars=N` | Ignores the first `N` characters of each line when comparing |
| `-w N` | `--check-chars=N` | Compares only the first `N` characters of each line |

## Examples

The examples use this file, `fruits.txt`:

```text
apple
apple
banana
apple
cherry
cherry
```

### 1. Remove repeated lines that are next to each other

```bash
uniq fruits.txt
```

Example output:

```text
apple
banana
apple
cherry
```

`apple` still appears twice, because the two groups of `apple` are not next to each other.

### 2. Sort first to remove all duplicates

```bash
sort fruits.txt | uniq
```

Example output:

```text
apple
banana
cherry
```

### 3. Count how often each line appears

```bash
sort fruits.txt | uniq -c
```

Example output:

```text
      3 apple
      1 banana
      2 cherry
```

### 4. Show the most common lines first

```bash
sort fruits.txt | uniq -c | sort -nr
```

Example output:

```text
      3 apple
      2 cherry
      1 banana
```

`sort -nr` sorts the counts as numbers, from largest to smallest.

### 5. Show only the repeated lines

```bash
sort fruits.txt | uniq -d
```

Example output:

```text
apple
cherry
```

### 6. Show only the lines that appear once

```bash
sort fruits.txt | uniq -u
```

Example output:

```text
banana
```

### 7. Find which IP addresses visit a web server most

```bash
awk '{print $1}' /var/log/nginx/access.log | sort | uniq -c | sort -nr | head -3
```

Example output:

```text
    152 192.168.1.5
     87 10.0.0.7
     12 203.0.113.42
```

`awk` takes the first column (the IP address) from each line of the log. Then `sort`, `uniq -c` and `sort -nr` count the addresses and put the most common first.

## Tips and common mistakes

- If `uniq` does not remove all duplicates, the input is not sorted. Add `sort` before it.
- `sort -u` gives the same result as `sort | uniq`. Use `sort | uniq -c` when you also need the counts.
- By default, `uniq` is case sensitive, so `Apple` and `apple` are different lines. Add `-i` to treat them as the same.
- A line with extra spaces at the end is different from the same line without them.

## Try it yourself

1. Run `printf "a\na\nb\na\n" | uniq` and notice that `a` appears twice in the output.
2. Run the same command with `sort` before `uniq` and compare.
3. Count the login shells on your system with `cut -d: -f7 /etc/passwd | sort | uniq -c`.

## Going further

- `-f N` is useful for logs that start with a date or time. `uniq -f 1` ignores the first field, so lines that differ only in the time count as the same.
- `-D` prints all copies of the repeated lines, not only one of each.
- `--group` prints all lines and puts an empty line between groups of identical lines.

## Related commands

- `sort`: sorts lines. Use it before `uniq`.
- `cut`: prints selected columns, often used before `sort | uniq -c`.
- `awk`: prints and processes columns of text.
- `wc`: counts lines, words and characters.
- `comm`: compares two sorted files line by line.
