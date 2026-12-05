# 101 Linux commands

The `ls` command lists the files and folders in a directory.

## What it does

Run `ls` to see what is in a directory.

## Syntax

```bash
ls [OPTIONS] [PATH...]
```

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-l` | | Shows one entry per line with details |
| `-a` | `--all` | Shows hidden files |
| `-h` | `--human-readable` | Shows sizes as `4.0K` instead of bytes |

## Examples

### 1. List the current directory

```bash
ls
```

### 2. Show hidden files

```bash
ls -a
```

## Related commands

- `cd`: moves to another directory.
