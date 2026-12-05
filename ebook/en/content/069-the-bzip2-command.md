# The `bzip2` command

The `bzip2` command compresses files to make them smaller, and decompresses `.bz2` files.

## What it does

`bzip2` replaces each file you give it with a compressed version that has the extension `.bz2`. For example, `bzip2 access.log` creates `access.log.bz2` and deletes `access.log`. With `-d`, it does the opposite.

`bzip2` usually makes smaller files than `gzip`, but it is slower. It is a good choice for large text files that you want to store or send, such as logs or database dumps. For files that are already compressed, such as JPEG images or ZIP files, it saves almost no space.

Like `gzip`, `bzip2` compresses each file on its own. It does not combine several files into one. To compress a whole directory, use `tar` with the `-j` option, which creates a `.tar.bz2` file.

## Syntax

```bash
bzip2 [OPTIONS] [FILE...]
```

- `OPTIONS` choose between compressing and decompressing, and change how files are handled.
- `FILE` is one or more files. If you give no file, `bzip2` reads standard input and writes to standard output.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-z` | `--compress` | Compresses. This is the default |
| `-d` | `--decompress` | Decompresses a `.bz2` file |
| `-k` | `--keep` | Keeps the original file |
| `-c` | `--stdout` | Writes the result to standard output and keeps the original file |
| `-v` | `--verbose` | Shows the compression ratio and the space saved |
| `-t` | `--test` | Checks that a `.bz2` file is not damaged, without decompressing it |
| `-f` | `--force` | Overwrites existing output files |
| `-q` | `--quiet` | Hides warnings that are not important |
| `-1` to `-9` | `--fast`, `--best` | Sets the block size. `-9` is the default and compresses best |

## Examples

### 1. Compress a file

```bash
bzip2 access.log
ls -l access.log*
```

Example output:

```text
-rw-r--r-- 1 alex alex 25147 Mar  3 10:33 access.log.bz2
```

The original file was 108894 bytes and is now deleted.

### 2. Keep the original file

```bash
bzip2 -k report.txt
ls report.txt*
```

Example output:

```text
report.txt  report.txt.bz2
```

### 3. See how much space you saved

```bash
bzip2 -v data.csv
```

Example output:

```text
  data.csv:  4.330:1,  1.847 bits/byte, 76.91% saved, 108894 in, 25147 out.
```

The file is now about four times smaller. It saved 76.91% of the space.

### 4. Decompress a file

```bash
bzip2 -d access.log.bz2
```

This restores `access.log` and deletes `access.log.bz2`. The command `bunzip2 access.log.bz2` does the same thing.

### 5. Test a compressed file

```bash
bzip2 -tv report.txt.bz2
```

Example output:

```text
  report.txt.bz2: ok
```

Without `-v`, `bzip2 -t` prints nothing when the file is fine.

### 6. Read a compressed file without decompressing it

```bash
bzcat notes.txt.bz2
```

Example output:

```text
line one
line two
```

`bzcat` prints the content and leaves the `.bz2` file as it is. It is the same as `bzip2 -dc`.

### 7. Compress a directory with `tar`

```bash
tar -cjvf project.tar.bz2 project
```

The `j` option tells `tar` to use `bzip2`. Extract the archive with `tar -xjvf project.tar.bz2`.

## Tips and common mistakes

- `bzip2` deletes the original file by default. Use `-k` to keep it.
- If the output file already exists, `bzip2` stops with `Output file access.log.bz2 already exists.` Use `-f` to overwrite it.
- `bzip2 DIRECTORY` does not work, because `bzip2` only handles files. Use `tar -cjf`.
- `bzip2` and `gzip` files are not compatible. Use `bunzip2` or `bzip2 -d` for `.bz2` files, and `gunzip` for `.gz` files.

## Try it yourself

1. Copy a text file with `cp /etc/services services.txt` and compress it with `bzip2 -kv services.txt`.
2. Compress the same file with `gzip -k services.txt` and compare the sizes with `ls -l services.txt*`.
3. Read the compressed file with `bzcat services.txt.bz2 | head`.

## Going further

- `bzip2 -c file.txt > other-name.bz2` saves the compressed data under a different name.
- `-s` (`--small`) uses less memory when decompressing, which helps on very small machines.
- `xz` usually compresses better than `bzip2`, and `zstd` is much faster. Many Linux distributions now use these tools for their packages.
- `pbzip2` and `lbzip2` are compatible versions that use several CPU cores.

## Related commands

- `bunzip2`: decompresses `.bz2` files.
- `bzcat`: prints the content of `.bz2` files.
- `gzip`: a faster compression tool that makes slightly bigger files.
- `xz`: a compression tool that usually makes the smallest files.
- `tar`: puts many files into one archive. `tar -j` compresses it with `bzip2`.
