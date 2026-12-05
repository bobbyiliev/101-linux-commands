# The `du` command

The `du` command shows how much disk space files and directories use.

## What it does

`du` stands for "disk usage". It goes through a directory and all its subdirectories and adds up the size of the files inside. Use it to find out which directories take up the most space when a disk is getting full.

With no arguments, `du` starts in the current directory. It prints one line for every subdirectory, at every level, and a last line for the directory itself. The sizes are in blocks of 1 KiB. Most of the time you want `-h` for readable sizes and `-s` for one total per argument.

## Syntax

```bash
du [OPTIONS] [FILE...]
```

- `OPTIONS` change the units and how much detail is shown.
- `FILE` is a file or directory to measure. You can give several. If you leave it out, `du` measures the current directory.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-h` | `--human-readable` | Shows sizes such as `4.0K`, `12M` or `1.5G` |
| `-s` | `--summarize` | Shows only one total for each argument |
| `-d N` | `--max-depth=N` | Shows directories only up to `N` levels deep |
| `-a` | `--all` | Shows files as well as directories |
| `-c` | `--total` | Adds a `total` line at the end |
| `-x` | `--one-file-system` | Skips directories that are on other file systems |
| | `--exclude=PATTERN` | Skips files and directories whose names match `PATTERN` |
| | `--apparent-size` | Shows the size of the content instead of the space used on disk |
| `-k` | | Shows sizes in kibibytes |
| `-m` | | Shows sizes in mebibytes |
| | `--time` | Shows the time of the last change in each directory |

## Examples

### 1. Show the size of one directory

```bash
du -sh ~/Downloads
```

Example output:

```text
2.3G	/home/alex/Downloads
```

`-s` prints one total, and `-h` makes the size readable.

### 2. Show the size of each item in a directory

```bash
du -sh ~/*
```

Example output:

```text
12K	/home/alex/Desktop
1.1G	/home/alex/Documents
2.3G	/home/alex/Downloads
48M	/home/alex/Music
4.0K	/home/alex/notes.txt
```

The shell replaces `~/*` with every file and directory in your home directory. Hidden items, whose names start with a dot, are not included.

### 3. Find the largest directories

```bash
du -h --max-depth=1 /var | sort -h
```

Example output:

```text
4.0K	/var/mail
16K	/var/opt
2.4M	/var/backups
96M	/var/log
1.2G	/var/cache
3.8G	/var/lib
5.1G	/var
```

`sort -h` sorts readable sizes correctly, so the largest directory is at the bottom. The last line is the total for `/var`. Some directories in `/var` can only be read by root. Add `sudo` to count them too.

### 4. Show the ten largest items

```bash
du -ah ~/Documents | sort -rh | head -n 10
```

`-a` includes files, `sort -rh` puts the largest first, and `head -n 10` keeps the first ten lines.

### 5. Add up several files

```bash
du -ch *.log
```

Example output:

```text
40K	access.log
128K	app.log
2.1M	error.log
2.3M	total
```

The `-c` option adds the `total` line at the end.

### 6. Skip some directories

```bash
du -sh --exclude=node_modules ~/projects/website
```

This measures the project without the `node_modules` directory. You can use `--exclude` more than once.

### 7. Stay on one file system

```bash
sudo du -xh --max-depth=1 / | sort -h
```

`-x` skips other file systems, such as `/proc` or a mounted USB disk. Use it when you check what fills the root partition.

## Tips and common mistakes

- `du` and `df` can show different numbers. `df` reports the whole file system, while `du` counts only the files it can read. Files that you have no permission to read are skipped, with a `Permission denied` message. Run `du` with `sudo` to count everything.
- On a large directory, such as `/`, `du` can take a long time. Start with `--max-depth=1` and go deeper only where the space is.
- `du` shows the space a file uses on the disk, which is usually a little more than its content. Use `--apparent-size` to see the content size.
- To hide the `Permission denied` messages, add `2>/dev/null` at the end of the command.

## Try it yourself

1. Run `du -sh ~` to see how much space your home directory uses.
2. Run `du -h --max-depth=1 ~ | sort -h` and find the largest directory.
3. Run `du -sh ~/.cache`. This directory often grows large over time.

## Going further

- `du --inodes` counts files instead of space. This helps when a file system runs out of inodes.
- `du -t 100M` (`--threshold=100M`) shows only entries of 100 MiB or more.
- For an interactive view where you can move through directories and delete files, use `ncdu`.

## Related commands

- `df`: shows free space on each file system.
- `ncdu`: shows disk usage in an interactive screen.
- `ls`: lists files. `ls -lhS` sorts files by size.
- `sort`: sorts lines. `sort -h` sorts readable sizes such as `2.3G`.
- `find`: finds files, for example `find / -size +1G` finds files larger than 1 GiB.
