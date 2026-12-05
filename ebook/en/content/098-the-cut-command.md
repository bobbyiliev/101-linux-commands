# The `cut` command

The `cut` command prints selected parts of each line, such as some columns of a CSV file or the first few characters.

## What it does

`cut` reads a file or a pipe one line at a time and keeps only the parts you ask for. You can select parts in two main ways:

- By field (column), with `-f`. Fields are separated by a delimiter (a separator character), such as `,` or `:`. The default delimiter is the tab character.
- By character position, with `-c`. For example, `-c1-10` keeps the first 10 characters of each line.

`cut` prints the result and does not change the input file. You must always give one of `-f`, `-c` or `-b`.

## Syntax

```bash
cut OPTION... [FILE...]
```

- `OPTION` says what to keep, for example `-d, -f2` for the second comma-separated field.
- `FILE` is one or more files to read. If you leave it out, `cut` reads from standard input (for example, from a pipe).

A list of fields or characters can be:

- `N`: only number `N`, for example `3`.
- `N,M`: numbers `N` and `M`, for example `1,3`.
- `N-M`: from `N` to `M`, for example `2-4`.
- `N-`: from `N` to the end of the line.
- `-M`: from the start of the line to `M`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-f LIST` | `--fields=LIST` | Keeps the fields in `LIST` |
| `-d DELIM` | `--delimiter=DELIM` | Uses `DELIM` as the field separator instead of the tab character |
| `-c LIST` | `--characters=LIST` | Keeps the characters at the positions in `LIST` |
| `-b LIST` | `--bytes=LIST` | Keeps the bytes at the positions in `LIST` |
| `-s` | `--only-delimited` | Skips lines that do not contain the delimiter |
| | `--complement` | Keeps everything except the selected fields or characters |
| | `--output-delimiter=STRING` | Uses `STRING` between fields in the output |

## Examples

The examples use this file, `users.csv`:

```text
name,city,age
alex,Berlin,34
maria,Madrid,28
sam,Toronto,41
```

### 1. Print one column

```bash
cut -d, -f1 users.csv
```

Example output:

```text
name
alex
maria
sam
```

`-d,` sets the delimiter to a comma, and `-f1` keeps the first field.

### 2. Print several columns

```bash
cut -d, -f1,3 users.csv
```

Example output:

```text
name,age
alex,34
maria,28
sam,41
```

### 3. Print a range of columns

```bash
cut -d, -f2- users.csv
```

Example output:

```text
city,age
Berlin,34
Madrid,28
Toronto,41
```

`2-` means "from field 2 to the end".

### 4. Get user names and shells from /etc/passwd

```bash
cut -d: -f1,7 /etc/passwd
```

Example output:

```text
root:/bin/bash
daemon:/usr/sbin/nologin
bin:/usr/sbin/nologin
alex:/bin/bash
```

### 5. Print the first characters of each line

```bash
echo "2024-03-03 10:15:02 Server started" | cut -c1-10
```

Example output:

```text
2024-03-03
```

### 6. Print everything except one column

```bash
cut -d, -f1 --complement users.csv
```

Example output:

```text
city,age
Berlin,34
Madrid,28
Toronto,41
```

## Tips and common mistakes

- Without `-d`, `cut` splits fields at tabs, not at spaces. If your file uses spaces, add `-d' '`.
- `cut` treats every delimiter as a new field. Two spaces next to each other mean an empty field between them. For text with a varying number of spaces, such as the output of `ls -l` or `ps`, use `awk` instead.
- `cut` does not understand quotes in CSV files. If a value contains a comma, for example `"Smith, John"`, the columns are split in the wrong place.
- You can give only one of `-f`, `-c` or `-b` in one command.

## Try it yourself

1. Print the user names on your system with `cut -d: -f1 /etc/passwd`.
2. Print the first 3 characters of each line of `/etc/passwd` with `cut -c1-3 /etc/passwd`.
3. Run `echo "a:b:c:d" | cut -d: -f2-3` and check that it prints `b:c`.

## Related commands

- `awk`: prints and processes columns, and handles a varying number of spaces.
- `paste`: joins lines of files side by side, the opposite of `cut`.
- `sort`: sorts lines, also by a chosen column.
- `tr`: replaces or deletes single characters.
- `grep`: prints lines that match a pattern.
