# The `nl` command

The `nl` command prints a file with a number in front of each line.

## What it does

The name `nl` stands for "number lines". It reads a file and prints it with line numbers on the left. The file itself is not changed. To save the numbered version, send the output to a new file with `>`.

By default, `nl` numbers only lines that contain text. Empty lines are printed without a number. The numbers are right aligned in a column 6 characters wide, followed by a tab. Options let you number every line, change the width, add leading zeros, or start from another number.

`cat -n` also numbers lines, but it always numbers every line. Use `nl` when you want more control over the format.

## Syntax

```bash
nl [OPTIONS] [FILE...]
```

- `OPTIONS` change which lines get a number and how the numbers look.
- `FILE` is one or more files to number. If you leave it out, `nl` reads standard input.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-b a` | `--body-numbering=a` | Numbers all lines, including empty ones |
| `-b t` | `--body-numbering=t` | Numbers only lines with text. This is the default |
| `-b pPATTERN` | `--body-numbering=pPATTERN` | Numbers only lines that match a regular expression |
| `-n FORMAT` | `--number-format=FORMAT` | Sets the number format: `ln` (left aligned), `rn` (right aligned, the default) or `rz` (right aligned with leading zeros) |
| `-w NUMBER` | `--number-width=NUMBER` | Uses `NUMBER` characters for the line numbers. The default is 6 |
| `-s STRING` | `--number-separator=STRING` | Puts `STRING` after each number instead of a tab |
| `-v NUMBER` | `--starting-line-number=NUMBER` | Starts counting at `NUMBER` instead of 1 |
| `-i NUMBER` | `--line-increment=NUMBER` | Adds `NUMBER` to the count for each line instead of 1 |

## Examples

In these examples, the file `states.txt` contains four names with an empty line in the middle.

### 1. Number the lines of a file

```bash
nl states.txt
```

Example output:

```text
     1	Alabama
     2	Alaska
       
     3	Arizona
     4	Arkansas
```

The empty line has no number.

### 2. Number every line, including empty lines

```bash
nl -b a states.txt
```

Example output:

```text
     1	Alabama
     2	Alaska
     3	
     4	Arizona
     5	Arkansas
```

### 3. Use a shorter column and a different separator

```bash
nl -w 2 -s ': ' states.txt
```

Example output:

```text
 1: Alabama
 2: Alaska
    
 3: Arizona
 4: Arkansas
```

### 4. Add leading zeros

```bash
nl -n rz -w 3 states.txt
```

Example output:

```text
001	Alabama
002	Alaska
    
003	Arizona
004	Arkansas
```

### 5. Start at another number and count in steps

```bash
nl -v 10 -i 10 states.txt
```

Example output:

```text
    10	Alabama
    20	Alaska
       
    30	Arizona
    40	Arkansas
```

### 6. Number the output of another command

```bash
ls /etc | head -n 3 | nl
```

Example output:

```text
     1	NetworkManager
     2	adduser.conf
     3	alternatives
```

### 7. Save a numbered copy of a file

```bash
nl -b a script.sh > script-numbered.txt
```

The original `script.sh` stays the same. The numbered version is in `script-numbered.txt`.

## Tips and common mistakes

- If the line numbers do not match the numbers in your text editor, you probably have empty lines. Use `nl -b a` to count every line.
- Put the separator in quotes when it contains a space, as in `-s ': '`.
- The `-b`, `-n` and `-v` options take a value. You can write the value with or without a space, so `-ba` and `-b a` both work.

## Try it yourself

1. Run `nl /etc/hostname` and then `nl /etc/passwd | head`.
2. Create a file with an empty line, for example with `printf 'one\n\ntwo\n' > test.txt`. Compare `nl test.txt` with `nl -b a test.txt`.
3. Run `nl -n rz -w 4 test.txt` and look at the leading zeros.

## Going further

- `nl -b p'^#'` numbers only the lines that start with `#`. The pattern after `p` is a basic regular expression.
- `nl` can split a file into logical pages with a header, body and footer, using lines that contain only `\:\:\:`, `\:\:` or `\:`. The `-h` and `-f` options set how header and footer lines are numbered. Few people need this.

## Related commands

- `cat`: prints files, and `cat -n` numbers every line.
- `wc`: counts lines, words and bytes.
- `less`: shows a file one screen at a time, and `less -N` shows line numbers.
- `grep`: `grep -n` shows the line number of each match.
