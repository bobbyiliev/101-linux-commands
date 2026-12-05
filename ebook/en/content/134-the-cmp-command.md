# The `cmp` command

The `cmp` command compares two files byte by byte and reports where they first differ.

## What it does

`cmp` reads two files at the same time, one byte (one character) after the other. As soon as it finds a byte that is different, it prints the position of that byte and its line number, and stops. If the files are identical, `cmp` prints nothing.

Unlike `diff`, `cmp` works with any kind of file: text files, images, programs or disk images. It is a quick way to check whether two files are exactly the same, for example a file and its backup copy.

`cmp` also sets an exit status (a number a command returns when it ends): `0` if the files are the same, `1` if they differ, and `2` if there was a problem, such as a missing file. Scripts often use `cmp -s` and check only this number.

## Syntax

```bash
cmp [OPTIONS] FILE1 [FILE2]
```

- `OPTIONS` change what `cmp` prints and which bytes it compares.
- `FILE1` and `FILE2` are the files to compare. If you leave out `FILE2`, or use `-`, `cmp` reads standard input.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-s` | `--quiet`, `--silent` | Prints nothing. Only the exit status shows the result |
| `-b` | `--print-bytes` | Also prints the bytes that differ |
| `-l` | `--verbose` | Lists every byte that differs, instead of only the first one |
| `-n LIMIT` | `--bytes=LIMIT` | Compares at most `LIMIT` bytes |
| `-i SKIP` | `--ignore-initial=SKIP` | Skips the first `SKIP` bytes of both files |

## Examples

For these examples, create three small files:

```bash
echo "hello world" > file1.txt
echo "hello world" > file2.txt
echo "hello World" > file3.txt
```

### 1. Compare two identical files

```bash
cmp file1.txt file2.txt
```

`cmp` prints nothing, which means the files are the same.

### 2. Compare two different files

```bash
cmp file1.txt file3.txt
```

Example output:

```text
file1.txt file3.txt differ: byte 7, line 1
```

The 7th byte is the first one that differs. It is the `w` in `world` and the `W` in `World`.

### 3. Show the bytes that differ

```bash
cmp -b file1.txt file3.txt
```

Example output:

```text
file1.txt file3.txt differ: byte 7, line 1 is 167 w 127 W
```

The numbers `167` and `127` are the byte values in octal (base 8). The characters after them are `w` and `W`.

### 4. List every difference

```bash
cmp -l file1.txt file3.txt
```

Example output:

```text
 7 167 127
```

Each line shows the byte position, the value in the first file and the value in the second file, both in octal. Here there is only one difference.

### 5. Compare only the first few bytes

```bash
cmp -n 5 file1.txt file3.txt
```

The first 5 bytes are `hello` in both files, so `cmp` prints nothing.

### 6. Use `cmp` in a script

```bash
if cmp -s file1.txt file2.txt; then
    echo "The files are the same"
else
    echo "The files are different"
fi
```

Example output:

```text
The files are the same
```

The `-s` option hides the normal output. The `if` statement checks the exit status.

### 7. Compare a file with a shorter file

```bash
printf "hello\n" > short.txt
printf "hello\nworld\n" > long.txt
cmp short.txt long.txt
```

Example output:

```text
cmp: EOF on short.txt after byte 6, line 1
```

EOF means "end of file". The first file is the same as the start of the second file, but it ends earlier.

## Tips and common mistakes

- `cmp` stops at the first difference. Use `cmp -l` to see all of them, or `diff` to see which lines changed in a text file.
- Use `cmp -s` in scripts. It is faster than `diff` because it stops as soon as it finds a difference.
- Some systems print `char 7` instead of `byte 7`. This depends on the language settings (locale) and means the same thing.
- `cmp` is part of the `diffutils` package, together with `diff` and `sdiff`.

## Try it yourself

1. Copy a file with `cp /etc/hostname copy.txt` and compare the two with `cmp`. Then run `echo $?` to see the exit status.
2. Add a line to `copy.txt` with `echo "test" >> copy.txt` and run `cmp` again.
3. Run `cmp -l` on two different files and count how many bytes differ.

## Going further

- `cmp -i 10:20 FILE1 FILE2` skips 10 bytes of the first file and 20 bytes of the second file before comparing.
- `-i` and `-n` accept suffixes such as `K` (1024) and `M` (1,048,576), for example `cmp -n 1M a.img b.img`.
- To check a large download, compare its checksum with `sha256sum` instead of keeping a second copy of the file.

## Related commands

- `diff`: compares text files line by line and shows the changed lines.
- `comm`: compares two sorted files line by line.
- `md5sum` and `sha256sum`: print a checksum that you can compare to check if files are identical.
