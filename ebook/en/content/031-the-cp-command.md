# The `cp` command

The `cp` command copies files and directories.

## What it does

The name `cp` stands for "copy". `cp` reads a source file and writes the same contents to a destination. After the copy, you have two independent files. Changing one does not change the other.

The destination can be a new file name or an existing directory. If it is a directory, `cp` puts the copy inside it with the same name. If the destination file already exists, `cp` replaces it without asking. Use `-i` to get a question first.

By default, `cp` does not copy directories. Add `-r` to copy a directory and everything inside it.

## Syntax

```bash
cp [OPTIONS] SOURCE DESTINATION
cp [OPTIONS] SOURCE... DIRECTORY
```

- `OPTIONS` change how `cp` copies.
- `SOURCE` is the file or directory to copy. With the second form, you can give several sources.
- `DESTINATION` is the new file name or the directory where the copy goes.
- `DIRECTORY` must be an existing directory when you copy several sources.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-r` | `--recursive` | Copies directories and everything inside them. `-R` does the same |
| `-i` | `--interactive` | Asks before replacing an existing file |
| `-n` | `--no-clobber` | Never replaces an existing file |
| `-u` | | Copies only when the source is newer than the destination, or the destination is missing |
| `-v` | `--verbose` | Prints the name of each file as it is copied |
| `-p` | | Keeps the permissions, owner and timestamps of the original file |
| `-a` | `--archive` | Copies directories and keeps all file attributes and links. Good for backups |
| `-b` | | Makes a backup of each destination file before replacing it, with `~` added to its name |
| `-f` | `--force` | If a destination file cannot be opened, removes it and tries again |
| `-l` | `--link` | Makes hard links instead of copies |
| `-s` | `--symbolic-link` | Makes symbolic links instead of copies |
| `-t DIRECTORY` | `--target-directory=DIRECTORY` | Copies all sources into `DIRECTORY` |

## Examples

### 1. Copy a file

```bash
cp notes.txt notes-backup.txt
```

Now there are two files with the same contents: `notes.txt` and `notes-backup.txt`.

### 2. Copy a file into a directory

```bash
cp -v notes.txt Documents/
```

Example output:

```text
'notes.txt' -> 'Documents/notes.txt'
```

The copy keeps the name `notes.txt`. To give it a new name, write the full path, for example `cp notes.txt Documents/old-notes.txt`.

### 3. Copy several files into a directory

```bash
cp report.pdf invoice.pdf photo.jpg ~/Backup/
```

The last argument must be a directory that already exists.

### 4. Copy a directory and its contents

```bash
cp -r photos photos-copy
```

Without `-r`, `cp` shows an error:

```text
cp: -r not specified; omitting directory 'photos'
```

If `photos-copy` does not exist, `cp` creates it with the same contents as `photos`. If `photos-copy` already exists, `cp` puts the copy inside it, as `photos-copy/photos`.

### 5. Ask before replacing a file

```bash
cp -i notes.txt notes-backup.txt
```

Example output:

```text
cp: overwrite 'notes-backup.txt'?
```

Type `y` and press `Enter` to replace the file. Any other answer keeps the old file.

### 6. Keep a backup of the file you replace

```bash
cp -b notes.txt notes-backup.txt
ls
```

Example output:

```text
notes-backup.txt  notes-backup.txt~  notes.txt
```

The old version of `notes-backup.txt` is saved as `notes-backup.txt~`.

### 7. Copy a directory and keep all file details

```bash
cp -a website website-backup
```

`-a` keeps permissions, owners, timestamps and symbolic links as they are. Use it when you make a backup copy of a directory.

### 8. Copy files with a wildcard

```bash
cp *.jpg ~/Pictures/
```

The shell replaces `*.jpg` with every file name that ends in `.jpg`.

## Tips and common mistakes

- `cp` replaces existing files without warning. Add `-i` when you are not sure, or create an alias with `alias cp='cp -i'` in your `~/.bashrc`. Fedora and Red Hat Enterprise Linux set this alias for root by default.
- A trailing slash makes your intention clear. `cp notes.txt backup/` fails with an error if `backup` is not a directory, instead of creating a file called `backup`.
- Names with spaces need quotes: `cp "My Report.pdf" ~/Documents/`.
- To copy a file to a system directory such as `/etc`, you need `sudo`, for example `sudo cp app.conf /etc/myapp/`.
- On GNU coreutils 9.4 and later (for example Ubuntu 24.04), `cp -n` prints a warning that the option may change. `--update=none` does the same thing and does not print the warning.

## Try it yourself

1. Run `cp /etc/hostname ~/hostname-copy` and then `cat ~/hostname-copy`.
2. Create a directory with `mkdir -p test/sub && touch test/sub/a.txt`, then copy it with `cp -rv test test-copy`.
3. Run `cp -i ~/hostname-copy ~/hostname-copy2` twice. The second time, `cp` asks before it replaces the file.

## Going further

- `cp -r SOURCE/. DESTINATION` copies the contents of `SOURCE` into `DESTINATION` instead of the directory itself, including hidden files.
- `cp -T SOURCE DESTINATION` treats the destination as a normal name, so `cp -rT photos photos-copy` never creates `photos-copy/photos`.
- `cp --parents path/to/file.txt backup/` keeps the directory structure and creates `backup/path/to/file.txt`.
- For large directories, or to copy over a network, `rsync -a` can resume and only copies files that changed.

## Related commands

- `mv`: moves or renames files.
- `rm`: deletes files.
- `rsync`: copies files and directories, also to other machines.
- `scp`: copies files to and from other machines over SSH.
- `ln`: creates links to files instead of copies.
