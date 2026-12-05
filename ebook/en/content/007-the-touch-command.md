# The `touch` command

The `touch` command creates an empty file, or updates the timestamps of a file that already exists.

## What it does

Every file has timestamps that record when it was last read (access time) and when its contents were last changed (modification time). `touch` sets these times to the current time. The contents of the file stay the same.

If the file does not exist, `touch` creates it as an empty file. This is the most common use of `touch`: making a new, empty file in one quick step.

Options let you set a specific date and time instead of now, change only one of the two timestamps, or copy the times from another file.

## Syntax

```bash
touch [OPTIONS] FILE...
```

- `OPTIONS` control which timestamps change and which time is used.
- `FILE` is one or more files to create or update.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-c` | `--no-create` | Does not create the file if it does not exist |
| `-a` | | Changes only the access time |
| `-m` | | Changes only the modification time |
| `-d STRING` | `--date=STRING` | Uses the date in `STRING` instead of the current time, for example `"2024-01-15 09:30"` |
| `-t STAMP` | | Uses a time in the form `[[CC]YY]MMDDhhmm[.ss]`, for example `202403101200` |
| `-r FILE` | `--reference=FILE` | Uses the times of `FILE` instead of the current time |
| `-h` | `--no-dereference` | Changes the times of a symbolic link itself, not the file it points to |

## Examples

### 1. Create an empty file

```bash
touch notes.txt
ls -l notes.txt
```

Example output:

```text
-rw-r--r-- 1 alex alex 0 Mar  3 10:32 notes.txt
```

The size is `0` because the file is empty.

### 2. Create several files at once

```bash
touch index.html style.css app.js
```

### 3. Update the time of an existing file

```bash
touch report.txt
```

If `report.txt` exists, its contents stay the same, and its access and modification times become the current time. Tools such as `make` and backup programs use these times to decide which files changed.

### 4. Update a file only if it exists

```bash
touch -c missing.txt
```

The `-c` option stops `touch` from creating a new file. If `missing.txt` does not exist, nothing happens and no error is shown.

### 5. Set a specific date and time

```bash
touch -d "2024-01-15 09:30" report.txt
ls -l report.txt
```

Example output:

```text
-rw-r--r-- 1 alex alex 0 Jan 15  2024 report.txt
```

`-d` also understands words, such as `-d "yesterday"` or `-d "1 Feb"`.

### 6. Set the time with a numeric stamp

```bash
touch -t 202403101200 report.txt
ls -l --time-style=long-iso report.txt
```

Example output:

```text
-rw-r--r-- 1 alex alex 0 2024-03-10 12:00 report.txt
```

The stamp `202403101200` means year 2024, month 03, day 10, hour 12, minute 00.

### 7. Copy the times from another file

```bash
touch -r original.txt copy.txt
```

Now `copy.txt` has the same access and modification times as `original.txt`.

### 8. Change only the modification time

```bash
touch -m report.txt
```

The access time stays as it was.

## Tips and common mistakes

- `touch` never deletes or changes the contents of a file. It is safe to run on files that already exist.
- There is a third time, the status change time (ctime). `touch` cannot set it. The system sets it to the current time whenever `touch` changes the other two.
- `-d` and `-t` use different formats. `-d` reads text such as `"2024-01-15 09:30"`. `-t` needs digits only.
- To create a file inside a directory that does not exist yet, create the directory first with `mkdir -p`. `touch` does not create directories.
- If you see `Permission denied`, you cannot write to that directory. Files in system directories such as `/etc` need `sudo touch`.

## Try it yourself

1. Run `touch hello.txt` and then `ls -l hello.txt`.
2. Wait one minute, run `touch hello.txt` again, and check the time with `ls -l`.
3. Run `touch -d "2020-06-01" hello.txt`, then `stat hello.txt` to see all its timestamps.

## Going further

- `touch` works with brace expansion in Bash. `touch file{1..5}.txt` creates `file1.txt` to `file5.txt`.
- `--time=access` is the same as `-a`, and `--time=modify` is the same as `-m`.
- `touch -d "2 hours ago" FILE` sets a time relative to now. This is useful to test scripts that look for old files, for example with `find -mmin`.

## Related commands

- `stat`: shows all timestamps of a file.
- `ls`: lists files, and `ls -lt` sorts them by modification time.
- `mkdir`: creates directories.
- `rm`: deletes files.
- `find`: searches for files, for example by age with `-mtime`.
