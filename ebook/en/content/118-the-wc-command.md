# The `wc` command

The `wc` command counts the lines, words and bytes in files or in command output.

## What it does

`wc` stands for "word count". With no options, it prints three numbers for each file: the number of lines, the number of words, and the number of bytes. A word is any group of characters between spaces, tabs or new lines.

When you give `wc` more than one file, it prints one line for each file and a `total` line at the end. When it reads from a pipe, it prints only the numbers, without a file name.

The most common use is `wc -l`, which counts lines. Together with a pipe, it counts how many results another command printed, for example how many files are in a directory.

## Syntax

```bash
wc [OPTIONS] [FILE...]
```

- `OPTIONS` choose which counts to print.
- `FILE` is one or more files to count. If you leave it out, `wc` reads from standard input (for example, from a pipe).

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-l` | `--lines` | Prints the number of lines |
| `-w` | `--words` | Prints the number of words |
| `-c` | `--bytes` | Prints the number of bytes |
| `-m` | `--chars` | Prints the number of characters. This differs from bytes for letters such as `é` or `ü` |
| `-L` | `--max-line-length` | Prints the length of the longest line |

## Examples

The examples use this file, `pets.txt`:

```text
The cat sat on the mat.
The cat is black.
A dog barks.
```

### 1. Count lines, words and bytes

```bash
wc pets.txt
```

Example output:

```text
 3 13 55 pets.txt
```

The file has 3 lines, 13 words and 55 bytes.

### 2. Count only lines

```bash
wc -l pets.txt
```

Example output:

```text
3 pets.txt
```

### 3. Count only words

```bash
wc -w pets.txt
```

Example output:

```text
13 pets.txt
```

### 4. Count several files

```bash
wc -l pets.txt /etc/passwd
```

Example output:

```text
   3 pets.txt
  32 /etc/passwd
  35 total
```

### 5. Count the output of another command

```bash
ls /etc | wc -l
```

Example output:

```text
147
```

This shows how many files and directories are in `/etc`.

### 6. Print the number without the file name

```bash
wc -l < pets.txt
```

Example output:

```text
3
```

With `<`, the shell sends the file content to `wc`, so `wc` does not know the file name. This is useful in scripts, when you need only the number.

## Tips and common mistakes

- `wc -l` counts newline characters. If the last line of a file does not end with a new line, it is not counted.
- `wc -c` counts bytes, not characters. A letter such as `é` uses 2 bytes in UTF-8. Use `wc -m` to count characters.
- To count matching lines in a file, `grep -c PATTERN FILE` is shorter than `grep PATTERN FILE | wc -l`.

## Try it yourself

1. Count the users on your system with `wc -l /etc/passwd`.
2. Count the files in your home directory with `ls ~ | wc -l`.
3. Run `echo "héllo" | wc -c` and `echo "héllo" | wc -m` and compare the results.

## Related commands

- `grep`: prints lines that match a pattern. `grep -c` counts them.
- `cat`: prints the content of files.
- `head` and `tail`: show the first or last lines of a file.
- `du`: shows how much disk space files use.
- `ls`: lists the files in a directory.
