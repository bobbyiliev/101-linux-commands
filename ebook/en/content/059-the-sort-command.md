# The `sort` command

The `sort` command sorts the lines of a file or of command output and prints the result.

## What it does

`sort` reads all the lines of its input, puts them in order, and prints them. By default it sorts alphabetically, from A to Z, and compares whole lines. It does not change the input file.

Options let you sort numbers by their value, sort in reverse order, sort by a chosen column, or remove duplicate lines. `sort` is often used in a pipeline (several commands joined with `|`), for example together with `uniq`, `head` or `du`.

## Syntax

```bash
sort [OPTIONS] [FILE...]
```

- `OPTIONS` change how lines are compared and in which order.
- `FILE` is one or more files to sort. If you give several files, `sort` sorts all their lines together. If you leave it out, `sort` reads from standard input (for example, from a pipe).

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-n` | `--numeric-sort` | Sorts by number value, so `9` comes before `10` |
| `-r` | `--reverse` | Reverses the order |
| `-h` | `--human-numeric-sort` | Sorts sizes such as `12K`, `200M` and `1.5G` |
| `-k N` | `--key=N` | Sorts by field (column) `N` instead of the whole line |
| `-t SEP` | `--field-separator=SEP` | Uses `SEP` as the field separator instead of spaces |
| `-u` | `--unique` | Prints each identical line only once |
| `-f` | `--ignore-case` | Ignores upper and lower case |
| `-o FILE` | `--output=FILE` | Writes the result to `FILE` instead of the screen |
| `-c` | `--check` | Checks if the input is already sorted, and does not sort |
| `-V` | `--version-sort` | Sorts version numbers, so `1.9` comes before `1.10` |
| `-M` | `--month-sort` | Sorts month names, from `JAN` to `DEC` |

## Examples

### 1. Sort lines alphabetically

The file `fruits.txt` contains:

```text
banana
cherry
apple
date
```

```bash
sort fruits.txt
```

Example output:

```text
apple
banana
cherry
date
```

### 2. Sort in reverse order

```bash
sort -r fruits.txt
```

Example output:

```text
date
cherry
banana
apple
```

### 3. Sort numbers

The file `numbers.txt` contains `10`, `9`, `100` and `25`, one per line. A normal sort compares the numbers character by character:

```bash
sort numbers.txt
```

Example output:

```text
10
100
25
9
```

Add `-n` to sort by value:

```bash
sort -n numbers.txt
```

Example output:

```text
9
10
25
100
```

### 4. Sort by a column

The file `users.csv` contains a name, a city and an age on each line:

```text
alex,Berlin,34
maria,Madrid,28
sam,Toronto,41
```

This sorts the lines by age:

```bash
sort -t, -k3,3n users.csv
```

Example output:

```text
maria,Madrid,28
alex,Berlin,34
sam,Toronto,41
```

`-t,` sets the separator to a comma. `-k3,3n` means "sort by field 3 only, as a number".

### 5. Remove duplicate lines

The file `list.txt` contains `apple`, `banana`, `apple`, `cherry`, `banana` and `apple`, one per line.

```bash
sort -u list.txt
```

Example output:

```text
apple
banana
cherry
```

Each line appears only once, even if it was in the file several times.

### 6. Find the largest directories

```bash
du -sh /var/* 2>/dev/null | sort -rh | head -5
```

Example output:

```text
1.2G	/var/lib
310M	/var/cache
95M	/var/log
24K	/var/tmp
12K	/var/spool
```

`du -sh` prints sizes such as `1.2G` and `310M`. `sort -rh` sorts them from largest to smallest, and `head -5` keeps the first five.

### 7. Save the result to a file

```bash
sort -o fruits.txt fruits.txt
```

This sorts `fruits.txt` and writes the result back into the same file.

## Tips and common mistakes

- Do not write `sort FILE > FILE`. The shell empties the file before `sort` reads it, and you lose the content. Use `sort -o FILE FILE` instead.
- The order of upper and lower case letters depends on your locale (language settings). With most English settings, `apple` and `Apple` are next to each other. With `LC_ALL=C`, all upper case letters come before all lower case letters.
- With `-k 2`, the key goes from field 2 to the end of the line. Use `-k2,2` to sort by field 2 only.
- Without `-t`, fields are separated by spaces and tabs.

## Try it yourself

1. Run `sort /etc/passwd | head -5` to see the first five users in alphabetical order.
2. Sort the users by their user ID (field 3) with `sort -t: -k3,3n /etc/passwd`.
3. Run `ls -l /etc | sort -k5,5n | tail -3` to find the three largest files in `/etc`.

## Going further

- Combine options inside a key: `sort -k2,2 -k3,3nr` sorts by field 2, then by field 3 as a number in reverse order.
- `sort -R` shuffles the lines into a random order. The `shuf` command does the same.
- `sort --debug` shows which part of each line `sort` uses as the key. This helps when a sort does not work as you expect.

## Related commands

- `uniq`: removes or counts repeated lines. Use it after `sort`.
- `head` and `tail`: show the first or last lines, for example the top 10 after a sort.
- `cut`: prints selected columns from each line.
- `du`: shows disk usage, often sorted with `sort -h`.
- `shuf`: puts lines in a random order.
