# The `locate` command

The `locate` command finds files by name, using a database of all the file paths on the system.

## What it does

`locate` does not search the disk. It searches a database (an index) that contains the path of every file on the system. This makes it much faster than `find`, even when you search the whole system.

The database is created by the `updatedb` command. Most systems run `updatedb` once a day. Files you created after the last update do not appear in the results, and files you deleted may still appear. Run `sudo updatedb` to update the database by hand.

By default, `locate` prints every path that contains the text you give it, anywhere in the path. It only shows files that your user has permission to see.

On Ubuntu 24.04 and recent Fedora, `locate` is provided by the `plocate` package. If the command is missing, install it with `sudo apt install plocate` on Ubuntu and Debian, or `sudo dnf install plocate` on Fedora.

## Syntax

```bash
locate [OPTIONS] PATTERN...
```

- `OPTIONS` change how the pattern is matched and what is printed.
- `PATTERN` is the text to search for. If the pattern contains wildcards such as `*`, it must match the whole path. If you give several patterns, `locate` shows paths that match any of them.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-i` | `--ignore-case` | Ignores upper and lower case |
| `-c` | `--count` | Prints the number of matches instead of the paths |
| `-l N` | `--limit N` | Stops after `N` matches |
| `-b` | `--basename` | Matches only the file name, not the directories in the path |
| `-r` | `--regexp` | Treats the pattern as a basic regular expression |
| | `--regex` | Treats the pattern as an extended regular expression |
| `-d DBPATH` | `--database DBPATH` | Searches the database `DBPATH` instead of the default one |
| `-0` | `--null` | Separates results with a NUL character instead of a new line |

## Examples

### 1. Find a file by name

```bash
locate .bashrc
```

Example output:

```text
/etc/bash.bashrc
/etc/skel/.bashrc
/home/alex/.bashrc
/usr/share/base-files/dot.bashrc
/usr/share/doc/adduser/examples/adduser.local.conf.examples/skel/dot.bashrc
```

`/root/.bashrc` is not in the list, because a normal user cannot read the `/root` directory.

### 2. Update the database

If a new file does not appear, update the database first.

```bash
sudo updatedb
```

This can take a few seconds to a few minutes, depending on how many files you have.

### 3. Ignore upper and lower case

```bash
locate -i readme
```

Example output:

```text
/etc/alternatives/README
/etc/sudoers.d/README
/home/alex/projects/site/readme.md
/usr/share/doc/python3/README.Debian
```

### 4. Count the matches

```bash
locate -c .bashrc
```

Example output:

```text
5
```

### 5. Show only the first few results

```bash
locate -l 3 "*.conf"
```

Example output:

```text
/etc/adduser.conf
/etc/ca-certificates.conf
/etc/debconf.conf
```

The pattern is in quotes so the shell passes `*` to `locate` instead of replacing it.

### 6. Search with a regular expression

This finds all `.mp4` and `.avi` files.

```bash
locate -i --regex '\.(mp4|avi)$'
```

The `$` means "at the end of the path". Without it, `locate` also shows paths that only contain `.mp4` somewhere in the middle.

## Tips and common mistakes

- If `locate` finds nothing for a file you know exists, the database is probably out of date. Run `sudo updatedb`.
- If `locate` shows a file that no longer exists, the database is also out of date.
- Long results are easier to read with a pager: `locate .conf | less`.
- `locate` only matches names. To search by size, date or type, use `find`.

## Try it yourself

1. Run `locate passwd` and look at the results.
2. Create a file with `touch ~/locate-test.txt` and run `locate locate-test.txt`. It finds nothing.
3. Run `sudo updatedb`, then `locate locate-test.txt` again. Now it finds the file. Remove it with `rm ~/locate-test.txt`.

## Going further

- The database is stored in `/var/lib/plocate/plocate.db`.
- The file `/etc/updatedb.conf` lists directories that `updatedb` skips, such as `/tmp`. Files in those directories never appear in the results.
- To find files with an exact name, match the whole path with a wildcard: `locate '*/passwd'` shows `/etc/passwd` and `/usr/bin/passwd`, but not `/usr/bin/gpasswd`.

## Related commands

- `find`: searches the disk directly, by name, size, date and more.
- `updatedb`: creates or updates the database that `locate` uses.
- `whereis`: finds the program, source and manual files of a command.
- `which`: shows the full path of a command.
