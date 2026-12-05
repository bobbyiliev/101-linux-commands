# The `gzip` command

The `gzip` command compresses files to make them smaller, and decompresses them again.

## What it does

`gzip` replaces a file with a compressed version that has the extension `.gz`. For example, `gzip access.log` creates `access.log.gz` and deletes `access.log`. The compressed file keeps the original name, permissions and modification time, so `gzip -d` can restore them.

Text files, such as logs, CSV files or source code, often shrink to less than half their size. Files that are already compressed, such as JPEG images, MP4 videos or ZIP files, hardly get smaller.

`gzip` works on single files. It does not put several files into one archive. To compress a whole directory into one file, use `tar` with the `-z` option, which creates a `.tar.gz` file.

## Syntax

```bash
gzip [OPTIONS] [FILE...]
```

- `OPTIONS` choose between compressing and decompressing, and change how the files are handled.
- `FILE` is one or more files to compress. Each file is compressed on its own. If you give no file, `gzip` reads standard input and writes to standard output.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-d` | `--decompress` | Decompresses instead of compressing. Same as `gunzip` |
| `-k` | `--keep` | Keeps the original file |
| `-c` | `--stdout` | Writes the result to standard output and keeps the original file |
| `-v` | `--verbose` | Shows the name and the space saved for each file |
| `-l` | `--list` | Shows the compressed and uncompressed size of `.gz` files |
| `-t` | `--test` | Checks that a `.gz` file is not damaged |
| `-r` | `--recursive` | Compresses every file in a directory and its subdirectories |
| `-f` | `--force` | Overwrites existing output files without asking |
| `-1` | `--fast` | Compresses faster, but the file is bigger |
| `-9` | `--best` | Compresses better, but takes more time |

## Examples

### 1. Compress a file

```bash
gzip access.log
ls -l access.log*
```

Example output:

```text
-rw-r--r-- 1 alex alex 45015 Mar  3 10:33 access.log.gz
```

The file was 108894 bytes before. The original `access.log` is gone, and `access.log.gz` takes its place.

### 2. Keep the original file

```bash
gzip -k report.txt
ls report.txt*
```

Example output:

```text
report.txt  report.txt.gz
```

### 3. See how much space you saved

```bash
gzip -v notes.txt
```

Example output:

```text
notes.txt:       53.6% -- replaced with notes.txt.gz
```

The file is now 53.6% smaller than before.

### 4. Decompress a file

```bash
gzip -d notes.txt.gz
```

This restores `notes.txt` and deletes `notes.txt.gz`. The command `gunzip notes.txt.gz` does the same thing.

### 5. Compress several files

```bash
gzip a.txt b.txt c.txt
```

Each file is compressed separately, so you get `a.txt.gz`, `b.txt.gz` and `c.txt.gz`.

### 6. Show information about a compressed file

```bash
gzip -l access.log.gz
```

Example output:

```text
         compressed        uncompressed  ratio uncompressed_name
              45015              108894  58.7% access.log
```

### 7. Compress all files in a directory

```bash
gzip -rv logs
```

Example output:

```text
logs/a.log:      51.4% -- replaced with logs/a.log.gz
logs/b.log:      52.2% -- replaced with logs/b.log.gz
```

`gzip` compresses each file inside `logs` separately. The directory itself stays a normal directory.

### 8. Compress to a new file with a different name

```bash
gzip -c notes.txt > notes-backup.gz
```

With `-c`, `gzip` writes the compressed data to standard output, and `>` saves it in a new file. The original `notes.txt` stays.

## Tips and common mistakes

- By default, `gzip` deletes the original file. Use `-k` if you want to keep it.
- `gzip DIRECTORY` does not compress a directory. It prints `gzip: logs is a directory -- ignored`. Use `gzip -r` to compress the files inside it, or `tar -czf logs.tar.gz logs` to make one compressed archive.
- If the `.gz` file already exists, `gzip` asks before it overwrites it, or refuses in a script. Use `-f` to overwrite.
- You do not need to decompress a file to read it. Use `zcat`, `zless` or `zgrep` to read or search `.gz` files directly.
- Log files in `/var/log` are often compressed by `logrotate` and end in `.gz`. Use `sudo zcat` to read them.

## Try it yourself

1. Copy a text file with `cp /etc/services services.txt`, then compress it with `gzip -v services.txt`.
2. Run `gzip -l services.txt.gz` to see the sizes.
3. Decompress it with `gzip -d services.txt.gz` and check that `services.txt` is back.

## Going further

- `gzip -t FILE.gz` tests a file without decompressing it. It prints nothing if the file is fine.
- You can choose any level from `-1` to `-9`. The default is `-6`, which is a good balance between speed and size.
- `--rsyncable` creates files that `rsync` can update faster when only a small part changes.
- `pigz` is a compatible version of `gzip` that uses several CPU cores. It is faster on large files.

## Related commands

- `gunzip`: decompresses `.gz` files.
- `zcat`: prints the content of `.gz` files without decompressing them on disk.
- `tar`: puts many files into one archive. `tar -z` compresses it with `gzip`.
- `bzip2` and `xz`: other compression tools that make smaller files but are slower.
- `zip`: creates `.zip` archives that hold many files.
