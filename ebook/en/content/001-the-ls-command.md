# The `ls` command

The `ls` command lists the files and folders in a directory.

## What it does

When you open a terminal, you are always inside a directory. Run `ls` to see what is in it. You can also give `ls` the path of another directory, and it lists that directory instead.

By default, `ls` shows only the names, sorted alphabetically, and hides files whose names start with a dot (`.`). Options let you show hidden files, file sizes, owners, permissions and dates.

## Syntax

```bash
ls [OPTIONS] [PATH...]
```

- `OPTIONS` change what is shown and how it is sorted. You can combine short options, for example `ls -lah`.
- `PATH` is the file or directory to list. If you leave it out, `ls` lists the current directory.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-l` | | Shows one entry per line with permissions, owner, size and date (long format) |
| `-a` | `--all` | Shows hidden files, which are files whose names start with `.` |
| `-A` | `--almost-all` | Like `-a`, but leaves out `.` (this directory) and `..` (the parent directory) |
| `-h` | `--human-readable` | Shows sizes as `4.0K`, `12M` or `1.5G` instead of bytes. Use it with `-l` |
| `-t` | | Sorts by modification time, newest first |
| `-S` | | Sorts by size, largest first |
| `-r` | `--reverse` | Reverses the sort order |
| `-R` | `--recursive` | Also lists everything inside the subdirectories |
| `-d` | `--directory` | Shows the directory itself instead of its contents |
| `-1` | | Shows one name per line |
| `-F` | `--classify` | Adds a symbol to each name to show its type, for example `/` for a directory |

## Examples

### 1. List the current directory

```bash
ls
```

Example output:

```text
Desktop  Documents  Downloads  notes.txt  script.sh
```

### 2. List another directory

Give `ls` a path to see what is inside it without moving there.

```bash
ls /etc/ssh
```

### 3. Show details about each file

The `-l` option shows the long format, and `-h` makes the sizes easier to read.

```bash
ls -lh
```

Example output:

```text
total 12K
drwxr-xr-x 2 alex alex 4.0K Mar  3 10:15 Documents
-rw-r--r-- 1 alex alex  220 Mar  3 09:58 notes.txt
-rwxr-xr-x 1 alex alex 1.2K Mar  2 17:40 script.sh
```

Each line shows, from left to right:

1. The file type and permissions. A `d` at the start means a directory, and `-` means a regular file.
2. The number of links to the file.
3. The owner and the group.
4. The size.
5. The date and time of the last change.
6. The name.

### 4. Show hidden files

Configuration files such as `.bashrc` start with a dot, so `ls` hides them. Add `-a` to show them.

```bash
ls -a
```

Example output:

```text
.  ..  .bashrc  .profile  Documents  notes.txt
```

### 5. Show the newest files first

```bash
ls -lt
```

This is useful when you want to find the file you changed most recently, such as a log file or a download.

### 6. Find the largest files

```bash
ls -lhS
```

### 7. List only some files with a wildcard

The shell replaces `*.txt` with every name that ends in `.txt` before `ls` runs.

```bash
ls -l *.txt
```

### 8. Show only the subdirectories

```bash
ls -d */
```

## Tips and common mistakes

- Linux file names are case sensitive. `ls documents` and `ls Documents` are two different paths.
- If a name contains spaces, put it in quotes: `ls "My Files"`.
- `ls -l` shows the size of a directory entry (usually `4.0K`), not the size of everything inside it. Use `du -sh DIRECTORY` to see how much space a directory uses.
- Many systems define the alias `ll` for `ls -l` or `ls -alF`. Run `alias ll` to check what it does on your system.

## Try it yourself

1. List your home directory with `ls ~`.
2. Run `ls -la ~` and find a file that starts with a dot.
3. Use `ls -lt` in a directory with several files, then change one file with `touch FILENAME` and run `ls -lt` again. The file you touched is now at the top.

## Going further

- `ls --group-directories-first` lists directories before files.
- `ls -i` shows the inode number of each file. You need this when working with hard links.
- On systems with SELinux, such as Fedora and Red Hat Enterprise Linux, `ls -Z` shows the security context of each file.
- To always use the same options, add an alias to your `~/.bashrc` file, for example `alias ls='ls --color=auto -F'`.
- [The ls command](https://devdojo.com/tnylea/ls-command) is an interactive tutorial on DevDojo.

## Related commands

- `cd`: moves to another directory.
- `pwd`: shows which directory you are in.
- `tree`: shows directories and files as a tree.
- `du`: shows how much disk space files and directories use.
- `stat`: shows detailed information about one file.
