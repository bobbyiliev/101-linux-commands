# The `whereis` command

The `whereis` command shows where the program file, the source files and the manual pages of a command are stored.

## What it does

When you give `whereis` the name of a command, it looks in a fixed list of standard directories, such as `/usr/bin`, `/usr/sbin` and `/usr/share/man`. It prints every matching program (binary) file, source file and manual page it finds.

This is useful when you want to know where a program is installed, or whether a manual page exists for it. Because `whereis` only looks in standard directories, it is fast. It does not find programs that are installed in other places, such as your home directory.

With no options, `whereis` shows all three kinds of files. If it finds nothing, it prints only the name followed by a colon.

## Syntax

```bash
whereis [OPTIONS] NAME...
```

- `OPTIONS` limit the search to one kind of file, or change the directories to search.
- `NAME` is the command to look up. You can give several names.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-b` | | Searches only for program (binary) files |
| `-m` | | Searches only for manual pages |
| `-s` | | Searches only for source files |
| `-u` | | Shows only commands that are missing one of the kinds of files |
| `-l` | | Shows the list of directories that `whereis` searches |
| `-B DIRS` | | Searches for program files only in `DIRS`. End the list with `-f` |
| `-M DIRS` | | Searches for manual pages only in `DIRS`. End the list with `-f` |

## Examples

### 1. Find the files of a command

```bash
whereis ls
```

Example output:

```text
ls: /usr/bin/ls /usr/share/man/man1/ls.1.gz
```

The program is `/usr/bin/ls`, and its manual page is `/usr/share/man/man1/ls.1.gz`.

### 2. Look up several commands at once

```bash
whereis bash cp
```

Example output:

```text
bash: /usr/bin/bash /usr/share/man/man1/bash.1.gz
cp: /usr/bin/cp /usr/share/man/man1/cp.1.gz
```

### 3. Show only the program file

```bash
whereis -b ls
```

Example output:

```text
ls: /usr/bin/ls
```

### 4. Show only the manual pages

```bash
whereis -m passwd
```

Example output:

```text
passwd: /usr/share/man/man1/passwd.1.gz /usr/share/man/man5/passwd.5.gz
```

There are two manual pages: one for the `passwd` command (section 1) and one for the `/etc/passwd` file (section 5).

### 5. Check a command that is not installed

```bash
whereis htop
```

Example output:

```text
htop:
```

Nothing after the colon means that `whereis` found no files.

### 6. Search only in one directory

```bash
whereis -B /usr/sbin -f useradd
```

Example output:

```text
useradd: /usr/share/man/man8/useradd.8.gz /usr/sbin/useradd
```

The `-f` option marks the end of the directory list, so `whereis` knows that `useradd` is the name to search for.

## Tips and common mistakes

- `whereis` does not use your `PATH` variable (the list of directories the shell searches for commands). To see which program the shell really runs, use `which` or `type`.
- On minimal systems and containers, manual pages are often not installed, so `whereis` shows only the program file.
- Paths after `-B`, `-M` or `-S` must be full paths that start with `/`.

## Try it yourself

1. Run `whereis bash` and find the path of the program.
2. Run `whereis -m printf`. Look at the section numbers in the file names.
3. Run `whereis -l` to see the directories that `whereis` searches.

## Related commands

- `which`: shows the full path of the program that a command runs.
- `type`: shows how the shell understands a name (program, alias or built-in command).
- `locate`: finds any file by name, using a database.
- `man`: shows the manual page of a command.
