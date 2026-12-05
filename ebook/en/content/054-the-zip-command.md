# The `zip` command

The `zip` command packs files and directories into a compressed `.zip` archive.

## What it does

A ZIP archive is one file that holds many other files in compressed form. It is the most common archive format on Windows and macOS, so `zip` is a good choice when you send files to people who do not use Linux.

`zip` takes the name of the archive first, then the files to add. If the archive does not exist, `zip` creates it. If it exists, `zip` adds the files to it, or replaces files that are already inside. The original files stay where they are.

By default, `zip` does not go into directories. To add a directory with everything inside it, use the `-r` (recursive) option.

On some systems, `zip` is not installed by default. Install it with `sudo apt install zip` on Ubuntu and Debian, or `sudo dnf install zip` on Fedora and Red Hat Enterprise Linux.

## Syntax

```bash
zip [OPTIONS] ARCHIVE.zip FILE...
```

- `OPTIONS` change what is added and how.
- `ARCHIVE.zip` is the name of the archive. If you leave out `.zip`, `zip` adds it.
- `FILE` is one or more files or directories to add.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-r` | `--recurse-paths` | Adds directories and everything inside them |
| `-x PATTERN` | `--exclude` | Leaves out files that match `PATTERN` |
| `-u` | `--update` | Adds new files and replaces files that changed |
| `-d` | `--delete` | Removes files from the archive |
| `-m` | `--move` | Deletes the original files after adding them to the archive |
| `-e` | `--encrypt` | Protects the archive with a password that you type |
| `-j` | `--junk-paths` | Stores only the file names, without their directories |
| `-q` | `--quiet` | Hides the messages |
| `-v` | `--verbose` | Shows more details |
| `-9` | | Compresses as much as possible, but slower |
| `-T` | `--test` | Tests the archive after creating it |

## Examples

### 1. Compress one file

```bash
zip notes.zip notes.txt
```

Example output:

```text
  adding: notes.txt (deflated 53%)
```

"Deflated 53%" means the file takes 53% less space inside the archive.

### 2. Compress several files

```bash
zip docs.zip notes.txt report.txt
```

Example output:

```text
  adding: notes.txt (deflated 53%)
  adding: report.txt (deflated 53%)
```

### 3. Compress a whole directory

```bash
zip -r photos.zip photos
```

Example output:

```text
  adding: photos/ (stored 0%)
  adding: photos/2024/ (stored 0%)
  adding: photos/2024/beach.jpg (stored 0%)
  adding: photos/readme.txt (stored 0%)
```

"Stored 0%" means the file was added without compression. `zip` does this for directories, for very small files, and for files that do not get smaller, such as JPEG images.

### 4. Leave some files out

```bash
zip -r project.zip project -x "*.log" "project/.git/*"
```

Files that end in `.log` and everything in the `.git` directory are not added. Put the patterns in quotes so that the shell does not change them.

### 5. Add or update files in an archive

```bash
zip -u docs.zip notes.txt report.txt todo.txt
```

Example output:

```text
updating: notes.txt (deflated 53%)
  adding: todo.txt (stored 0%)
```

`notes.txt` changed since it was added, so `zip` replaces it. `todo.txt` is new, so `zip` adds it. `report.txt` did not change, so `zip` skips it.

### 6. Remove a file from an archive

```bash
zip -d docs.zip todo.txt
```

Example output:

```text
deleting: todo.txt
```

The file is removed from the archive. The file on your disk is not changed.

### 7. Protect an archive with a password

```bash
zip -e secret.zip notes.txt
```

Example output:

```text
Enter password:
Verify password:
  adding: notes.txt (deflated 53%)
```

The password is not shown while you type. You need it later to extract the files.

## Tips and common mistakes

- Without `-r`, `zip photos.zip photos` only adds the empty directory entry, and the files inside are missing.
- If the archive already exists, `zip` adds to it. Delete the old archive first if you want a new one with only the files you name.
- The password encryption of `zip -e` is weak. Do not trust it for sensitive data. Use `gpg` or `7z` with AES encryption instead.
- Hidden files (names that start with a dot) are included with `-r`. Use `-x` to leave out directories such as `.git`.
- To extract a ZIP archive, use `unzip`, not `zip`.

## Try it yourself

1. Create a directory with a few text files, then pack it with `zip -r test.zip DIRECTORY`.
2. List the contents with `unzip -l test.zip`.
3. Remove one file from the archive with `zip -d test.zip DIRECTORY/FILE` and list the contents again.

## Going further

- `zip -j flat.zip photos/2024/beach.jpg photos/readme.txt` stores the files without the `photos/2024/` path.
- `zip -s 100m -r big.zip data` splits a large archive into parts of 100 MB.
- `zip -T archive.zip` tests an existing archive and prints `test of archive.zip OK`.
- `find . -name "*.txt" | zip texts.zip -@` reads the file names to add from standard input.

## Related commands

- `unzip`: extracts and lists files in `.zip` archives.
- `tar`: creates archives in the `.tar.gz` format, which is more common on Linux.
- `gzip`: compresses single files.
- `7z`: works with `.7z`, `.zip` and many other archive formats (from the `p7zip` package).
