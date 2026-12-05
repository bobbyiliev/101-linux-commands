# The `apropos` command

The `apropos` command searches the names and short descriptions of all manual pages for a keyword.

## What it does

Sometimes you know what you want to do, but not the name of the command. For example, you want to copy files or compress a folder. `apropos` helps in this case. You give it a keyword, and it lists every manual page whose name or one-line description contains that keyword.

Each result shows the page name, the section number in brackets and the description. The section tells you the kind of page. Section 1 is for user commands, section 5 for file formats, and section 8 for system administration commands.

By default, the search ignores upper and lower case, and the keyword can appear anywhere in a word. `apropos` gives the same results as `man -k`. It reads a database that is built from the installed manual pages.

## Syntax

```bash
apropos [OPTIONS] KEYWORD...
```

- `OPTIONS` change how the keyword is matched.
- `KEYWORD` is the word to search for. If you give several keywords, `apropos` shows pages that match any of them. Use `-a` to show only pages that match all of them.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-a` | `--and` | Shows only pages that match all the keywords |
| `-e` | `--exact` | Matches the keyword as a whole word only |
| `-s LIST` | `--sections=LIST` | Searches only these sections of the manual, for example `1` or `1:8` |
| `-r` | `--regex` | Treats each keyword as a regular expression. This is the default |
| `-w` | `--wildcard` | Allows wildcards such as `*` in the keyword |
| `-l` | `--long` | Does not cut long lines to the width of the terminal |

## Examples

### 1. Search by keyword

```bash
apropos compress
```

Example output:

```text
bzip2 (1)            - a block-sorting file compressor, v1.0.8
gzip (1)             - compress or expand files
unzip (1)            - list, test and extract compressed files in a ZIP archive
xz (1)               - Compress or decompress .xz and .lzma files
zip (1)              - package and compress (archive) files
```

The output is shortened here. The full list is longer and depends on which programs are installed.

### 2. Search only user commands

Many results come from programming libraries. Use `-s 1` to show only commands from section 1.

```bash
apropos -s 1 copy
```

Example output:

```text
cp (1)               - copy files and directories
cpio (1)             - copy files to and from archives
dd (1)               - convert and copy a file
install (1)          - copy files and set attributes
scp (1)              - OpenSSH secure file copy
```

### 3. Match all keywords

```bash
apropos -a list directory
```

Example output:

```text
dir (1)              - list directory contents
ls (1)               - list directory contents
vdir (1)             - list directory contents
```

Without `-a`, you get every page that contains "list" or "directory", which is a much longer list.

### 4. Match whole words only

```bash
apropos -e -s 8 mount
```

Example output:

```text
mount (8)            - mount a filesystem
switch_root (8)      - switch to another filesystem as the root of the mount tree
```

Without `-e`, the keyword `mount` also matches longer words such as `umount` and `mountpoint`.

### 5. Find pages that start with a word

The keyword is a regular expression, so `^` means "at the start". `apropos` checks the start of the page name and the start of the description.

```bash
apropos -s 8 '^user'
```

Example output:

```text
useradd (8)          - create a new user or update default new user information
userdel (8)          - delete a user account and related files
usermod (8)          - modify a user account
```

### 6. Count the results

```bash
apropos network | wc -l
```

Example output:

```text
42
```

## Tips and common mistakes

- If `apropos` prints `nothing appropriate` for every keyword, the manual database is missing or out of date. Run `sudo mandb` to rebuild it.
- Minimal systems and containers often have no manual pages installed. On Ubuntu, the `unminimize` command installs them again.
- If a search gives too many results, add `-s 1` or `-s 8`, or use `-a` with a second keyword.
- If a search gives no results, try a different word, such as `remove` instead of `delete`.

## Try it yourself

1. Run `apropos -s 1 editor` to see which text editors are installed.
2. Run `apropos -a user password` and look at the section numbers.
3. Run `apropos time`, then `apropos -e time`, and compare how many lines each prints.

## Related commands

- `man`: shows the full manual page of a command. `man -k` gives the same results as `apropos`.
- `whatis`: shows the one-line description of a command when you know its exact name.
- `mandb`: builds the database that `apropos` and `whatis` read.
- `which`: shows the full path of a command.
