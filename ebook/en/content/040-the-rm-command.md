# The `rm` command

The `rm` command deletes files, and with the `-r` option it also deletes directories and everything inside them.

## What it does

The name `rm` stands for "remove". Give `rm` one or more file names, and it deletes them.

**Warning:** `rm` does not move files to a trash or recycle bin. A deleted file is gone, and in most cases you cannot get it back. `rm` also does not ask for confirmation by default. Always check the names before you press `Enter`, and keep backups of important files.

By default, `rm` does not delete directories. To delete a directory and all of its contents, use `rm -r`. To delete only an empty directory, use `rm -d` or the `rmdir` command.

## Syntax

```bash
rm [OPTIONS] FILE...
```

- `OPTIONS` change how `rm` behaves, for example whether it asks before each file.
- `FILE` is one or more files (or directories, with `-r`) to delete.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-i` | | Asks before deleting each file |
| `-I` | | Asks once before deleting more than three files, or before deleting recursively |
| `-r` | `--recursive` | Deletes directories and everything inside them. `-R` does the same |
| `-d` | `--dir` | Deletes empty directories |
| `-f` | `--force` | Never asks, and shows no error for files that do not exist |
| `-v` | `--verbose` | Prints the name of each file as it is deleted |

## Examples

### 1. Delete a file

```bash
rm old.txt
```

`rm` prints nothing when it works.

### 2. Delete several files

```bash
rm -v draft1.txt draft2.txt
```

Example output:

```text
removed 'draft1.txt'
removed 'draft2.txt'
```

### 3. Ask before deleting

```bash
rm -i notes.txt
```

Example output:

```text
rm: remove regular file 'notes.txt'?
```

Type `y` and press `Enter` to delete the file. Any other answer keeps it.

### 4. Delete files with a wildcard

```bash
rm *.log
```

The shell replaces `*.log` with every file name that ends in `.log`. Run `ls *.log` first to see exactly which files will be deleted.

### 5. Delete a directory and its contents

```bash
rm -rv project
```

Example output:

```text
removed 'project/src/main.c'
removed directory 'project/src'
removed 'project/README.md'
removed directory 'project'
```

Without `-r`, `rm` shows an error:

```text
rm: cannot remove 'project': Is a directory
```

### 6. Get one question before a large delete

```bash
rm -rI old-backups
```

Example output:

```text
rm: remove 1 argument recursively?
```

`-I` asks only once, so it protects you from mistakes without asking about every file.

### 7. Delete a file whose name starts with a dash

`rm` reads a name such as `-foo` as an option. Use `--` to mark the end of the options, or add `./` before the name.

```bash
rm -- -foo
rm ./-foo
```

## Tips and common mistakes

- **Be very careful with `rm -r` and `rm -rf`.** They delete a whole directory tree without moving anything to a trash. `-f` also turns off all questions. A wrong path, an extra space or a wrong wildcard can delete far more than you planned. For example, `rm -rf ~/ old-files` (with a space after `~/`) deletes your whole home directory, not only `~/old-files`.
- Before you run `rm -r` or `rm` with a wildcard, run `ls` with the same arguments to see what will be deleted.
- Run `pwd` first if you use a relative path, so you know which directory you are in.
- Be careful with `sudo rm`. As root, `rm` can delete system files, and the system may stop working.
- GNU `rm` refuses to delete `/` itself unless you add `--no-preserve-root`. Never use that option.
- If a file is write-protected, `rm` asks before deleting it, for example `rm: remove write-protected regular file 'mine.txt'?`.
- If you want a safety net, add `alias rm='rm -I'` to your `~/.bashrc`. Fedora and Red Hat Enterprise Linux set `alias rm='rm -i'` for root by default.
- Deleted data may still be recoverable with special tools. To make it unreadable, use `shred` on the file before you delete it.

## Try it yourself

These tasks are safe because they only use files you create.

1. Run `touch a.txt b.txt c.txt`, then `rm -v a.txt b.txt`. Check the result with `ls`.
2. Run `rm -i c.txt` and answer `n`. Run `ls` to see that `c.txt` is still there, then delete it.
3. Run `mkdir -p practice/sub && touch practice/sub/file.txt`, then `rm practice` and read the error. Then run `rm -rv practice`.

## Going further

- `rm -d DIRECTORY` deletes a directory only if it is empty, like `rmdir`.
- `--one-file-system` makes `rm -r` skip directories that are on another disk or partition.
- Desktop environments such as GNOME use a trash folder. The `gio trash FILE` command moves a file there instead of deleting it.
- To delete files by age or type, combine `find` with `-delete`. Test with `find` alone first to see the list.

## Related commands

- `rmdir`: deletes empty directories.
- `shred`: overwrites a file so its contents cannot be recovered.
- `mv`: moves files, for example to a temporary folder instead of deleting them.
- `find`: finds files, and can delete them with `-delete`.
- `ls`: checks which files a command will affect.
