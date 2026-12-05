# The `dir` command

The `dir` command lists the files and folders in a directory, in columns.

## What it does

`dir` is part of GNU coreutils, the same package as `ls`. It accepts the same options as `ls`. Run `dir` with no arguments to list the current directory.

The difference is in the default output format. `dir` always prints names in columns, even when you send the output to a file or another command. It also writes special characters with a backslash, so a space in a name appears as `\ `. The `ls` command changes its format depending on where the output goes, and uses quotes for special names in the terminal.

Most people use `ls` in daily work. `dir` is useful when you want the same column layout every time, and it can be familiar to people who come from Windows.

## Syntax

```bash
dir [OPTIONS] [PATH...]
```

- `OPTIONS` change what is shown and how it is sorted. You can combine short options, for example `dir -lah`.
- `PATH` is the file or directory to list. If you leave it out, `dir` lists the current directory.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-l` | | Shows one entry per line with permissions, owner, size and date (long format) |
| `-a` | `--all` | Shows hidden files, which are files whose names start with `.` |
| `-A` | `--almost-all` | Like `-a`, but leaves out `.` (this directory) and `..` (the parent directory) |
| `-h` | `--human-readable` | Shows sizes as `4.0K` or `12M` instead of bytes. Use it with `-l` or `-s` |
| `-s` | `--size` | Shows how many blocks each file uses on the disk |
| `-F` | `--classify` | Adds a symbol to each name to show its type, for example `/` for a directory |
| `-R` | `--recursive` | Also lists everything inside the subdirectories |
| `-S` | | Sorts by size, largest first |
| `-t` | | Sorts by modification time, newest first |
| `-r` | `--reverse` | Reverses the sort order |
| `-d` | `--directory` | Shows the directory itself instead of its contents |
| | `--group-directories-first` | Lists directories before files |

## Examples

### 1. List the current directory

```bash
dir
```

Example output:

```text
My\ Notes.txt  Photos  report.pdf
```

The space in `My Notes.txt` is shown as `\ `.

### 2. Show hidden files

```bash
dir -a
```

Example output:

```text
.  ..  .bash_logout  .bashrc  .profile  Documents  projects
```

### 3. Show details about each file

```bash
dir -lh
```

Example output:

```text
total 8.0K
-rw-r--r-- 1 alex alex  220 Mar  3 09:58 My\ Notes.txt
drwxr-xr-x 2 alex alex 4.0K Mar  3 10:15 Photos
-rw-r--r-- 1 alex alex 1.2K Mar  2 17:40 report.pdf
```

The columns are the same as in `ls -l`: permissions, number of links, owner, group, size, date and name.

### 4. Show the type of each entry

```bash
dir -F
```

Example output:

```text
My\ Notes.txt  Photos/  report.pdf
```

The `/` after `Photos` shows that it is a directory.

### 5. List another directory, directories first

```bash
dir --group-directories-first /etc/ssh
```

### 6. Compare `dir` and `ls` in a pipe

When the output goes to another command, `ls` prints one name per line. `dir` keeps the columns.

```bash
ls | cat
dir | cat
```

Example output:

```text
My Notes.txt
Photos
report.pdf
My\ Notes.txt  Photos  report.pdf
```

## Tips and common mistakes

- `dir` does not use colors by default. Add `--color=auto` if you want them.
- Every option in the `ls` chapter also works with `dir`.
- `dir` is the same as `ls -C -b`. If you prefer `ls`, you can get the same output with that command.

## Try it yourself

1. Run `dir` and then `ls` in your home directory, and compare the output.
2. Create a file with a space in its name with `touch "test file.txt"`, then run `dir`. Remove it afterwards with `rm "test file.txt"`.
3. Run `dir -lhS /var/log` to see the largest log files first.

## Related commands

- `ls`: lists files, and is the command most people use.
- `vdir`: lists files in long format, like `ls -l -b`.
- `tree`: shows directories and files as a tree.
- `stat`: shows detailed information about one file.
