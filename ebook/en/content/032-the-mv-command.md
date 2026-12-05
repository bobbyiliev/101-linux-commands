# The `mv` command

The `mv` command moves files and directories to another place, or renames them.

## What it does

The name `mv` stands for "move". Linux uses the same command for two jobs:

- **Rename**: if the source and destination are in the same directory, `mv` gives the file a new name.
- **Move**: if the destination is another directory, `mv` puts the file there.

Unlike `cp`, `mv` does not leave the original behind. When you move or rename a file on the same disk, Linux only updates the name and location, so it is fast and uses no extra space, even for large files. When you move to another disk, `mv` copies the data and then deletes the original.

`mv` works on directories without any extra option. If the destination file already exists, `mv` replaces it without asking. Use `-i` to get a question first.

## Syntax

```bash
mv [OPTIONS] SOURCE DESTINATION
mv [OPTIONS] SOURCE... DIRECTORY
```

- `OPTIONS` change how `mv` behaves when a file already exists.
- `SOURCE` is the file or directory to move or rename. With the second form, you can give several sources.
- `DESTINATION` is the new name or the directory to move into.
- `DIRECTORY` must be an existing directory when you move several sources.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-i` | `--interactive` | Asks before replacing an existing file |
| `-n` | `--no-clobber` | Never replaces an existing file |
| `-f` | `--force` | Replaces existing files without asking. This is the default |
| `-u` | | Moves only when the source is newer than the destination, or the destination is missing |
| `-v` | `--verbose` | Prints what is being moved or renamed |
| `-b` | | Makes a backup of each destination file before replacing it, with `~` added to its name |
| `-t DIRECTORY` | `--target-directory=DIRECTORY` | Moves all sources into `DIRECTORY` |
| `-T` | `--no-target-directory` | Treats the destination as a normal name, even if it is a directory |

## Examples

### 1. Rename a file

```bash
mv draft.txt final.txt
```

`draft.txt` no longer exists. The same file is now called `final.txt`.

### 2. Move a file into a directory

```bash
mv -v report.pdf Documents/
```

Example output:

```text
renamed 'report.pdf' -> 'Documents/report.pdf'
```

### 3. Move and rename in one step

```bash
mv essay.txt assignments/essay-final.txt
```

The file moves into `assignments` and gets the name `essay-final.txt`.

### 4. Move several files at once

```bash
mv *.jpg *.png ~/Pictures/
```

The last argument must be a directory that already exists.

### 5. Rename a directory

```bash
mv old-project new-project
```

If `new-project` does not exist, the directory is renamed. If `new-project` already exists, `old-project` is moved inside it, as `new-project/old-project`.

### 6. Ask before replacing a file

```bash
mv -i notes.txt Documents/
```

Example output:

```text
mv: overwrite 'Documents/notes.txt'?
```

Type `y` and press `Enter` to replace the file. Any other answer keeps both files where they are.

### 7. Never replace an existing file

```bash
mv -n notes.txt Documents/
```

Example output:

```text
mv: not replacing 'Documents/notes.txt'
```

### 8. Move a file to a system directory

```bash
sudo mv myapp.conf /etc/myapp/
```

You need `sudo` to write to directories that belong to root, such as `/etc`.

## Tips and common mistakes

- `mv` replaces files without warning. One typo can overwrite an important file. Use `-i` or `-n` when you are not sure, or add `alias mv='mv -i'` to your `~/.bashrc`. Fedora and Red Hat Enterprise Linux set this alias for root by default.
- A trailing slash makes your intention clear. `mv notes.txt backup/` fails if `backup` is not a directory, instead of renaming the file to `backup`.
- Names with spaces need quotes: `mv "My Notes.txt" notes.txt`.
- `mv` has no undo. If you rename a file by mistake, rename it back with another `mv`.
- To rename many files at once, for example all `.txt` files to `.md`, use a loop or the `rename` command. `mv *.txt *.md` does not work that way.

## Try it yourself

1. Run `touch old-name.txt`, then `mv old-name.txt new-name.txt` and `ls`.
2. Run `mkdir archive`, then `mv -v new-name.txt archive/`.
3. Run `touch new-name.txt`, then `mv -i new-name.txt archive/` and answer `n`.

## Going further

- `mv -u` is useful to sync two directories by hand. It moves only files that are newer than the ones in the destination.
- `--backup=numbered` keeps several backups, named `file.~1~`, `file.~2~` and so on.
- A loop renames many files: `for f in *.txt; do mv -- "$f" "${f%.txt}.md"; done`.

## Related commands

- `cp`: copies files instead of moving them.
- `rm`: deletes files.
- `rename`: renames many files with a pattern.
- `mkdir`: creates the directory you want to move files into.
- `ls`: checks the result.
