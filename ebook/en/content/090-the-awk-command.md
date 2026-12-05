# The `awk` command

The `awk` command reads text line by line, splits each line into fields (columns), and prints or processes the fields you choose.

## What it does

`awk` is a small programming language for working with text in columns, such as log files, command output and CSV files. Most of the time you use it for short one-line commands, for example to print the second column of every line.

`awk` reads its input one line at a time. It splits each line into fields at spaces and tabs. The fields are named `$1`, `$2`, `$3` and so on, and `$0` is the whole line. You then give `awk` a program in the form `PATTERN { ACTION }`. For every line that matches the pattern, `awk` runs the action.

If you leave out the pattern, the action runs for every line. If you leave out the action, `awk` prints the matching lines. `awk` does not change the input file. It prints the result to the screen.

Ubuntu and Debian install `mawk` as `awk`, and Fedora and Red Hat Enterprise Linux install GNU `awk` (`gawk`). The examples in this chapter work with both.

## Syntax

```bash
awk [OPTIONS] 'PROGRAM' [FILE...]
```

- `OPTIONS` change how `awk` reads the input, for example `-F` to set the field separator.
- `PROGRAM` is one or more `PATTERN { ACTION }` rules. Put it in single quotes so the shell does not change `$1` and other characters.
- `FILE` is one or more files to read. If you leave it out, `awk` reads from standard input (for example, from a pipe).

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-F SEP` | | Uses `SEP` as the field separator instead of spaces and tabs, for example `-F:` or `-F,` |
| `-v NAME=VALUE` | | Sets a variable before the program starts |
| `-f FILE` | | Reads the program from `FILE` instead of the command line |

## Examples

The examples use this file, `employee.txt`. The columns are name, job, department and salary.

```text
ajay manager account 45000
sunil clerk account 25000
varun manager sales 50000
amit manager account 47000
tarun peon sales 15000
```

### 1. Print some columns

```bash
awk '{print $1, $4}' employee.txt
```

Example output:

```text
ajay 45000
sunil 25000
varun 50000
amit 47000
tarun 15000
```

The comma between `$1` and `$4` adds a space in the output.

### 2. Print lines that contain a word

```bash
awk '/manager/' employee.txt
```

Example output:

```text
ajay manager account 45000
varun manager sales 50000
amit manager account 47000
```

There is no action, so `awk` prints the whole line. This works like `grep manager employee.txt`.

### 3. Filter by the value of a column

```bash
awk '$4 > 40000 {print $1}' employee.txt
```

Example output:

```text
ajay
varun
amit
```

The pattern `$4 > 40000` selects lines where the fourth column is larger than 40000. Use `==` to test if two values are equal: `awk '$3 == "sales"' employee.txt`.

### 4. Use a different field separator

Files such as `/etc/passwd` use `:` between fields. Use `-F` to tell `awk`.

```bash
awk -F: '{print $1, $7}' /etc/passwd
```

Example output:

```text
root /bin/bash
daemon /usr/sbin/nologin
bin /usr/sbin/nologin
alex /bin/bash
```

This prints each user name and its login shell.

### 5. Add up a column

```bash
awk '{sum += $4} END {print sum}' employee.txt
```

Example output:

```text
182000
```

The first action runs for every line and adds the salary to `sum`. The `END` block runs once, after the last line.

### 6. Use awk with another command

```bash
df -h | awk 'NR > 1 {print $5, $6}'
```

Example output:

```text
1% /run
35% /
0% /dev/shm
0% /run/lock
12% /boot
```

`NR` is the line number. `NR > 1` skips the first line (the header) of the `df` output. The command prints how full each file system is and where it is mounted.

### 7. Print the last column

```bash
awk '{print $NF}' employee.txt
```

Example output:

```text
45000
25000
50000
47000
15000
```

`NF` is the number of fields on the line, so `$NF` is the last field.

## Tips and common mistakes

- Always use single quotes around the program. In double quotes, the shell replaces `$1` with its own value before `awk` runs.
- By default, `awk` splits fields at any run of spaces or tabs, so extra spaces between columns do not matter. With `-F,`, every comma starts a new field, even if two commas are next to each other.
- `print $1 $2` (without a comma) joins the fields with no space. `print $1, $2` puts a space between them.
- For simple jobs, other tools can be easier: `cut` to take columns, `grep` to find lines, `sed` to replace text.

## Try it yourself

1. Print the user names from `/etc/passwd` with `awk -F: '{print $1}' /etc/passwd`.
2. Run `ls -l` and print only the size and the name with `ls -l | awk 'NR > 1 {print $5, $9}'`.
3. Number the lines of a file with `awk '{print NR, $0}' /etc/hostname`.

## Going further

- Built-in variables: `NR` is the line number, `NF` the number of fields, `FS` the input field separator, and `OFS` the output field separator.
- `BEGIN { ... }` runs before the first line. Use it to print a header or set variables: `awk 'BEGIN {FS=":"} {print $1}' /etc/passwd`.
- `printf` formats the output: `awk '{printf "%-8s %6d\n", $1, $4}' employee.txt` lines up the columns.
- `awk` supports `if`, loops and arrays. Count how often each value appears with `awk '{count[$3]++} END {for (d in count) print d, count[d]}' employee.txt`.
- Read the GNU `awk` manual with `info gawk` on systems where `gawk` is installed.

## Related commands

- `cut`: prints selected columns from each line.
- `sed`: finds and replaces text.
- `grep`: prints lines that match a pattern.
- `sort`: sorts lines, often used with `awk` output.
- `tr`: replaces or deletes single characters.
