# The `unzip` command

The `unzip` command extracts files from a `.zip` archive.

## What it does

`unzip` reads a ZIP archive and writes the files inside it to your disk. By default, it extracts everything into the current directory and recreates the directories stored in the archive. The archive itself stays as it is.

`unzip` can also list the files in an archive, test it for errors, and extract only some files. If a file with the same name already exists, `unzip` asks you what to do.

On some systems, `unzip` is not installed by default. Install it with `sudo apt install unzip` on Ubuntu and Debian, or `sudo dnf install unzip` on Fedora and Red Hat Enterprise Linux.

## Syntax

```bash
unzip [OPTIONS] ARCHIVE.zip [FILE...] [-x EXCLUDE...] [-d DIRECTORY]
```

- `OPTIONS` change what `unzip` does, for example list or test instead of extract.
- `ARCHIVE.zip` is the archive to read. You can leave out the `.zip` extension.
- `FILE` is one or more files to extract. If you leave it out, `unzip` extracts everything.
- `-x EXCLUDE` names files that should not be extracted.
- `-d DIRECTORY` extracts the files into `DIRECTORY` instead of the current directory.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-l` | | Lists the files in the archive without extracting them |
| `-d DIR` | | Extracts the files into `DIR`. `unzip` creates it if needed |
| `-x FILES` | | Does not extract the named files |
| `-o` | | Overwrites existing files without asking |
| `-n` | | Never overwrites existing files |
| `-q` | | Extracts without printing messages |
| `-t` | | Tests the archive for errors without extracting it |
| `-j` | | Extracts all files into one directory, without the stored directories |
| `-v` | | Lists the files with more details, such as the compression ratio |
| `-p` | | Extracts files to standard output, without messages |
| `-P PASSWORD` | | Uses `PASSWORD` for a protected archive |

## Examples

### 1. Extract an archive

```bash
unzip docs.zip
```

Example output:

```text
Archive:  docs.zip
  inflating: notes.txt
  inflating: report.txt
 extracting: todo.txt
```

"Inflating" means the file was compressed and is now decompressed. "Extracting" means the file was stored without compression.

### 2. List the files in an archive

```bash
unzip -l docs.zip
```

Example output:

```text
Archive:  docs.zip
  Length      Date    Time    Name
---------  ---------- -----   ----
     8901  2026-03-03 10:33   notes.txt
    13893  2026-03-03 09:33   report.txt
        4  2026-03-03 10:33   todo.txt
---------                     -------
    22798                     3 files
```

Check the list before you extract an archive from someone else, so you know which files it creates.

### 3. Extract into another directory

```bash
unzip docs.zip -d restore
```

Example output:

```text
Archive:  docs.zip
  inflating: restore/notes.txt
  inflating: restore/report.txt
 extracting: restore/todo.txt
```

### 4. Extract only one file

```bash
unzip docs.zip report.txt
```

Give the name exactly as `unzip -l` shows it, including any directory.

### 5. Extract everything except some files

```bash
unzip docs.zip -x todo.txt
```

Example output:

```text
Archive:  docs.zip
  inflating: notes.txt
  inflating: report.txt
```

### 6. Test an archive

```bash
unzip -t docs.zip
```

Example output:

```text
Archive:  docs.zip
    testing: notes.txt                OK
    testing: report.txt               OK
    testing: todo.txt                 OK
No errors detected in compressed data of docs.zip.
```

### 7. Overwrite existing files without a question

```bash
unzip -o docs.zip
```

Without `-o`, `unzip` asks for each file that already exists:

```text
replace notes.txt? [y]es, [n]o, [A]ll, [N]one, [r]ename:
```

Type `A` to replace all files, or `N` to keep all your files.

### 8. Read a file without extracting it

```bash
unzip -p docs.zip todo.txt
```

The content of `todo.txt` goes to the terminal. You can also pipe it to another command, for example `unzip -p data.zip data.csv | head`.

## Tips and common mistakes

- Some archives contain many files without a top directory. Extract them into a new directory with `-d` so they do not mix with your files.
- Put options before the archive name, for example `unzip -o docs.zip`. `-x` and `-d` can also come after the list of files.
- Put wildcards in quotes, for example `unzip docs.zip "*.txt"`. Without quotes, the shell tries to match the files in the current directory instead of the files in the archive.
- `unzip` only reads ZIP archives. Use `tar` for `.tar.gz` files and `gunzip` for `.gz` files.
- `-P PASSWORD` puts the password on the command line, where other users can see it in the process list and where it is saved in your shell history. If you leave out `-P`, `unzip` asks for the password instead.

## Try it yourself

1. Create a test archive with `zip -r test.zip DIRECTORY`, then list it with `unzip -l test.zip`.
2. Extract it into a new directory with `unzip test.zip -d extracted`.
3. Run `unzip test.zip -d extracted` again and answer the question with `N`.

## Going further

- `unzip -j photos.zip -d flat` puts all files into `flat` without their directories. Files with the same name overwrite each other.
- `unzip -Z archive.zip` shows details in the `zipinfo` format, similar to `ls -l`.
- Archives made on Windows may use another character set for file names. Use `-O CP437` or another character set if the names look wrong.

## Related commands

- `zip`: creates `.zip` archives.
- `tar`: creates and extracts `.tar.gz` archives.
- `gunzip`: decompresses `.gz` files.
- `zipinfo`: shows detailed information about the files in a ZIP archive.
- `7z`: works with `.7z`, `.zip` and many other archive formats (from the `p7zip` package).
