# The `zcat` command

The `zcat` command prints the content of compressed `.gz` files without decompressing them on disk.

## What it does

`zcat` works like `cat`, but for files compressed with `gzip`. It decompresses the data in memory and prints it to the terminal (standard output). The compressed file stays as it is, and no new file is created.

You use `zcat` to read compressed log files, to search inside them with `grep`, or to pass their content to another command. It is the same as `gunzip -c` or `gzip -dc`.

If you give several files, `zcat` prints them one after the other, in the order you list them.

## Syntax

```bash
zcat [OPTIONS] [FILE...]
```

- `OPTIONS` change how `zcat` handles the files. You rarely need them.
- `FILE` is one or more `.gz` files. If you give no file, `zcat` reads standard input.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-f` | `--force` | Prints files that are not compressed as they are, instead of showing an error |
| `-l` | `--list` | Shows the compressed and uncompressed size instead of the content |
| `-t` | `--test` | Checks that the file is not damaged |
| `-q` | `--quiet` | Hides warnings |

## Examples

### 1. Read a compressed file

```bash
zcat app.log.gz
```

Example output:

```text
Server started
User alex logged in
Backup finished
```

`app.log.gz` is not changed.

### 2. Read several files

```bash
zcat syslog.2.gz syslog.3.gz
```

Example output:

```text
error 1
error 2
```

The content of both files is printed, one after the other.

### 3. Search inside a compressed file

```bash
zcat app.log.gz | grep alex
```

Example output:

```text
User alex logged in
```

### 4. Read a long file page by page

```bash
zcat /usr/share/doc/bash/changelog.Debian.gz | less
```

`less` lets you scroll through the text. Press `q` to quit. This changelog file exists on Ubuntu and Debian.

### 5. Count the lines in a compressed file

```bash
zcat access.log.gz | wc -l
```

Example output:

```text
20000
```

### 6. Read old system logs

Log files in `/var/log` are often compressed after a few days. Many of them can only be read by root.

```bash
sudo zcat /var/log/syslog.2.gz | tail -n 20
```

This prints the last 20 lines of an older log file.

## Tips and common mistakes

- `zcat` only reads gzip files. On a normal text file it prints `not in gzip format`. Add `-f` to print uncompressed files too.
- For `.bz2` files, use `bzcat`. For `.xz` files, use `xzcat`.
- `zcat` on a `.tar.gz` file prints the raw archive, which is not readable. Use `tar -tzf FILE.tar.gz` to list its files.

## Try it yourself

1. Create a compressed file with `ls -l /etc | gzip > etc-list.gz`.
2. Read it with `zcat etc-list.gz`, then count its lines with `zcat etc-list.gz | wc -l`.
3. Run `ls /var/log/*.gz` to see which logs on your system are compressed.

## Related commands

- `gzip` and `gunzip`: compress and decompress files.
- `zless` and `zmore`: show `.gz` files page by page.
- `zgrep`: searches inside `.gz` files, for example `zgrep error app.log.gz`.
- `zdiff`: compares two `.gz` files.
- `cat`: prints the content of uncompressed files.
