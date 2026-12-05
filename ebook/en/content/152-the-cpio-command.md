# The `cpio` command

The `cpio` command creates archives from a list of file names, extracts files from archives, and copies files between directories.

## What it does

`cpio` stands for "copy in, copy out". Like `tar`, it puts many files into one archive file and takes them out again. The main difference is how you choose the files. `cpio` does not search directories itself. It reads a list of file names from standard input, one name per line. You usually create this list with `find`.

`cpio` has three modes. You always choose one:

- Copy-out mode (`-o`) creates an archive. It reads file names from standard input and writes the archive to standard output.
- Copy-in mode (`-i`) extracts an archive. It reads the archive from standard input and creates the files.
- Pass-through mode (`-p`) copies files to another directory without making an archive.

You meet `cpio` most often when you work with the initramfs (the small file system that Linux loads at boot), with RPM packages, or with old backup scripts. For everyday archives, most people use `tar`.

## Syntax

```bash
find ... | cpio -o [OPTIONS] > ARCHIVE
cpio -i [OPTIONS] [PATTERN...] < ARCHIVE
find ... | cpio -p [OPTIONS] DIRECTORY
```

- `OPTIONS` change the format, show progress, or control how files are created.
- `ARCHIVE` is the archive file. The shell connects it with `>` (write) or `<` (read).
- `PATTERN` limits extraction to files whose names match, for example `"*.txt"`.
- `DIRECTORY` is where pass-through mode copies the files.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-o` | `--create` | Creates an archive (copy-out mode) |
| `-i` | `--extract` | Extracts an archive (copy-in mode) |
| `-p` | `--pass-through` | Copies files to a directory (pass-through mode) |
| `-t` | `--list` | Lists the files in an archive. Use it with `-i` or alone |
| `-v` | `--verbose` | Shows each file name while it works |
| `-d` | `--make-directories` | Creates directories when needed while extracting or copying |
| `-m` | `--preserve-modification-time` | Keeps the original modification times |
| `-u` | `--unconditional` | Replaces existing files, even if they are newer |
| `-H FORMAT` | `--format=FORMAT` | Uses the archive format `FORMAT`. Use `newc` for new archives |
| `-F FILE` | `--file=FILE` | Uses `FILE` as the archive instead of standard input or output |
| `-D DIR` | `--directory=DIR` | Changes to `DIR` before it starts |
| `-0` | `--null` | Reads file names separated by NUL characters. Use it with `find -print0` |

## Examples

For these examples, create a small project directory:

```bash
mkdir -p project/docs
echo "# Project" > project/README.md
echo "notes" > project/docs/notes.txt
echo "print(1)" > project/main.py
```

### 1. Create an archive

```bash
find project | cpio -ov -H newc > project.cpio
```

Example output:

```text
‘project’
‘project/docs’
‘project/docs/notes.txt’
‘project/README.md’
‘project/main.py’
2 blocks
```

`find` prints the names of all files and directories in `project`. `cpio -o` reads these names and writes the archive to `project.cpio`. With `-v`, `cpio` shows each name in quotes. The last line shows the size of the archive in blocks of 512 bytes.

### 2. List the files in an archive

```bash
cpio -tv < project.cpio
```

Example output:

```text
drwxr-xr-x   3 alex     alex            0 Mar  3 10:33 project
drwxr-xr-x   2 alex     alex            0 Mar  3 10:33 project/docs
-rw-r--r--   1 alex     alex            6 Mar  3 10:33 project/docs/notes.txt
-rw-r--r--   1 alex     alex           10 Mar  3 10:33 project/README.md
-rw-r--r--   1 alex     alex            9 Mar  3 10:33 project/main.py
2 blocks
```

Without `-v`, `cpio -t` lists only the names.

### 3. Extract an archive

```bash
mkdir restore
cd restore
cpio -idv < ../project.cpio
```

Example output:

```text
project
project/docs
project/docs/notes.txt
project/README.md
project/main.py
2 blocks
```

`cpio -i` extracts into the current directory. `-d` creates any directory that a file needs, if it does not exist yet.

### 4. Extract only some files

```bash
cpio -id "*.txt" < project.cpio
```

Only files whose names end in `.txt` are extracted. Put the pattern in quotes, so that the shell passes it to `cpio` unchanged.

### 5. Create and extract a compressed archive

```bash
find project | cpio -o -H newc | gzip > project.cpio.gz
zcat project.cpio.gz | cpio -idv
```

`cpio` does not compress by itself. Send its output through `gzip`, `bzip2` or `xz`, and decompress before you extract.

### 6. Copy files to another directory

```bash
find project -name "*.txt" | cpio -pdmv backup
```

Example output:

```text
backup/project/docs/notes.txt
1 block
```

In pass-through mode, `cpio` copies the files and keeps the directory structure. `-d` creates the directories and `-m` keeps the modification times.

### 7. Extract into a chosen directory

```bash
mkdir restore2
cpio -idv -D restore2 < project.cpio
```

`-D` changes to `restore2` first, so you do not need to `cd` there.

## Tips and common mistakes

- Always use `-d` when you extract or copy. Without it, `cpio` cannot create a file whose directory does not exist yet, and prints an error such as `Cannot open: No such file or directory`. This happens when the archive does not contain the directory entries, for example when it was made with `find project -name "*.txt"`.
- `cpio` does not overwrite a file that is newer than or the same age as the copy in the archive. It prints `not created: newer or same age version exists`. Add `-u` to replace the files anyway.
- Use `-H newc` when you create archives. The default format is an old binary format with limits on file sizes and inode numbers.
- File names with spaces work, because `cpio` reads one name per line. For names that contain new lines, use `find -print0 | cpio -o0`.
- To keep the owners of files when you extract, run `cpio` with `sudo`. As a normal user, all files belong to you.

## Try it yourself

1. Create an archive of a test directory with `find DIRECTORY | cpio -o -H newc > test.cpio`.
2. List its contents with `cpio -t < test.cpio`.
3. Extract it into a new directory with `mkdir out && cpio -idv -D out < test.cpio`.

## Going further

- The Linux initramfs is a `cpio` archive in `newc` format, usually compressed. On Ubuntu and Debian, `unmkinitramfs` unpacks it, and on Fedora and Red Hat Enterprise Linux, `lsinitrd` lists its contents. These tools handle the parts of the file that plain `cpio` cannot read.
- RPM packages contain a `cpio` archive. `rpm2cpio package.rpm | cpio -idv` extracts the files without installing the package.
- `cpio -H ustar` creates archives in the `tar` format, which `tar` can read.
- `-l` (`--link`) in pass-through mode creates hard links instead of copies when possible.
- `--no-absolute-filenames` extracts archives with absolute paths (such as `/etc/hosts`) relative to the current directory, so they do not overwrite system files.

## Related commands

- `tar`: the most common archive tool on Linux.
- `find`: creates the list of files that `cpio` reads.
- `gzip`, `bzip2` and `xz`: compress `cpio` archives.
- `rpm2cpio`: converts an RPM package into a `cpio` archive.
