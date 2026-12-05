# The `tr` command

The `tr` command replaces, removes or squeezes characters in text that it reads from standard input.

## What it does

`tr` stands for "translate". It works on single characters, not on words. You give it two sets of characters. `tr` replaces each character from the first set with the character at the same position in the second set. For example, `tr abc xyz` changes every `a` to `x`, every `b` to `y` and every `c` to `z`.

With options, `tr` can also delete characters (`-d`) or squeeze repeated characters into one (`-s`).

`tr` reads only from standard input. It does not take a file name as an argument. Send text to it with a pipe (`|`) or with `<`, for example `tr a-z A-Z < notes.txt`. It prints the result to the screen.

## Syntax

```bash
tr [OPTIONS] SET1 [SET2]
```

- `OPTIONS` change what `tr` does, for example delete instead of replace.
- `SET1` is the set of characters to look for.
- `SET2` is the set of characters to replace them with. It is not needed with `-d`.

A set can contain:

- Single characters, such as `abc`.
- Ranges, such as `a-z` or `0-9`.
- Character classes, such as `[:upper:]`, `[:lower:]`, `[:digit:]` and `[:space:]`.
- Special characters, such as `\n` (new line), `\t` (tab) and `\r` (carriage return).

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-d` | `--delete` | Deletes the characters in `SET1` |
| `-s` | `--squeeze-repeats` | Replaces a run of the same character with one copy of it |
| `-c` | `--complement` | Uses every character that is not in `SET1` |

## Examples

### 1. Change lower case to upper case

```bash
echo "hello world" | tr a-z A-Z
```

Example output:

```text
HELLO WORLD
```

You can also write `tr '[:lower:]' '[:upper:]'`, which is easier to read. On Ubuntu and Debian, `tr` works on single bytes, so letters with accents, such as `é`, are not changed.

### 2. Replace one character with another

```bash
echo "a,b,c" | tr ',' '\n'
```

Example output:

```text
a
b
c
```

Each comma becomes a new line.

### 3. Squeeze repeated spaces

```bash
echo "too    many   spaces" | tr -s ' '
```

Example output:

```text
too many spaces
```

### 4. Delete characters

```bash
echo "phone: 555-123-4567" | tr -d '-'
```

Example output:

```text
phone: 5551234567
```

### 5. Keep only digits

```bash
echo "phone: 555-123-4567" | tr -cd '0-9\n'
```

Example output:

```text
5551234567
```

`-c` selects every character that is not a digit or a new line, and `-d` deletes them.

### 6. Convert a Windows text file

Text files from Windows end each line with `\r\n`. Linux uses only `\n`. This removes the extra `\r`:

```bash
tr -d '\r' < windows.txt > linux.txt
```

`tr` reads `windows.txt` and writes the result to a new file, `linux.txt`.

### 7. Show each directory in PATH on its own line

```bash
echo "$PATH" | tr ':' '\n'
```

Example output:

```text
/usr/local/sbin
/usr/local/bin
/usr/sbin
/usr/bin
/sbin
/bin
```

## Tips and common mistakes

- `tr` does not accept a file name. `tr a-z A-Z notes.txt` fails with `tr: extra operand 'notes.txt'`. Use `tr a-z A-Z < notes.txt`.
- `tr` replaces characters, not words. `tr cat dog` changes every `c` to `d`, every `a` to `o` and every `t` to `g`. To replace words, use `sed 's/cat/dog/g'`.
- Put sets in quotes, especially if they contain `[`, `*`, `\` or spaces, so the shell does not change them.
- Do not write the output to the same file you read from, as in `tr a-z A-Z < notes.txt > notes.txt`. The shell empties the file first and you lose the content.

## Try it yourself

1. Run `echo "Linux" | tr '[:lower:]' '[:upper:]'`.
2. Run `echo "one two three" | tr ' ' '\n'` to put each word on its own line.
3. Run `echo "hello" | tr -d 'l'` and check that it prints `heo`.

## Going further

- Use `tr -s` and `tr` together to split a text into words, one per line: `tr -s '[:space:]' '\n' < notes.txt`. Add `sort | uniq -c` to count how often each word appears.
- If `SET2` is shorter than `SET1`, `tr` repeats the last character of `SET2`. `echo "abc" | tr abc x` prints `xxx`.

## Related commands

- `sed`: finds and replaces words and patterns, not only single characters.
- `cut`: prints selected columns from each line.
- `awk`: prints and processes columns of text.
- `sort`: sorts lines.
- `uniq`: removes or counts repeated lines.
