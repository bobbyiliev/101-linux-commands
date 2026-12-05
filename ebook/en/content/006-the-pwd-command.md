# The `pwd` command

The `pwd` command prints the full path of the directory you are in.

## What it does

The name `pwd` stands for "print working directory". The working directory is the directory your terminal is in right now. Commands such as `ls` and `touch` work there unless you give them another path.

`pwd` prints the absolute path, which starts at the root directory `/`. Use it when you are not sure where you are, for example after several `cd` commands.

Bash has its own built-in `pwd`, and there is also a program at `/bin/pwd`. When you type `pwd`, the shell uses the built-in version. Both print the same path in normal use.

## Syntax

```bash
pwd [OPTIONS]
```

- `OPTIONS` control how `pwd` handles symbolic links (shortcuts to other directories). With no options, the built-in `pwd` behaves as if you used `-L`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-L` | `--logical` | Prints the path as you reached it, including symbolic links. This is the default in Bash |
| `-P` | `--physical` | Prints the real path, with all symbolic links resolved |

The long forms work with `/bin/pwd`. The Bash built-in accepts only `-L` and `-P`.

## Examples

### 1. Show the current directory

```bash
pwd
```

Example output:

```text
/home/alex
```

### 2. Check where you are after moving

```bash
cd Documents/Projects
pwd
```

Example output:

```text
/home/alex/Documents/Projects
```

### 3. Use the `$PWD` variable

The shell stores the current directory in the variable `$PWD`.

```bash
echo $PWD
```

Example output:

```text
/home/alex
```

This is useful in scripts, for example `cp report.txt "$PWD/backup/"`.

### 4. Show the real path behind a symbolic link

In this example, `/tmp/logs` is a symbolic link to `/var/log`.

```bash
cd /tmp/logs
pwd
pwd -P
```

Example output:

```text
/tmp/logs
/var/log
```

`pwd` shows the path you used. `pwd -P` shows where the files really are.

## Tips and common mistakes

- Your shell prompt often shows part of the current path, for example `alex@server:~/Documents$`. The `~` means your home directory. `pwd` always prints the full path.
- `/bin/pwd` with no options behaves like `pwd -P`, so it can print a different path than the built-in when you are inside a symbolic link.

## Try it yourself

1. Open a terminal and run `pwd`. You see your home directory.
2. Run `cd /usr/share`, then `pwd`.
3. Run `cd ..` and `pwd` again. The last part of the path is gone.

## Related commands

- `cd`: moves to another directory.
- `ls`: lists the files in a directory.
- `basename`: prints the last part of a path, for example `basename "$PWD"`.
- `readlink`: prints where a symbolic link points.
