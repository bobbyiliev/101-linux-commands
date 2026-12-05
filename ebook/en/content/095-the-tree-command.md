# The `tree` command

The `tree` command shows the files and folders inside a directory as a tree.

## What it does

`tree` lists a directory and everything inside it, including all subdirectories. Each level is indented, and lines connect each file to its parent directory. This makes it easy to see the structure of a project at a glance.

Run `tree` with no arguments to show the current directory. At the end, `tree` prints how many directories and files it found. Like `ls`, it hides files whose names start with a dot (`.`) by default.

`tree` is often not installed by default. Install it with `sudo apt install tree` on Ubuntu and Debian, or `sudo dnf install tree` on Fedora and Red Hat Enterprise Linux.

## Syntax

```bash
tree [OPTIONS] [DIRECTORY...]
```

- `OPTIONS` change what is shown and how deep `tree` goes.
- `DIRECTORY` is the directory to show. If you leave it out, `tree` uses the current directory.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-L LEVEL` | | Goes only `LEVEL` directories deep |
| `-d` | | Shows only directories |
| `-a` | | Shows hidden files too |
| `-f` | | Shows the full path of each file |
| `-h` | | Shows the size of each file in a readable form, such as `4.0K` |
| `-P PATTERN` | | Shows only files that match a wildcard pattern, such as `'*.html'` |
| `-I PATTERN` | | Hides files and directories that match a wildcard pattern |
| | `--dirsfirst` | Lists directories before files |
| | `--prune` | Hides empty directories |
| | `--noreport` | Does not print the count of files and directories at the end |
| `-o FILE` | | Writes the output to `FILE` instead of the screen |
| `-i` | | Does not print the indentation lines |

## Examples

### 1. Show the current directory as a tree

```bash
tree
```

Example output:

```text
.
├── README.md
└── website
    ├── css
    │   └── style.css
    ├── images
    ├── index.html
    └── js
        └── app.js

5 directories, 4 files
```

### 2. Limit the depth

In large directories, the output can be very long. Use `-L` to stop after a number of levels.

```bash
tree -L 2 projects
```

Example output:

```text
projects
├── README.md
└── website
    ├── css
    ├── images
    ├── index.html
    └── js

5 directories, 2 files
```

### 3. Show only directories

```bash
tree -d projects
```

Example output:

```text
projects
└── website
    ├── css
    ├── images
    └── js

5 directories
```

### 4. Show hidden files

```bash
tree -a projects/website
```

Example output:

```text
projects/website
├── .env
├── css
│   └── style.css
├── images
├── index.html
└── js
    └── app.js

4 directories, 4 files
```

### 5. Skip a directory you do not need

Use `-I` to hide directories such as `node_modules` or `.git`. Separate several patterns with `|`, and put them in quotes.

```bash
tree -I 'node_modules|.git'
```

### 6. Show only files of one type

```bash
tree -P '*.html' --prune projects
```

Example output:

```text
projects
└── website
    └── index.html

2 directories, 1 file
```

`--prune` hides the directories that have no matching files.

### 7. Save the tree to a file

```bash
tree -L 2 -o structure.txt
```

This is useful when you want to add the project structure to documentation, such as a `README.md` file.

## Tips and common mistakes

- Running `tree` in `/` or in your home directory can print thousands of lines. Use `-L` to limit the depth, or press `Ctrl+C` to stop it.
- `-P` and `-I` use shell wildcards (`*`, `?`), not regular expressions. Put the pattern in quotes so the shell does not expand it first.
- If the lines look like `|--` and `` `-- `` instead of `├──` and `└──`, your terminal is not set to UTF-8. The structure is the same.

## Try it yourself

1. Run `mkdir -p demo/src demo/docs && touch demo/src/main.py demo/docs/notes.md`, then `tree demo`.
2. Run `tree -d demo` to see only the directories.
3. Run `tree -L 1 /etc | head -20` to look at the top of a system directory.

## Going further

- `tree --du -h` shows the total size of each directory, based on its contents.
- `tree -J` prints the tree as JSON, and `tree -X` prints it as XML. Scripts can read these formats.
- `tree --gitignore` hides files listed in `.gitignore` files.
- `tree -D` shows the date each file was last changed.

## Related commands

- `ls`: lists the files in one directory. `ls -R` lists subdirectories too, without the tree lines.
- `find`: searches for files in a directory tree.
- `du`: shows how much disk space files and directories use.
- `mkdir`: creates directories.
