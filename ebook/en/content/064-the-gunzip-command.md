# The `gunzip` command

The `gunzip` command decompresses files that were compressed with `gzip`.

## What it does

`gunzip` is the opposite of [`gzip`](015-the-gzip-command.md). It takes a compressed file, such as `access.log.gz`, restores the original file `access.log`, and deletes the `.gz` file. Running `gunzip FILE.gz` is the same as running `gzip -d FILE.gz`.

`gunzip` recognizes files that end in `.gz`, `-gz`, `.z`, `-z` or `_z`. It also turns `.tgz` files into `.tar` files. It checks the start of each file to make sure it really is compressed data before it changes anything.

`gunzip` works on single files. To unpack a `.tar.gz` archive that holds many files, use `tar -xzf` instead.

## Syntax

```bash
gunzip [OPTIONS] [FILE...]
```

- `OPTIONS` change how the files are handled.
- `FILE` is one or more compressed files. If you give no file, `gunzip` reads standard input and writes to standard output.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-k` | `--keep` | Keeps the compressed file |
| `-c` | `--stdout` | Writes the result to standard output and keeps the compressed file |
| `-v` | `--verbose` | Shows the name and the compression ratio of each file |
| `-l` | `--list` | Shows the compressed and uncompressed size without decompressing |
| `-t` | `--test` | Checks that the compressed file is not damaged |
| `-r` | `--recursive` | Decompresses all files in a directory and its subdirectories |
| `-f` | `--force` | Overwrites existing files without asking |
| `-S SUF` | `--suffix=SUF` | Uses `SUF` as the extension of compressed files instead of `.gz` |
| `-q` | `--quiet` | Hides warnings |

## Examples

### 1. Decompress a file

```bash
gunzip access.log.gz
```

`access.log.gz` is replaced by `access.log`.

### 2. Show what happens

```bash
gunzip -v access.log.gz
```

Example output:

```text
access.log.gz:   58.7% -- replaced with access.log
```

### 3. Keep the compressed file

```bash
gunzip -k access.log.gz
ls access.log*
```

Example output:

```text
access.log  access.log.gz
```

### 4. Print the content without changing the file

```bash
gunzip -c app.log.gz
```

Example output:

```text
Server started
User alex logged in
Backup finished
```

The content goes to the terminal, and `app.log.gz` stays as it is. This is the same as `zcat app.log.gz`.

### 5. Check the sizes before you decompress

```bash
gunzip -l access.log.gz
```

Example output:

```text
         compressed        uncompressed  ratio uncompressed_name
              45015              108894  58.7% access.log
```

This shows how much disk space the file needs after decompression.

### 6. Test a compressed file

```bash
gunzip -t backup.sql.gz
```

If the file is fine, `gunzip` prints nothing. If it is damaged or not a gzip file, it prints an error such as `gzip: backup.sql.gz: not in gzip format`.

### 7. Decompress all files in a directory

```bash
gunzip -r logs/
```

Every `.gz` file inside `logs` and its subdirectories is decompressed.

## Tips and common mistakes

- `gunzip` deletes the `.gz` file after it decompresses it. Use `-k` or `-c` if you want to keep it.
- If a file with the original name already exists, `gunzip` asks before it overwrites it, or refuses with `already exists; not overwritten` in a script. Use `-f` to overwrite.
- `gunzip backup.tar.gz` gives you `backup.tar`, which is still an archive. Use `tar -xzf backup.tar.gz` to extract the files in one step.
- `gunzip` cannot open `.zip` files. Use `unzip` for those.
- Compressed logs in `/var/log` belong to root. Use `sudo gunzip -c` or `sudo zcat` to read them without changing them.

## Try it yourself

1. Create a test file with `seq 1 1000 > numbers.txt` and compress it with `gzip numbers.txt`.
2. Run `gunzip -l numbers.txt.gz` to see the sizes.
3. Decompress it with `gunzip -v numbers.txt.gz` and check the result with `ls`.

## Related commands

- `gzip`: compresses files into `.gz` format.
- `zcat`: prints the content of `.gz` files.
- `tar`: extracts `.tar.gz` archives with `tar -xzf`.
- `unzip`: extracts `.zip` archives.
- `bunzip2`: decompresses `.bz2` files.
