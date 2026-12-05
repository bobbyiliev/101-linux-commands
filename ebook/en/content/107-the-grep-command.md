# The `grep` command

The `grep` command searches files or command output for lines that match a text pattern and prints those lines.

## What it does

`grep` reads its input one line at a time. When a line contains the pattern you gave, `grep` prints the line. Lines that do not match are skipped. The input can be one or more files, or the output of another command sent through a pipe (`|`).

The pattern can be plain text, such as `error`, or a regular expression. A regular expression is a pattern with special characters, for example `^` for "start of the line" and `$` for "end of the line". The name `grep` comes from "global regular expression print".

By default, the search is case sensitive. When you search several files, `grep` puts the file name in front of each matching line.

## Syntax

```bash
grep [OPTIONS] PATTERN [FILE...]
```

- `OPTIONS` change how `grep` matches and what it prints.
- `PATTERN` is the text or regular expression to search for. Put it in quotes if it contains spaces or special characters.
- `FILE` is one or more files to search. If you leave it out, `grep` reads from standard input (for example, from a pipe).

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-i` | `--ignore-case` | Ignores upper and lower case |
| `-v` | `--invert-match` | Prints the lines that do not match |
| `-n` | `--line-number` | Puts the line number in front of each match |
| `-c` | `--count` | Prints the number of matching lines instead of the lines |
| `-r` | `--recursive` | Searches all files in a directory and its subdirectories |
| `-l` | `--files-with-matches` | Prints only the names of the files that contain a match |
| `-w` | `--word-regexp` | Matches whole words only |
| `-E` | `--extended-regexp` | Uses extended regular expressions, so special characters such as `+` and `?` work without a backslash |
| `-F` | `--fixed-strings` | Treats the pattern as plain text, not as a regular expression |
| `-o` | `--only-matching` | Prints only the part of the line that matches |
| `-A N` | `--after-context=N` | Also prints `N` lines after each match |
| `-B N` | `--before-context=N` | Also prints `N` lines before each match |

## Examples

The examples use this log file, `app.log`:

```text
2024-03-03 10:15:02 INFO Server started on port 8080
2024-03-03 10:15:09 WARNING Disk usage at 85%
2024-03-03 10:16:44 ERROR Could not connect to database
2024-03-03 10:16:45 INFO Retrying connection
2024-03-03 10:16:50 error Timeout while reading config
2024-03-03 10:17:01 INFO Connected to database
```

### 1. Search a file for a word

```bash
grep ERROR app.log
```

Example output:

```text
2024-03-03 10:16:44 ERROR Could not connect to database
```

### 2. Ignore upper and lower case

```bash
grep -i error app.log
```

Example output:

```text
2024-03-03 10:16:44 ERROR Could not connect to database
2024-03-03 10:16:50 error Timeout while reading config
```

### 3. Show line numbers and count matches

```bash
grep -n INFO app.log
```

Example output:

```text
1:2024-03-03 10:15:02 INFO Server started on port 8080
4:2024-03-03 10:16:45 INFO Retrying connection
6:2024-03-03 10:17:01 INFO Connected to database
```

To get only the number of matching lines, use `grep -c INFO app.log`. It prints `3`.

### 4. Search for several words

```bash
grep -E "ERROR|WARNING" app.log
```

Example output:

```text
2024-03-03 10:15:09 WARNING Disk usage at 85%
2024-03-03 10:16:44 ERROR Could not connect to database
```

The `|` means "or". It needs `-E`.

### 5. Search all files in a directory

```bash
grep -rn TODO ~/projects/site
```

Example output:

```text
/home/alex/projects/site/src/main.py:2:# TODO: add logging
/home/alex/projects/site/src/utils.py:2:    pass  # TODO: write tests
```

Add `-l` to see only the file names.

### 6. Hide comments and empty lines

`^#` matches lines that start with `#`, and `^$` matches empty lines. `-v` keeps the lines that do not match.

```bash
grep -v "^#" /etc/ssh/sshd_config | grep -v "^$"
```

Example output:

```text
Include /etc/ssh/sshd_config.d/*.conf
KbdInteractiveAuthentication no
UsePAM yes
X11Forwarding yes
PrintMotd no
AcceptEnv LANG LC_*
Subsystem	sftp	/usr/lib/openssh/sftp-server
```

This shows only the settings that are active in the file.

### 7. Filter the output of another command

```bash
ps aux | grep nginx
```

Example output:

```text
root      1123  0.0  0.1  55284  1520 ?  Ss  09:12  0:00 nginx: master process /usr/sbin/nginx
www-data  1124  0.0  0.3  55920  5480 ?  S   09:12  0:00 nginx: worker process
alex      2210  0.0  0.0   9212  2304 pts/0  S+  10:20  0:00 grep --color=auto nginx
```

The last line is the `grep` command itself, because its own command line contains `nginx`.

### 8. Show lines around a match

```bash
grep -A 1 ERROR app.log
```

Example output:

```text
2024-03-03 10:16:44 ERROR Could not connect to database
2024-03-03 10:16:45 INFO Retrying connection
```

`-A 1` adds one line after the match. Use `-B` for lines before, and `-C` for lines before and after.

## Tips and common mistakes

- Put the pattern in quotes, especially if it contains spaces, `*`, `$` or `|`. Single quotes (`'...'`) stop the shell from changing anything inside them.
- A dot (`.`) in a pattern means "any character". To search for a real dot, use `-F` or write `\.`, for example `grep '\.txt$'`.
- `grep` returns exit status `0` if it found a match and `1` if it did not. Scripts often use `grep -q` (quiet mode) to check this without printing anything.
- `grep -r` searches every file, including large binary files. Use `--include="*.py"` to search only some file types.
- `egrep` and `fgrep` are old names for `grep -E` and `grep -F`. Some systems print a warning when you use them, so prefer `grep -E` and `grep -F`.

## Try it yourself

1. Find your user in the user list: `grep "^$USER:" /etc/passwd`.
2. Count how many users have Bash as their shell: `grep -c "/bin/bash$" /etc/passwd`.
3. Run `history | grep cd` to find the `cd` commands you typed earlier.

## Going further

- `--include=GLOB` and `--exclude-dir=DIR` limit a recursive search, for example `grep -r --include="*.py" --exclude-dir=.git TODO .`.
- `-P` uses Perl-compatible regular expressions, which support patterns such as `\d` for a digit.
- To follow a log file as it grows, combine `tail -f` with `grep --line-buffered`: `tail -f app.log | grep --line-buffered ERROR`.
- `zgrep` searches compressed `.gz` files, such as old logs in `/var/log`.

## Related commands

- `find`: finds files by name, size or date.
- `sed`: searches and replaces text.
- `awk`: prints and processes columns of text.
- `less`: shows a long file one screen at a time.
- `wc`: counts lines, words and characters.
