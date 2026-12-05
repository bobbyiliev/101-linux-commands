# The `cat` and `tac` commands

The `cat` command prints the contents of files, and `tac` prints them with the last line first.

## What it does

The name `cat` comes from "concatenate", which means to join things together. `cat` reads one or more files and prints them to the screen, one after the other. It is the quickest way to look at a short file, such as a configuration file or a note.

With the shell's `>` and `>>` operators, you can send the output of `cat` to a file instead of the screen. This lets you join files, copy a file's contents, or write a small new file.

`tac` is `cat` spelled backwards. It prints each file starting from the last line and ending with the first. It does not reverse the characters inside each line, only the order of the lines. This is useful for log files, where the newest entries are at the end.

If you run `cat` or `tac` with no file name, they read what you type on the keyboard. Press `Ctrl+D` to finish.

## Syntax

```bash
cat [OPTIONS] [FILE...]
tac [OPTIONS] [FILE...]
```

- `OPTIONS` change how the output looks.
- `FILE` is one or more files to print. If you give several files, they are printed in the order you list them.

## Common options

Options for `cat`:

| Option | Long form | What it does |
|:---|:---|:---|
| `-n` | `--number` | Numbers all output lines |
| `-b` | `--number-nonblank` | Numbers only lines that are not empty |
| `-s` | `--squeeze-blank` | Shows several empty lines in a row as one empty line |
| `-E` | `--show-ends` | Shows a `$` at the end of each line |
| `-T` | `--show-tabs` | Shows tab characters as `^I` |
| `-v` | `--show-nonprinting` | Shows invisible control characters, except tabs and line ends |
| `-A` | `--show-all` | Same as `-vET`. Shows all hidden characters |

Options for `tac`:

| Option | Long form | What it does |
|:---|:---|:---|
| `-s STRING` | `--separator=STRING` | Uses `STRING` to split the input instead of a new line |
| `-b` | `--before` | Puts the separator before each part instead of after it |
| `-r` | `--regex` | Treats the separator as a regular expression |

## Examples

### 1. Show the contents of a file

```bash
cat fruits.txt
```

Example output:

```text
apple
banana
cherry
```

### 2. Show several files one after the other

```bash
cat fruits.txt vegetables.txt
```

Example output:

```text
apple
banana
cherry
carrot
potato
```

### 3. Show line numbers

```bash
cat -n fruits.txt
```

Example output:

```text
     1	apple
     2	banana
     3	cherry
```

### 4. Join files into a new file

```bash
cat fruits.txt vegetables.txt > food.txt
```

The `>` operator sends the output to `food.txt`. If `food.txt` already exists, its contents are replaced.

### 5. Add a file to the end of another file

```bash
cat vegetables.txt >> shopping.txt
```

The `>>` operator adds the output to the end of `shopping.txt` and keeps what was already there.

### 6. Write a short file from the keyboard

```bash
cat > todo.txt
```

Type your lines, then press `Ctrl+D` on an empty line to save and finish. This replaces any existing `todo.txt`.

### 7. Find hidden characters

Tabs and extra spaces at the end of a line can break configuration files. `-A` makes them visible.

```bash
cat -A settings.conf
```

Example output:

```text
name^Iage$
port = 8080 $
```

`^I` is a tab, and `$` marks the end of each line. The space before the second `$` is a trailing space.

### 8. Show a file with the last line first

```bash
tac fruits.txt
```

Example output:

```text
cherry
banana
apple
```

To see the newest entries of a log file first, use `sudo tac /var/log/syslog | less`.

## Tips and common mistakes

- `cat > file.txt` replaces the whole file without asking. Use `>>` when you want to add to a file.
- Do not use the same file for input and output, as in `cat notes.txt > notes.txt`. The shell empties `notes.txt` before `cat` reads it, and the contents are lost.
- `cat` prints the whole file at once. For long files, use `less` so you can scroll, or `head` and `tail` to see only the start or the end.
- `cat` on a binary file, such as an image or a program, prints unreadable characters and can mess up your terminal. If that happens, type `reset` and press `Enter`.
- On Debian and Ubuntu, `/var/log/syslog` exists. On Fedora and Red Hat Enterprise Linux, system logs are in `/var/log/messages` or are read with `journalctl`.

## Try it yourself

1. Run `cat /etc/os-release` to see which Linux distribution you use.
2. Create a file with `cat > test.txt`, type three lines, and press `Ctrl+D`. Then run `cat -n test.txt` and `tac test.txt`.
3. Run `cat test.txt test.txt > double.txt`, then `cat double.txt`. The text appears twice.

## Going further

- `cat` reads standard input when the file name is `-`. For example, `echo "Header" | cat - body.txt` prints `Header` and then the contents of `body.txt`.
- A here document writes several lines to a file in a script:

  ```bash
  cat > config.txt << EOF
  name=alex
  port=8080
  EOF
  ```

- `tac -s` lets you reverse blocks that are separated by something other than a new line. For example, `tac -s ","` reverses comma separated parts.
- `nl` numbers lines with more control than `cat -n`.

## Related commands

- `less`: shows a long file one screen at a time.
- `head`: shows the first lines of a file.
- `tail`: shows the last lines of a file.
- `nl`: adds line numbers to a file.
- `rev`: reverses the characters in each line.
