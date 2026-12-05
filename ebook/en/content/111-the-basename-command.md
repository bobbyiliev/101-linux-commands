# The `basename` command

The `basename` command prints the last part of a path, and can also remove a file extension.

## What it does

A path such as `/home/alex/Documents/report.pdf` has two parts: the directories (`/home/alex/Documents`) and the name at the end (`report.pdf`). `basename` removes the directories and prints only the name.

If you also give a suffix, such as `.pdf`, `basename` removes it from the end of the name. This is the usual way to get a file name without its extension.

`basename` only works with the text you give it. It does not check whether the file exists. It is used most often in shell scripts.

## Syntax

```bash
basename NAME [SUFFIX]
basename OPTIONS NAME...
```

- `NAME` is the path to shorten.
- `SUFFIX` is the text to remove from the end of the name, for example `.txt`.
- With the second form, you can give several names. You need `-a` or `-s` for this.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-a` | `--multiple` | Accepts several names and prints the last part of each one |
| `-s SUFFIX` | `--suffix=SUFFIX` | Removes `SUFFIX` from the end of each name. Also turns on `-a` |
| `-z` | `--zero` | Ends each output line with a NUL character instead of a new line |

## Examples

### 1. Get the file name from a path

```bash
basename /home/alex/Documents/report.pdf
```

Example output:

```text
report.pdf
```

### 2. Get the last directory name

```bash
basename /home/alex/Documents/
```

Example output:

```text
Documents
```

A trailing `/` is ignored.

### 3. Remove the file extension

```bash
basename /home/alex/Documents/report.pdf .pdf
```

Example output:

```text
report
```

### 4. Handle several paths at once

```bash
basename -a /etc/hostname /var/log/syslog
```

Example output:

```text
hostname
syslog
```

### 5. Remove the same extension from several files

```bash
basename -s .txt notes.txt todo.txt
```

Example output:

```text
notes
todo
```

### 6. Use `basename` in a script

This loop converts each `.png` file name into a `.jpg` name.

```bash
for file in images/*.png; do
    name=$(basename "$file" .png)
    echo "images/$name.png -> $name.jpg"
done
```

Example output:

```text
images/logo.png -> logo.jpg
images/photo.png -> photo.jpg
```

`$(...)` runs the command and puts its output in the variable `name`.

### 7. Show the name of the current directory

```bash
basename "$PWD"
```

Example output:

```text
Projects
```

## Tips and common mistakes

- `basename` removes the suffix only if it matches the end of the name exactly. `basename report.pdf pdf` prints `report.` with a dot at the end. Include the dot in the suffix.
- `basename` removes only one suffix. `basename backup.tar.gz .gz` prints `backup.tar`.
- If the name is the same as the suffix, nothing is removed. `basename .pdf .pdf` prints `.pdf`.
- Put variables in double quotes, as in `basename "$file"`, so names with spaces work.

## Try it yourself

1. Run `basename /usr/bin/bash`.
2. Run `basename /etc/ssh/sshd_config _config`.
3. Run `cd /var/log` and then `basename "$PWD"`.

## Going further

- In Bash, `${file##*/}` gives the same result as `basename "$file"`, and `${file%.txt}` removes a suffix. These do not start a new program, so they are faster in long loops.
- `basename -z` is useful together with other tools that use NUL to separate names, such as `find -print0` and `xargs -0`.

## Related commands

- `dirname`: prints the directory part of a path, the opposite of `basename`.
- `realpath`: prints the full absolute path of a file.
- `pwd`: prints the current directory.
- `find`: finds files and prints their paths.
