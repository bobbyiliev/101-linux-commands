# The `tar` command

The `tar` command packs many files and directories into one archive file, and unpacks them again.

## What it does

An archive is a single file that holds many other files, together with their directory structure, permissions and dates. The name `tar` comes from "tape archive", because it was first used to write backups to tape. Today you use it to back up directories, to send a project to someone, or to download software. Files that end in `.tar`, `.tar.gz`, `.tgz` or `.tar.bz2` are tar archives.

A plain `.tar` file is not compressed. It is about as big as all the files inside it. `tar` can also compress the archive with `gzip` (`.tar.gz`) or `bzip2` (`.tar.bz2`), so it uses less space.

When you run `tar`, you always choose one main action: create an archive, extract an archive, or list what is inside. You then add more letters to say which file to use, whether to compress it, and whether to show progress.

Most `tar` commands are made from these seven letters:

- `c` (create): makes a new archive.
- `x` (extract): takes the files out of an archive.
- `t` (list): shows the files inside an archive without extracting them.
- `v` (verbose): prints each file name while `tar` works.
- `f` (file): the next word is the name of the archive file. You almost always need it.
- `z` (gzip): compresses or decompresses with `gzip`. Use it for `.tar.gz` and `.tgz` files.
- `j` (bzip2): compresses or decompresses with `bzip2`. Use it for `.tar.bz2` files.

Use exactly one of `c`, `x` or `t`. Then add the others as needed. For example, `tar -czvf` means "create, gzip, verbose, file". Put `f` last, because the archive name must come right after it.

## Syntax

```bash
tar [OPTIONS] -f ARCHIVE [FILE...]
```

- `OPTIONS` are the letters described above, often written together, such as `-cvf` or `-xzf`.
- `ARCHIVE` is the name of the archive file, such as `backup.tar.gz`.
- `FILE` is one or more files or directories to put in the archive. When you extract, you can name single files to extract only those.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-c` | `--create` | Creates a new archive |
| `-x` | `--extract` | Extracts files from an archive |
| `-t` | `--list` | Lists the contents of an archive |
| `-v` | `--verbose` | Shows each file name while it works |
| `-f FILE` | `--file=FILE` | Uses `FILE` as the archive |
| `-z` | `--gzip` | Compresses or decompresses with `gzip` (`.tar.gz`, `.tgz`) |
| `-j` | `--bzip2` | Compresses or decompresses with `bzip2` (`.tar.bz2`) |
| `-J` | `--xz` | Compresses or decompresses with `xz` (`.tar.xz`) |
| `-C DIR` | `--directory=DIR` | Changes to `DIR` first. Use it to extract into another directory |
| `-r` | `--append` | Adds files to the end of an existing, uncompressed archive |
| `-k` | `--keep-old-files` | Does not replace existing files when extracting |
| | `--exclude=PATTERN` | Leaves out files that match `PATTERN` |

## Examples

### 1. Create an archive of a directory

```bash
tar -cvf project.tar project
```

Example output:

```text
project/
project/docs/
project/docs/notes.txt
project/README.md
project/main.py
```

This creates `project.tar`, which holds the directory `project` and everything inside it. Because of `v`, `tar` prints each file it adds.

### 2. Create a compressed archive

```bash
tar -czvf project.tar.gz project
```

The `z` compresses the archive with `gzip`. For text files, the result is usually much smaller than a plain `.tar` file. Use `-cjvf project.tar.bz2` to compress with `bzip2` instead.

### 3. List the files in an archive

```bash
tar -tvf project.tar.gz
```

Example output:

```text
drwxr-xr-x alex/alex         0 2026-03-03 10:32 project/
drwxr-xr-x alex/alex         0 2026-03-03 10:32 project/docs/
-rw-r--r-- alex/alex         6 2026-03-03 10:32 project/docs/notes.txt
-rw-r--r-- alex/alex        10 2026-03-03 10:32 project/README.md
-rw-r--r-- alex/alex         9 2026-03-03 10:32 project/main.py
```

Always look inside an archive before you extract it, so you know which files and directories it creates. Without `v`, `tar` lists only the names.

### 4. Extract an archive

```bash
tar -xvf project.tar
```

The files are extracted into the current directory. Files with the same name are replaced.

### 5. Extract a compressed archive

```bash
tar -xzvf project.tar.gz
```

Modern GNU `tar` detects the compression when it reads an archive, so `tar -xvf project.tar.gz` also works. You still need `z`, `j` or `J` when you create an archive.

### 6. Extract into another directory

```bash
mkdir restore
tar -xzvf project.tar.gz -C restore
```

The files go into the `restore` directory instead of the current directory. The directory must exist before you run the command.

### 7. Extract only one file

```bash
tar -xzvf project.tar.gz project/README.md
```

Give the path exactly as `tar -t` shows it. Only that file is extracted.

### 8. Leave some files out

```bash
tar -czvf project.tar.gz --exclude="*.log" project
```

Files that end in `.log` are not added to the archive.

## Tips and common mistakes

- Put `f` last in a group of letters. `tar -cfv project.tar project` treats `v` as the archive name, creates a file called `v`, and then fails because it tries to add a file called `project.tar`.
- The dash is optional. `tar czvf` and `tar -czvf` do the same thing. Many guides use the form without the dash.
- `tar -x` replaces existing files with the same name without asking. Use `-k` to keep your files, or extract into an empty directory with `-C`.
- If you archive an absolute path such as `/etc`, `tar` prints ``Removing leading `/' from member names`` and stores `etc/...` instead. This is normal. It stops the archive from overwriting system files when you extract it.
- `.tgz` is the same as `.tar.gz`. Extract both with `tar -xzf`.
- To archive files that only root can read, such as `/etc/shadow`, use `sudo tar -czf ...`.

## Try it yourself

1. Create a directory with a few files, then pack it with `tar -czvf test.tar.gz DIRECTORY`.
2. List the contents of `test.tar.gz` with `tar -tzvf test.tar.gz`.
3. Make a new directory and extract the archive into it with `tar -xzvf test.tar.gz -C NEWDIR`.

## Going further

- `-a` (`--auto-compress`) chooses the compression from the archive name: `tar -caf backup.tar.xz project` uses `xz`.
- `--strip-components=1` removes the first directory from each path when extracting. This is useful when an archive puts everything in one top directory that you do not want.
- `-u` (`--update`) adds only the files that are newer than the copies already in an uncompressed archive.
- `-g FILE` (`--listed-incremental=FILE`) creates incremental backups, which only store the files that changed since the last backup.
- `-W` (`--verify`) checks the archive after writing it. It does not work with compressed archives.

## Related commands

- `gzip` and `gunzip`: compress and decompress single files. `tar -z` uses them.
- `bzip2`: compresses files. `tar -j` uses it.
- `zip` and `unzip`: create and extract `.zip` archives, which are common on Windows.
- `cpio`: another archive tool, used for example to build the initramfs.
