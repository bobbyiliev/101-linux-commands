# The `diff` and `sdiff` commands

The `diff` and `sdiff` commands compare two text files line by line and show the lines that are different.

## What it does

`diff` reads two files and prints only the lines that changed. If the files are the same, it prints nothing. You use it to see what changed between two versions of a configuration file, a script or any other text file.

`sdiff` does the same comparison but shows the two files side by side, in two columns. This is often easier to read when the files are short.

By default, `diff` uses a short "normal" format that can be hard to read at first. Most people use the unified format (`diff -u`), which is also the format used by Git and by patch files.

Both commands set an exit status (a number a command returns when it ends, which scripts can check): `0` if the files are the same, `1` if they are different, and `2` if there was a problem, such as a missing file.

## Syntax

```bash
diff [OPTIONS] FILE1 FILE2
sdiff [OPTIONS] FILE1 FILE2
```

- `OPTIONS` change the output format or tell the command to ignore some differences.
- `FILE1` is the original (old) file.
- `FILE2` is the new file. `diff` also accepts two directories.

## Common options

These options are for `diff`.

| Option | Long form | What it does |
|:---|:---|:---|
| `-u` | `--unified` | Shows the changes in unified format, with three lines of context around each change |
| `-c` | `--context` | Shows the changes in context format, an older style similar to `-u` |
| `-y` | `--side-by-side` | Shows the two files in two columns, like `sdiff` |
| `-q` | `--brief` | Only reports whether the files differ, without showing the changes |
| `-s` | `--report-identical-files` | Prints a message when the two files are the same |
| `-i` | `--ignore-case` | Treats upper case and lower case letters as the same |
| `-w` | `--ignore-all-space` | Ignores all spaces and tabs when comparing lines |
| `-b` | `--ignore-space-change` | Ignores changes in the amount of white space |
| `-B` | `--ignore-blank-lines` | Ignores changes that only add or remove empty lines |
| `-r` | `--recursive` | Compares two directories, including their subdirectories |
| `-N` | `--new-file` | When comparing directories, treats a missing file as an empty file |

`sdiff` has its own options. The most useful are `-s` (`--suppress-common-lines`, hide lines that are the same), `-w NUM` (`--width=NUM`, set the output width) and `-i` (ignore case). Note that `-s` and `-w` mean different things in `diff` and in `sdiff`.

## Examples

For these examples, create two shopping lists:

```bash
printf "apples\nbread\nmilk\neggs\n" > list1.txt
printf "apples\nbutter\nmilk\neggs\ncoffee\n" > list2.txt
```

### 1. Compare two files

```bash
diff list1.txt list2.txt
```

Example output:

```text
2c2
< bread
---
> butter
4a5
> coffee
```

Lines that start with `<` come from the first file. Lines that start with `>` come from the second file. The lines with numbers describe the change:

- `2c2` means line 2 of the first file was changed (`c`) into line 2 of the second file.
- `4a5` means that after line 4 of the first file, line 5 of the second file was added (`a`).
- A `d` (for example `3d2`) means a line was deleted.

### 2. Show the changes in unified format

```bash
diff -u list1.txt list2.txt
```

Example output:

```text
--- list1.txt   2026-03-03 10:15:02.485629160 +0000
+++ list2.txt   2026-03-03 10:16:40.122391705 +0000
@@ -1,4 +1,5 @@
 apples
-bread
+butter
 milk
 eggs
+coffee
```

A line that starts with `-` was removed, and a line that starts with `+` was added. Lines that start with a space did not change and are shown for context. The `@@` line shows which lines of each file this part covers.

### 3. Check whether two files are the same

```bash
diff -q list1.txt list2.txt
```

Example output:

```text
Files list1.txt and list2.txt differ
```

If the files are the same, `diff -q` prints nothing. Use `diff -s` if you want a message in that case too.

### 4. Compare the files side by side with `sdiff`

```bash
sdiff -w 40 list1.txt list2.txt
```

Example output:

```text
apples                  apples
bread              |    butter
milk                    milk
eggs                    eggs
                   >    coffee
```

The first file is on the left and the second file is on the right. A `|` marks a changed line, `>` marks a line that exists only in the second file, and `<` marks a line that exists only in the first file. The `-w 40` option keeps the output narrow. The default width is 130 characters.

### 5. Show only the lines that differ

```bash
sdiff -s -w 40 list1.txt list2.txt
```

Example output:

```text
bread              |    butter
                   >    coffee
```

`diff -y --suppress-common-lines` gives the same result.

### 6. Ignore differences in upper and lower case

```bash
printf "Hello World\n" > a.txt
printf "hello world\n" > b.txt
diff -i a.txt b.txt
```

`diff` prints nothing, because the lines are the same when case is ignored.

### 7. Compare two directories

```bash
diff -rq project-v1 project-v2
```

Example output:

```text
Files project-v1/config.txt and project-v2/config.txt differ
Only in project-v2: new.txt
```

With `-r`, `diff` goes through both directories. With `-q`, it only names the files that differ. Remove `-q` to see the changed lines too.

### 8. Save the changes as a patch file

```bash
diff -u list1.txt list2.txt > changes.patch
```

A patch file records the changes. Another person can apply it to their copy of `list1.txt` with the `patch` command.

## Tips and common mistakes

- The order of the files matters. Put the old file first and the new file second, so that `-` and `<` mean "removed" and `+` and `>` mean "added".
- `diff` compares text. For binary files, such as images, it only says `Binary files a.png and b.png differ`. Use `cmp` to find where binary files differ.
- Files created on Windows end their lines with an extra carriage return character. `diff` then reports every line as changed. Add `--strip-trailing-cr` to ignore this.
- `diff` is part of the `diffutils` package. It is installed on almost every Linux system.

## Try it yourself

1. Copy a file with `cp /etc/hostname myhost.txt`, change it with a text editor, and compare the two with `diff -u /etc/hostname myhost.txt`.
2. Run `sdiff` on the same two files and compare the output with `diff`.
3. Run `diff myhost.txt myhost.txt` and then `echo $?` to see the exit status for identical files.

## Going further

- `diff -U 1` shows one line of context instead of three. `-U 0` shows no context.
- `diff --color=auto -u` colors removed lines red and added lines green in the terminal.
- `sdiff -o merged.txt FILE1 FILE2` lets you merge the two files interactively. For each change, you choose the left or the right version.
- `vimdiff` and `git diff` show differences with colors and more options.

## Related commands

- `cmp`: compares two files byte by byte, and works with binary files.
- `comm`: compares two sorted files and shows lines that are unique or common.
- `patch`: applies a patch file created by `diff`.
- `md5sum`: checks whether two files are the same by comparing their checksums.
