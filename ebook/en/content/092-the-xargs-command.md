# The `xargs` command

The `xargs` command reads items from standard input and runs a command with those items as arguments.

## What it does

Some commands read their input from a pipe, for example `grep` or `sort`. Other commands, such as `rm`, `cp` or `mkdir`, ignore standard input and only use the arguments you type after them. `xargs` connects the two. It reads a list of items from standard input and adds them to the end of a command as arguments, then runs that command.

For example, `find` prints a list of file names. With `find ... | xargs rm`, `xargs` turns that list into `rm file1 file2 file3` and runs it.

By default, `xargs` splits the input at spaces, tabs and newlines. It puts as many items as possible on one command line, so the command usually runs only once. If you give no command, `xargs` uses `echo`.

## Syntax

```bash
xargs [OPTIONS] [COMMAND [INITIAL-ARGUMENTS]]
```

- `OPTIONS` change how the input is split and how the command is run.
- `COMMAND` is the command to run. The default is `echo`.
- `INITIAL-ARGUMENTS` are arguments that always come before the items from the input.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-0` | `--null` | Splits the input at NUL characters instead of spaces. Use it with `find -print0` |
| `-d DELIM` | `--delimiter=DELIM` | Splits the input at the character `DELIM`, for example `-d '\n'` for one item per line |
| `-n NUM` | `--max-args=NUM` | Passes at most `NUM` items to each run of the command |
| `-I STRING` | | Runs the command once per input line and replaces `STRING` with the line |
| `-t` | `--verbose` | Prints each command before it runs |
| `-p` | `--interactive` | Asks you before it runs each command |
| `-r` | `--no-run-if-empty` | Does not run the command if the input is empty |
| `-a FILE` | `--arg-file=FILE` | Reads the items from `FILE` instead of standard input |
| `-P NUM` | `--max-procs=NUM` | Runs up to `NUM` commands at the same time |

## Examples

### 1. Turn input into arguments

```bash
echo "one two three" | xargs echo
```

Example output:

```text
one two three
```

`xargs` reads the three words and runs `echo one two three`.

### 2. Run the command once for each item

```bash
echo "one two three" | xargs -n 1 echo
```

Example output:

```text
one
two
three
```

With `-n 1`, `xargs` runs `echo` three times, with one word each time.

### 3. Delete files found by `find`

```bash
find . -name "*.log" | xargs -t rm
```

Example output:

```text
rm ./app.log ./old.log
```

`-t` prints the command before it runs, so you can see what `xargs` does. Check the list with `find` alone before you delete anything.

### 4. Handle file names with spaces

```bash
find . -name "*.txt" -print0 | xargs -0 ls -l
```

Example output:

```text
-rw-r--r-- 1 alex alex  0 Mar  3 10:32 ./my file.txt
-rw-r--r-- 1 alex alex 18 Mar  3 10:32 ./notes.txt
-rw-r--r-- 1 alex alex  0 Mar  3 10:32 ./report.txt
```

`find -print0` ends each name with a NUL character, and `xargs -0` splits only at that character. Without them, `xargs` splits `my file.txt` into `my` and `file.txt`, and `ls` reports that it cannot find them.

### 5. Place the item inside the command

```bash
printf "report.txt\nnotes.txt\n" | xargs -I {} cp {} {}.bak
```

With `-I {}`, `xargs` runs the command once for each line and replaces every `{}` with that line. Here it runs `cp report.txt report.txt.bak` and `cp notes.txt notes.txt.bak`.

### 6. Search inside many files

```bash
find . -name "*.txt" -print0 | xargs -0 grep -l "TODO"
```

Example output:

```text
./todo.txt
```

`grep -l` prints the names of the files that contain the word `TODO`.

### 7. Make a list on one line

```bash
cut -d: -f1 /etc/passwd | head -n 5 | xargs
```

Example output:

```text
root daemon bin sys sync
```

This prints the first five user names from `/etc/passwd` on a single line. With no command, `xargs` uses `echo`.

## Tips and common mistakes

- Always use `find -print0 | xargs -0` when file names can contain spaces, quotes or new lines.
- If the input is empty, GNU `xargs` still runs the command once without items. For example, `rm` then prints an error. Add `-r` to skip the command when there is no input.
- Test a command before it changes files. Put `echo` in front, as in `xargs echo rm`, to see what would run. You can also use `-p` to confirm each command.
- `find` has its own options for many of these jobs, for example `find . -name "*.log" -delete` or `find . -name "*.txt" -exec grep -l TODO {} +`.
- To run a command with `sudo`, put `sudo` after `xargs`: `... | xargs sudo rm`.

## Try it yourself

1. Run `seq 1 6 | xargs -n 2` and see how the numbers are grouped.
2. Create a few empty files with `echo "a.txt b.txt c.txt" | xargs touch`, then list them with `ls`.
3. Run `ls *.txt | xargs -t wc -l` to count the lines of each file and see the command `xargs` runs.

## Going further

- `-P 4` runs up to four commands at the same time. With `-n` or `-I`, this can speed up slow tasks such as compressing many files: `find . -name "*.log" -print0 | xargs -0 -n 1 -P 4 gzip`.
- `-L 1` passes one input line at a time, even if it contains spaces.
- `xargs --show-limits` shows the maximum length of a command line on your system.

## Related commands

- `find`: searches for files and prints their names.
- `grep`: searches for text in files.
- `parallel`: GNU Parallel runs commands in parallel with more options than `xargs -P`. It is not installed by default.
- `tee`: copies its input to files and to standard output.
