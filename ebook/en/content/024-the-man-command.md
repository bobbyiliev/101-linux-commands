# The `man` command

The `man` command shows the manual page (the built-in documentation) of a command, a file format or a system function.

## What it does

Most Linux commands come with a manual page, or man page. It describes what the command does, its options, and often gives examples. Run `man` with the name of a command to read its page, for example `man ls`.

The page opens in a pager, usually `less`. A pager shows long text one screen at a time. You scroll with the arrow keys and press `q` to quit and return to the terminal.

These keys work in the `less` pager:

| Key | What it does |
|:---|:---|
| `Space` or `Page Down` | Next screen |
| `b` or `Page Up` | Previous screen |
| `/word` | Searches forward for `word`. Press `Enter` to start |
| `n` | Goes to the next match |
| `g` / `G` | Goes to the start / end of the page |
| `h` | Shows help for all keys |
| `q` | Quits |

The manual is split into numbered sections. The same name can exist in several sections. For example, `passwd` is a command (section 1) and also a file (section 5). If you do not give a section, `man` shows the first page it finds. It searches section 1 first, then section 8, then the others.

| Section | Contents |
|:---|:---|
| 1 | User commands, such as `ls` or `cp` |
| 2 | System calls (functions of the Linux kernel) |
| 3 | Library functions, for programmers |
| 5 | File formats, such as `/etc/passwd` |
| 7 | Overviews and other topics |
| 8 | System administration commands, such as `mount` or `useradd` |

## Syntax

```bash
man [OPTIONS] [SECTION] PAGE...
```

- `OPTIONS` change what `man` does, for example search instead of showing a page.
- `SECTION` is the section number of the manual. It is optional.
- `PAGE` is the name of the command, file or topic.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-k` | `--apropos` | Searches the names and descriptions of all pages for a keyword. Same as `apropos` |
| `-f` | `--whatis` | Shows the one-line description of a page in every section. Same as `whatis` |
| `-a` | `--all` | Shows the pages from all sections, one after the other |
| `-w` | `--where` | Prints the location of the page file instead of showing it |
| `-l` | `--local-file` | Shows a page from a local file instead of from the manual |
| `-K` | `--global-apropos` | Searches for text in the full content of all pages. This is slow |

## Examples

### 1. Read the manual of a command

```bash
man ls
```

Example output:

```text
LS(1)                            User Commands                           LS(1)

NAME
       ls - list directory contents

SYNOPSIS
       ls [OPTION]... [FILE]...

DESCRIPTION
       List  information  about  the FILEs (the current directory by default).
       Sort entries alphabetically if none of -cftuvSUX nor --sort  is  speci-
       fied.
```

Most pages have the same parts: `NAME`, `SYNOPSIS` (how to call the command), `DESCRIPTION`, `OPTIONS`, and often `EXAMPLES` and `SEE ALSO`.

### 2. Open a page from a specific section

```bash
man 5 passwd
```

This shows the page about the `/etc/passwd` file instead of the `passwd` command.

### 3. See which sections have a page

```bash
man -f printf
```

Example output:

```text
printf (1)           - format and print data
printf (3)           - formatted output conversion
```

### 4. Search for a command by keyword

```bash
man -k "list directory"
```

Example output:

```text
dir (1)              - list directory contents
ls (1)               - list directory contents
vdir (1)             - list directory contents
```

### 5. Find where a page is stored

```bash
man -w ls
```

Example output:

```text
/usr/share/man/man1/ls.1.gz
```

## Tips and common mistakes

- If you see `No manual entry for NAME`, the page is not installed, or the name is wrong. Try `man -k NAME` to search for it.
- Built-in shell commands such as `cd` and `export` do not have their own man page. Use `help cd` instead.
- Minimal systems and containers often have no man pages. On Ubuntu, the `unminimize` command installs them again.
- Many commands also have a short summary with `--help`, for example `ls --help`. This is faster when you only need to check an option.
- In man pages, text in `[ ]` is optional, and `...` means you can repeat the item.

## Try it yourself

1. Run `man man` and read the list of sections near the top.
2. Run `man ls`, type `/-h` and press `Enter` to find the `-h` option. Press `n` to go to the next match, then `q` to quit.
3. Run `man -f passwd`, then open both pages with `man 1 passwd` and `man 5 passwd`.

## Going further

- `man -K TEXT` searches the full text of every page, not only the names and descriptions.
- `man -l FILE` shows a man page file that is not installed, for example one inside a project you downloaded.
- Some programs, mainly GNU tools, have longer documentation in the `info` format. Read it with `info coreutils`.
- `sudo mandb` rebuilds the database that `man -k` and `man -f` use.

## Related commands

- `help`: shows help for commands that are built into the Bash shell.
- `apropos`: searches man page names and descriptions. Same as `man -k`.
- `whatis`: shows the one-line description of a command. Same as `man -f`.
- `info`: shows the GNU documentation of a command.
- `less`: the pager that `man` uses to show pages.
