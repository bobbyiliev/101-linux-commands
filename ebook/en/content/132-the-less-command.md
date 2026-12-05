# The `less` command

The `less` command shows the contents of a file one screen at a time, so you can scroll and search through it.

## What it does

`less` is a pager, a program that shows long text one page at a time. When you open a file with `less`, it fills the terminal with the first page. You then move up and down with the keyboard, search for words, and press `q` to quit. The file is not changed.

`less` does not read the whole file before it starts, so it opens very large files, such as big log files, quickly.

You can also send the output of another command to `less` with a pipe (`|`). This is useful when a command prints more lines than fit on the screen. Many other programs, such as `man` and `git log`, use `less` to show their output.

## Syntax

```bash
less [OPTIONS] [FILE...]
```

- `OPTIONS` change how `less` shows the text.
- `FILE` is the file to show. If you give several files, use `:n` and `:p` inside `less` to move to the next and previous file. If you leave it out, `less` reads standard input.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-N` | `--LINE-NUMBERS` | Shows a line number at the start of each line |
| `-S` | `--chop-long-lines` | Cuts long lines at the edge of the screen instead of wrapping them. Use the arrow keys to scroll sideways |
| `-i` | `--ignore-case` | Ignores upper and lower case in searches, unless the search contains a capital letter |
| `-p PATTERN` | `--pattern=PATTERN` | Opens the file at the first line that matches `PATTERN` |
| `-F` | `--quit-if-one-screen` | Exits at once if the whole file fits on one screen |
| `-X` | `--no-init` | Leaves the text on the screen after you quit |
| `-R` | `--RAW-CONTROL-CHARS` | Shows colors in the output instead of strange codes |
| `-s` | `--squeeze-blank-lines` | Shows several empty lines in a row as one empty line |
| `-E` | `--QUIT-AT-EOF` | Exits the first time you reach the end of the file |
| `-M` | `--LONG-PROMPT` | Shows the file name, line numbers and position in percent at the bottom |

## Examples

### 1. Open a file and move around

```bash
less /etc/services
```

These keys work inside `less`:

- `Space` or `f`: next page.
- `b`: previous page.
- `Down arrow` or `j`: next line.
- `Up arrow` or `k`: previous line.
- `g`: go to the first line.
- `G`: go to the last line.
- `h`: show the help screen with all keys.
- `q`: quit.

### 2. Search inside the file

Inside `less`, type `/` followed by a word and press `Enter`.

```text
/ssh
```

`less` jumps to the first match and highlights all matches. Press `n` to go to the next match and `N` to go to the previous one. To search backwards from where you are, type `?` instead of `/`.

### 3. Show line numbers

```bash
less -N /etc/ssh/sshd_config
```

Line numbers help when an error message names a line, for example "error on line 42".

### 4. Open a file at the first match

```bash
sudo less -p error /var/log/syslog
```

`less` opens the file and jumps to the first line that contains `error`. Press `n` to see the next match.

### 5. Read the output of a long command

```bash
ps aux | less
```

You can scroll through the full process list instead of seeing only the last screen.

### 6. Show long lines without wrapping

```bash
less -S access.log
```

Each line stays on one row of the screen. Press the `Right arrow` and `Left arrow` keys to see the rest of the long lines.

### 7. Watch a file grow

```bash
less +F app.log
```

`less` shows the end of the file and waits for new lines, like `tail -f`. Press `Ctrl+C` to stop waiting and scroll through the file. Press `F` to start following again.

### 8. Keep colors from another command

```bash
grep --color=always error app.log | less -R
```

Without `-R`, colors show up as codes such as `ESC[01;31m`.

## Tips and common mistakes

- If you are stuck in `less` and do not know how to leave, press `q`.
- Use `less` instead of `cat` for any file that is longer than your screen.
- You can type an option while `less` is open. For example, type `-N` and press `Enter` to turn line numbers on or off.
- `less` is installed on almost all Linux systems. An older pager called `more` also exists, but it has fewer features. For example, `more` cannot scroll back when it reads from a pipe.

## Try it yourself

1. Run `less /etc/passwd`. Press `G` to go to the end, then `g` to go back to the start, then `q` to quit.
2. Run `less /etc/services`, type `/http` and press `Enter`. Press `n` a few times.
3. Run `ls -la /usr/bin | less` and scroll through the list.

## Going further

- Set the `LESS` environment variable to use options every time. For example, add `export LESS='-iR'` to your `~/.bashrc` file.
- Inside `less`, press `v` to open the current file in your text editor (set by the `VISUAL` or `EDITOR` variable).
- Type `&error` and press `Enter` to show only the lines that contain `error`. Type `&` and press `Enter` again to show all lines.
- Type a number and `g` to jump to that line, for example `100g`.

## Related commands

- `more`: an older and more basic pager.
- `cat`: prints a whole file at once.
- `head`: shows the first lines of a file.
- `tail`: shows the last lines of a file and can follow new lines.
- `grep`: shows only the lines that match a pattern.
