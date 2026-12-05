# The `split` command

The `split` command cuts a large file into several smaller files.

## What it does

`split` reads a file and writes it out again as a series of smaller pieces. You can cut by number of lines, by size, or into a fixed number of parts. The original file is not changed.

This is useful when a file is too large to send by email, to upload to a service with a size limit, or to open in a program. It also helps when you want to process a big log or CSV file in smaller parts.

By default, `split` puts 1000 lines in each piece and names the pieces `xaa`, `xab`, `xac` and so on. You can give your own name prefix as the second argument. To join the pieces again, use `cat`.

## Syntax

```bash
split [OPTIONS] [FILE [PREFIX]]
```

- `OPTIONS` choose how the file is cut and how the pieces are named.
- `FILE` is the file to split. If you leave it out, or use `-`, `split` reads standard input.
- `PREFIX` is the start of each piece's name. The default is `x`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-l NUMBER` | `--lines=NUMBER` | Puts `NUMBER` lines in each piece |
| `-b SIZE` | `--bytes=SIZE` | Puts `SIZE` bytes in each piece, for example `10M` or `1G` |
| `-C SIZE` | `--line-bytes=SIZE` | Puts at most `SIZE` bytes in each piece without cutting a line in half |
| `-n CHUNKS` | `--number=CHUNKS` | Cuts the file into `CHUNKS` pieces of about the same size |
| `-d` | | Uses numbers (`00`, `01`, ...) at the end of the names instead of letters |
| `-a N` | `--suffix-length=N` | Uses `N` characters at the end of the names. The default is 2 |
| | `--additional-suffix=SUFFIX` | Adds `SUFFIX`, such as `.txt`, to the end of each name |
| | `--verbose` | Prints the name of each piece as it is created |

Sizes can use `K` (1024 bytes), `M` (1024 K) and `G` (1024 M), or `KB`, `MB` and `GB` for powers of 1000.

## Examples

### 1. Split a file with the default settings

```bash
split big.log
ls x*
```

Example output:

```text
xaa  xab  xac
```

`big.log` has 2500 lines, so `xaa` and `xab` have 1000 lines each, and `xac` has the last 500.

### 2. Choose the number of lines and a name prefix

```bash
split -l 1000 big.log part_
ls part_*
```

Example output:

```text
part_aa  part_ab  part_ac
```

### 3. Use numbers and a file extension in the names

```bash
split -l 1000 -d --additional-suffix=.log big.log part_
ls part_*
```

Example output:

```text
part_00.log  part_01.log  part_02.log
```

### 4. See each piece as it is created

```bash
split --verbose -l 1000 big.log piece_
```

Example output:

```text
creating file 'piece_aa'
creating file 'piece_ab'
creating file 'piece_ac'
```

### 5. Split a large file by size

```bash
split -b 2M backup.tar.gz backup.tar.gz.part_
ls -lh backup.tar.gz*
```

Example output:

```text
-rw-r--r-- 1 alex alex 5.0M Mar  3 10:32 backup.tar.gz
-rw-r--r-- 1 alex alex 2.0M Mar  3 10:32 backup.tar.gz.part_aa
-rw-r--r-- 1 alex alex 2.0M Mar  3 10:32 backup.tar.gz.part_ab
-rw-r--r-- 1 alex alex 1.0M Mar  3 10:32 backup.tar.gz.part_ac
```

This works for any kind of file, including archives, images and videos.

### 6. Join the pieces again

```bash
cat backup.tar.gz.part_* > restored.tar.gz
```

The shell sorts the names alphabetically, so the pieces are joined in the right order. `restored.tar.gz` is the same as the original file.

### 7. Split into a fixed number of parts

```bash
split -n 3 big.log chunk_
```

This creates `chunk_aa`, `chunk_ab` and `chunk_ac`, all about the same size. With `-n 3`, a line can be cut between two pieces. Use `-n l/3` to keep whole lines.

## Tips and common mistakes

- `split` writes the pieces in the current directory. Run it in an empty directory, or use a clear prefix, so the pieces are easy to find.
- `-b` can cut a line in half. For text files where each line must stay whole, such as CSV or log files, use `-l` or `-C`.
- If you split a CSV file by lines, only the first piece has the header row.
- To check that the joined file is the same as the original, compare them with `cmp original joined` or compare their `sha256sum` output.

## Try it yourself

1. Create a test file with `seq 1 2500 > numbers.txt`.
2. Run `split -l 1000 -d numbers.txt num_`, then `wc -l num_*` to see how many lines each piece has.
3. Join the pieces with `cat num_* > joined.txt`, then run `cmp numbers.txt joined.txt`. No output means the files are the same.

## Going further

- `split -n l/3` cuts the file into 3 pieces without cutting lines. `-e` stops `split` from creating empty pieces when the file is very small.
- `--filter=COMMAND` sends each piece to a command instead of a file. For example, `split -l 1000 --filter='gzip > $FILE.gz' big.log part_` writes compressed pieces.
- `-x` uses hexadecimal numbers in the names, and `--numeric-suffixes=1` starts the numbers at 1 instead of 0.

## Related commands

- `cat`: joins the pieces back into one file.
- `csplit`: splits a file at lines that match a pattern.
- `wc`: counts the lines in a file, which helps you choose a number for `-l`.
- `head` and `tail`: take only the start or the end of a file.
- `tar`: puts many files into one archive file.
