# The `find` command

The `find` command searches a directory tree for files and directories that match conditions such as name, type, size or age.

## What it does

`find` starts in the directory you give it and goes through every subdirectory below it. For each file it finds, it checks your conditions (called tests), such as "the name ends in `.log`" or "the file is larger than 100 MB". It prints the path of every file that matches all the tests.

If you run `find` with no arguments, it lists every file and directory below the current directory. Unlike `locate`, `find` looks at the disk each time you run it, so the results are always up to date. On large directories this can take some time.

`find` can also act on the files it finds. It can delete them or run another command on each one.

## Syntax

```bash
find [PATH...] [TESTS] [ACTIONS]
```

- `PATH` is the directory where the search starts. If you leave it out, `find` uses the current directory (`.`).
- `TESTS` are conditions, such as `-name "*.txt"` or `-type d`. When you give several tests, a file must match all of them.
- `ACTIONS` say what to do with each match. The default action is `-print`, which prints the path.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-name PATTERN` | | Matches file names against `PATTERN`. Wildcards such as `*` are allowed |
| `-iname PATTERN` | | Like `-name`, but ignores upper and lower case |
| `-type TYPE` | | Matches a type of entry: `f` for a regular file, `d` for a directory, `l` for a symbolic link |
| `-size N` | | Matches files of size `N`. Use `k`, `M` or `G` for units, `+` for "more than" and `-` for "less than" |
| `-mtime N` | | Matches files changed `N` days ago. `-7` means "less than 7 days ago", `+7` means "more than 7 days ago" |
| `-mmin N` | | Like `-mtime`, but counts minutes |
| `-empty` | | Matches empty files and empty directories |
| `-user NAME` | | Matches files owned by the user `NAME` |
| `-perm MODE` | | Matches files with the permissions `MODE`, for example `644` |
| `-maxdepth N` | | Goes at most `N` levels below the starting directory |
| `-delete` | | Deletes each file that matches |
| `-exec COMMAND {} \;` | | Runs `COMMAND` on each match. `{}` is replaced by the path of the file |

## Examples

The examples use a small project directory with this content:

```text
.
./docs
./docs/README.txt
./docs/guide.TXT
./src
./src/main.py
./src/utils.py
./logs
./logs/app.log
./logs/old.log
./empty
./notes.txt
```

### 1. Find files by name

```bash
find . -name "*.txt"
```

Example output:

```text
./docs/README.txt
./notes.txt
```

Put the pattern in quotes. Without quotes, the shell may replace `*.txt` with the names in the current directory before `find` runs.

### 2. Ignore upper and lower case

```bash
find . -iname "*.txt"
```

Example output:

```text
./docs/README.txt
./docs/guide.TXT
./notes.txt
```

### 3. Find only directories

```bash
find . -type d
```

Example output:

```text
.
./docs
./src
./logs
./empty
```

Use `-type f` to find only regular files.

### 4. Find large files

This finds files larger than 100 MB anywhere on the system. `sudo` lets `find` read directories that belong to other users.

```bash
sudo find / -type f -size +100M
```

Use `-size -10k` for files smaller than 10 KB.

### 5. Find files by age

```bash
find /var/log -name "*.log" -mtime -2
```

This shows `.log` files under `/var/log` that changed in the last 2 days. Use `-mtime +30` for files older than 30 days, and `-mmin -60` for files changed in the last hour.

### 6. Find empty files and directories

```bash
find . -empty
```

Example output:

```text
./src/main.py
./src/utils.py
./logs/old.log
./empty
```

### 7. Run a command on each file

```bash
find . -name "*.log" -exec ls -lh {} \;
```

Example output:

```text
-rw-r--r-- 1 alex alex 2.0M Mar  3 10:32 ./logs/app.log
-rw-r--r-- 1 alex alex    0 Feb 22 10:32 ./logs/old.log
```

`find` replaces `{}` with each path it finds. The `\;` marks the end of the command.

### 8. Delete files that match

First run the command without `-delete` to see what it matches:

```bash
find . -name "*.tmp"
```

When the list is correct, add `-delete`:

```bash
find . -name "*.tmp" -delete
```

## Tips and common mistakes

- Always test a search before you add `-delete` or `-exec rm`. There is no undo.
- Put `-delete` at the end of the command. If you put it first, `find` deletes everything below the starting directory before it checks the other tests.
- When you search from `/` as a normal user, you see many `Permission denied` messages. Add `2>/dev/null` to hide them, or use `sudo`.
- `-name` matches only the last part of the path (the file name), not the directories.
- Searching the whole disk is slow. Start from the smallest directory that makes sense, such as your home directory (`~`).

## Try it yourself

1. Find all `.conf` files in `/etc` with `find /etc -name "*.conf" 2>/dev/null`.
2. List only the directories in your home directory, one level deep, with `find ~ -maxdepth 1 -type d`.
3. Find the files in your home directory that changed in the last 60 minutes with `find ~ -type f -mmin -60`.

## Going further

- Use `-o` for "or" and `!` for "not": `find . -name "*.py" -o -name "*.txt"` and `find . -type f ! -name "*.log"`.
- `-exec COMMAND {} +` passes many files to one run of the command, which is faster than `\;`.
- `-newer FILE` matches files that changed after `FILE`.
- `-perm /111` matches files that anyone can run.
- For file names with spaces, combine `find -print0` with `xargs -0`, for example `find . -name "*.tmp" -print0 | xargs -0 rm`.

## Related commands

- `locate`: finds files by name using a prebuilt database, which is faster than `find`.
- `xargs`: builds and runs commands from a list of input.
- `grep`: searches inside files for text.
- `ls`: lists the files in a directory.
- `du`: shows how much disk space files and directories use.
