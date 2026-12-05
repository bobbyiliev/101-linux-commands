# The `fold` command

The `fold` command wraps long lines of text so that they fit a given width.

## What it does

`fold` reads text from a file or from standard input and breaks every line that is longer than the width you choose. The default width is 80 columns (characters). The result goes to the terminal, and the original file does not change.

By default, `fold` breaks a line exactly at the width, even in the middle of a word. Add the `-s` option to break lines at spaces instead, so that words stay whole.

You use `fold` to make long lines readable in a narrow terminal, or to prepare text for a program or a file format that has a maximum line length.

## Syntax

```bash
fold [OPTIONS] [FILE...]
```

- `OPTIONS` set the width and how lines are broken.
- `FILE` is one or more files to wrap. If you leave it out, or use `-`, `fold` reads standard input.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-w WIDTH` | `--width=WIDTH` | Uses `WIDTH` columns instead of 80 |
| `-s` | `--spaces` | Breaks lines at the last space before the width, so words are not cut |
| `-b` | `--bytes` | Counts bytes instead of columns |

## Examples

For these examples, create a file with one long line:

```bash
echo "Linux is a family of open source operating systems. It runs on servers, desktops and phones." > notes.txt
```

### 1. Wrap a file at the default width

```bash
fold notes.txt
```

Example output:

```text
Linux is a family of open source operating systems. It runs on servers, desktops
 and phones.
```

The line is cut after 80 characters. The space before `and` moves to the start of the second line.

### 2. Choose a different width

```bash
fold -w 30 notes.txt
```

Example output:

```text
Linux is a family of open sour
ce operating systems. It runs
on servers, desktops and phone
s.
```

Each line now has at most 30 characters, but some words are cut in two.

### 3. Keep words whole

```bash
fold -w 30 -s notes.txt
```

Example output:

```text
Linux is a family of open
source operating systems. It
runs on servers, desktops and
phones.
```

With `-s`, `fold` breaks each line at the last space before the width. Each line keeps a space at its end.

### 4. Wrap the output of another command

```bash
echo "abcdefghijklmnopqrstuvwxyz" | fold -w 10
```

Example output:

```text
abcdefghij
klmnopqrst
uvwxyz
```

### 5. Save the wrapped text to a new file

```bash
fold -w 40 -s notes.txt > wrapped.txt
```

The wrapped text goes into `wrapped.txt`. The file `notes.txt` stays the same.

## Tips and common mistakes

- Without `-s`, `fold` cuts words in half. Use `-s` for text that people will read.
- The short form of the width option needs a number right after it, for example `fold -w 60` or `fold -w60`. Older scripts may also use `fold -60`, which does the same thing.
- `fold` counts a tab as moving to the next tab stop, which is usually 8 columns. Lines with tabs can wrap earlier than you expect. Use `-b` to count every character as one byte.
- Do not redirect the output to the same file you are reading, for example `fold notes.txt > notes.txt`. The shell empties the file before `fold` reads it.

## Try it yourself

1. Run `fold -w 20 /etc/os-release` and look at how the lines are cut.
2. Run the same command with `-s` and compare the result.
3. Use `fold -w 50 -s` on a long text file and save the result in a new file.

## Related commands

- `fmt`: reformats paragraphs to a given width and joins short lines together.
- `cut`: takes out columns or characters from each line.
- `wc`: counts lines, words and characters. `wc -L` shows the length of the longest line.
- `column`: arranges text in columns.
