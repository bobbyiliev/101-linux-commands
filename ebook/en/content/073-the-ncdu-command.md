# The `ncdu` command

The `ncdu` command shows how much disk space directories use in an interactive screen where you can browse and delete files.

## What it does

`ncdu` stands for "NCurses Disk Usage". It does the same job as `du`, but after it scans a directory, it shows the result in a full-screen list. The largest items are at the top. You move through the directories with the arrow keys and can delete files you no longer need.

This makes `ncdu` a good tool when a disk is full and you need to find out quickly what takes up the space.

`ncdu` is often not installed by default. Install it with `sudo apt install ncdu` on Ubuntu and Debian, or `sudo dnf install ncdu` on Fedora. With no arguments, `ncdu` scans the current directory.

Inside `ncdu`, you use these keys:

| Key | What it does |
|:---|:---|
| Up and Down arrows, or `k` and `j` | Moves the selection |
| `Enter` or Right arrow | Opens the selected directory |
| Left arrow or `<` | Goes back to the parent directory |
| `d` | Deletes the selected file or directory (asks first) |
| `n` / `s` | Sorts by name / by size |
| `i` | Shows information about the selected item |
| `r` | Scans the current directory again |
| `?` | Shows the help screen |
| `q` | Quits |

## Syntax

```bash
ncdu [OPTIONS] [DIRECTORY]
```

- `OPTIONS` change how the scan runs and what it skips.
- `DIRECTORY` is the directory to scan. If you leave it out, `ncdu` scans the current directory.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-x` | | Scans only the file system of the given directory. Skips other mounted disks |
| `-r` | | Read-only mode. You cannot delete files |
| `-q` | | Updates the screen less often during the scan. Useful over slow SSH connections |
| `-e` | | Collects extra information, such as owners and modification times |
| `-o FILE` | | Saves the scan result to `FILE` instead of opening the browser |
| `-f FILE` | | Opens a scan result that was saved with `-o` |
| | `--exclude PATTERN` | Skips files that match `PATTERN`. You can use it more than once |
| `-X FILE` | `--exclude-from FILE` | Skips files that match any pattern in `FILE`, one pattern per line |
| | `--exclude-kernfs` | Skips kernel file systems such as `/proc` and `/sys` |
| | `--si` | Shows sizes in powers of 1000 instead of 1024 |
| `-h` | `--help` | Shows a short help message |

## Examples

### 1. Scan the current directory

```bash
ncdu
```

Example output:

```text
ncdu 1.19 ~ Use the arrow keys to navigate, press ? for help
--- /home/alex -------------------------------------------------------------
    2.3 GiB [##########] /Downloads
    1.1 GiB [####      ] /Documents
  412.0 MiB [#         ] /.cache
   48.0 MiB [          ] /Music
   12.0 KiB [          ] /Desktop
    4.0 KiB [          ]  notes.txt
 Total disk usage:   3.9 GiB  Apparent size:   3.8 GiB  Items: 18234
```

Each line shows the size, a bar that compares it to the largest item, and the name. Names that start with `/` are directories. Press `Enter` to open one.

### 2. Scan your home directory

```bash
ncdu ~
```

### 3. Find what fills the root partition

```bash
sudo ncdu -x /
```

`sudo` lets `ncdu` read every directory. `-x` keeps it on the root file system, so it does not scan other disks or `/proc`.

### 4. Browse without the risk of deleting files

```bash
ncdu -r /var/log
```

In read-only mode, the `d` key does nothing. Use this when you only want to look.

### 5. Skip some directories

```bash
ncdu --exclude node_modules --exclude .git ~/projects
```

### 6. Save a scan and open it later

```bash
sudo ncdu -x -o scan.ncdu /
ncdu -f scan.ncdu
```

The first command scans `/` and writes the result to `scan.ncdu`. The second command opens the saved result. This is useful on a busy server: you scan once and browse later without scanning again.

## Tips and common mistakes

- The `d` key deletes files for real. They do not go to a trash folder. Check the name before you confirm, or use `-r` to be safe.
- Without `sudo`, `ncdu` cannot read directories that belong to other users. Their sizes are missing from the totals.
- The first scan of a large disk can take some time. The screen shows the progress while it runs.
- On a remote server, `ncdu` works well over SSH because it runs in the terminal.

## Try it yourself

1. Install `ncdu` and run `ncdu ~`.
2. Open the largest directory with `Enter`, then go back with the Left arrow.
3. Press `?` to read the help screen, then press `q` to quit.

## Going further

- Press `a` in the browser to switch between disk usage and apparent size (the size of the content).
- Press `g` to switch between a bar, a percentage, or both.
- `ncdu -o -` writes the scan result to the standard output, so you can compress it, for example `ncdu -o- / | gzip > scan.gz`.

## Related commands

- `du`: shows disk usage as plain text.
- `df`: shows free space on each file system.
- `rm`: deletes files and directories.
- `find`: finds large files, for example `find ~ -size +500M`.
