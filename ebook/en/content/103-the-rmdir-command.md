# The `rmdir` command

The `rmdir` command deletes empty directories.

## What it does

The name `rmdir` stands for "remove directory". It deletes a directory only if the directory is empty. If there is anything inside, even one hidden file, `rmdir` shows an error and keeps the directory.

This makes `rmdir` a safe way to clean up. You cannot delete files with it by mistake. To delete a directory together with its contents, use `rm -r` instead.

`rmdir` prints nothing when it works.

## Syntax

```bash
rmdir [OPTIONS] DIRECTORY...
```

- `OPTIONS` change how `rmdir` behaves.
- `DIRECTORY` is one or more empty directories to delete.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-p` | `--parents` | Also deletes each parent directory in the path, if it becomes empty |
| `-v` | `--verbose` | Prints a message for each directory it deletes |
| | `--ignore-fail-on-non-empty` | Shows no error when a directory is not empty, and keeps it |

## Examples

### 1. Delete an empty directory

```bash
rmdir test
```

### 2. Delete several empty directories

```bash
rmdir music photos videos
```

### 3. Try to delete a directory that is not empty

```bash
rmdir old
```

Example output:

```text
rmdir: failed to remove 'old': Directory not empty
```

Check what is inside with `ls -A old`. The `-A` option also shows hidden files.

### 4. Delete a directory and its empty parents

```bash
rmdir -pv 2023/jan/week1
```

Example output:

```text
rmdir: removing directory, '2023/jan/week1'
rmdir: removing directory, '2023/jan'
rmdir: removing directory, '2023'
```

This is the same as `rmdir 2023/jan/week1 2023/jan 2023`. If one of the parents is not empty, `rmdir` keeps it and shows an error.

### 5. Clean up only the empty directories

```bash
rmdir --ignore-fail-on-non-empty */
```

`*/` matches every directory in the current location. `rmdir` deletes the empty ones and quietly keeps the others.

## Tips and common mistakes

- `Directory not empty` often comes from hidden files, such as `.gitkeep` or `.DS_Store`. `ls` does not show them, but `ls -A` does.
- `rmdir` cannot delete files. Use `rm` for files.
- To delete a directory that contains files, use `rm -r DIRECTORY`. Check the contents first, because `rm -r` deletes everything inside without a trash bin.
- `rm -d DIRECTORY` does the same job as `rmdir DIRECTORY`.

## Try it yourself

1. Run `mkdir empty-dir`, then `rmdir empty-dir`.
2. Run `mkdir full-dir && touch full-dir/file.txt`, then `rmdir full-dir` and read the error.
3. Run `mkdir -p a/b/c`, then `rmdir -pv a/b/c`.

## Going further

- `find . -type d -empty -delete` deletes all empty directories below the current one, including nested ones. Run it without `-delete` first to see the list.

## Related commands

- `mkdir`: creates directories.
- `rm`: deletes files, and with `-r` deletes directories and their contents.
- `ls`: checks whether a directory is empty, with `ls -A`.
- `find`: finds empty directories with `-type d -empty`.
