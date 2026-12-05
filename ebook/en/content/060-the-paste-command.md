# The `paste` command

The `paste` command joins files side by side, line by line, and prints the result.

## What it does

`paste` reads the first line of each file and prints them on one line. Then it does the same with the second lines, and so on. By default, it puts a tab character between the parts. The result goes to the terminal (standard output), and the original files do not change.

This is useful when related data sits in separate files, for example one file with names and another file with cities. `paste` turns them into columns. With the `-s` option, it can also join all the lines of one file into a single line.

If one file is shorter than the others, `paste` leaves that part of the line empty. If you give no file, or use `-` as the file name, `paste` reads from standard input (the output of another command in a pipe).

## Syntax

```bash
paste [OPTIONS] [FILE...]
```

- `OPTIONS` change the separator or the way lines are joined.
- `FILE` is one or more files to join. Use `-` to read from standard input.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-d LIST` | `--delimiters=LIST` | Uses the characters in `LIST` as separators instead of a tab |
| `-s` | `--serial` | Joins all lines of one file into a single line, then moves to the next file |
| `-z` | `--zero-terminated` | Uses the NUL character to end lines instead of a newline |

## Examples

For these examples, create three small files:

```bash
printf "alex\nmaria\nsam\n" > names.txt
printf "Berlin\nMadrid\nOslo\n" > cities.txt
printf "34\n29\n41\n" > ages.txt
```

### 1. Join two files side by side

```bash
paste names.txt cities.txt
```

Example output:

```text
alex    Berlin
maria   Madrid
sam     Oslo
```

Each line of `names.txt` is joined with the matching line of `cities.txt`. A tab separates the two parts.

### 2. Use a comma as the separator

```bash
paste -d, names.txt cities.txt ages.txt
```

Example output:

```text
alex,Berlin,34
maria,Madrid,29
sam,Oslo,41
```

This is a quick way to build a CSV file (comma-separated values) from separate lists.

### 3. Use different separators between columns

When `-d` gets more than one character, `paste` uses them in turn: the first between columns 1 and 2, the second between columns 2 and 3.

```bash
paste -d ':,' names.txt cities.txt ages.txt
```

Example output:

```text
alex:Berlin,34
maria:Madrid,29
sam:Oslo,41
```

### 4. Join all lines of a file into one line

```bash
paste -s -d, names.txt
```

Example output:

```text
alex,maria,sam
```

Without `-d,`, the names are separated by tabs.

### 5. Put lines from two files one after the other

Use a newline as the separator to mix the lines of two files.

```bash
paste -d '\n' names.txt cities.txt
```

Example output:

```text
alex
Berlin
maria
Madrid
sam
Oslo
```

### 6. Turn a list into pairs

Each `-` reads one line from standard input. Two dashes put two lines on each output line.

```bash
printf "name\nalex\ncity\nBerlin\n" | paste - -
```

Example output:

```text
name    alex
city    Berlin
```

## Tips and common mistakes

- The default separator is a tab, not a space. On screen it can look like several spaces.
- `paste` does not match lines by content. It joins line 1 with line 1, line 2 with line 2, and so on. If the files are not in the same order, sort them first or use `join`.
- To save the result, redirect it to a new file: `paste names.txt cities.txt > people.txt`. Do not redirect to one of the input files, because the shell empties that file before `paste` reads it.

## Try it yourself

1. Create two files with three lines each and join them with `paste`.
2. Join them again with `-d '|'` so that a `|` character separates the columns.
3. Run `ls | paste -s -d,` to list the files in the current directory on one line.

## Related commands

- `cut`: takes columns out of each line. It does the opposite of `paste`.
- `join`: joins two files on a common field, such as an ID.
- `column`: lines up text in neat columns.
- `cat`: joins files one after the other instead of side by side.
