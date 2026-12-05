# The `whatis` command

The `whatis` command shows a one-line description of a command, taken from its manual page.

## What it does

Every manual page starts with a short description of the command. `whatis` prints this description, so you can quickly learn what an unknown command does without opening the full manual.

`whatis` searches only the names of the manual pages. The name must match exactly, but upper and lower case do not matter. If a name has pages in several sections of the manual, `whatis` shows one line for each section. The number in brackets is the section, for example `(1)` for user commands and `(5)` for file formats.

`whatis` reads a database that is built from the installed manual pages. Running `whatis ls` gives the same result as `man -f ls`.

## Syntax

```bash
whatis [OPTIONS] NAME...
```

- `OPTIONS` change how the name is matched.
- `NAME` is the command or manual page to look up. You can give several names.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-w` | `--wildcard` | Allows wildcards such as `*` in the name |
| `-r` | `--regex` | Treats each name as a regular expression |
| `-s LIST` | `--sections=LIST` | Searches only these sections of the manual, for example `1` or `1:8` |
| `-l` | `--long` | Does not cut long lines to the width of the terminal |

## Examples

### 1. Show what a command does

```bash
whatis ls
```

Example output:

```text
ls (1)               - list directory contents
```

### 2. Look up several commands

```bash
whatis cp mv rm
```

Example output:

```text
cp (1)               - copy files and directories
mv (1)               - move (rename) files
rm (1)               - remove files or directories
```

### 3. See a name that is in several sections

```bash
whatis passwd
```

Example output:

```text
passwd (1)           - change user password
passwd (5)           - the password file
```

Section 1 is the `passwd` command. Section 5 is the `/etc/passwd` file. To read the second one, run `man 5 passwd`.

### 4. Search with a wildcard

```bash
whatis -w "ls*"
```

Example output:

```text
ls (1)               - list directory contents
lsattr (1)           - list file attributes on a Linux second extended file system
lsblk (8)            - list block devices
lscpu (1)            - display information about the CPU architecture
```

Put the pattern in quotes, so the shell does not replace `ls*` with file names from the current directory.

### 5. A name with no manual page

```bash
whatis myscript
```

Example output:

```text
myscript: nothing appropriate.
```

## Tips and common mistakes

- If `whatis` says `nothing appropriate` for a command you know is installed, the database may be out of date. Run `sudo mandb` to rebuild it.
- Minimal systems and containers often have no manual pages installed. On Ubuntu, the `unminimize` command installs them again.
- `whatis` needs the exact name. If you do not know the name, search the descriptions with `apropos`.

## Try it yourself

1. Run `whatis whatis`.
2. Run `whatis cat tac head tail` to compare four related commands.
3. Run `whatis printf` and look at the section numbers.

## Related commands

- `apropos`: searches the names and the descriptions of manual pages for a keyword.
- `man`: shows the full manual page of a command.
- `help`: shows help for commands that are built into the Bash shell.
