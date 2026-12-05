# The `column` command

The `column` command arranges text into neat columns or into a table.

## What it does

`column` reads lines from a file or from standard input and lays them out in columns. It has two main uses.

Without options, it takes a list (one item per line) and spreads the items over several columns, the way `ls` shows file names. This saves space on the screen.

With `-t`, it turns each line into a row of a table. It splits each line into fields, then pads the fields with spaces so that the columns line up. By default, fields are separated by spaces or tabs. Use `-s` to choose another separator, such as a comma or a colon. This makes CSV files and command output much easier to read.

`column` is part of the `util-linux` package, which is installed on almost every Linux system.

## Syntax

```bash
column [OPTIONS] [FILE...]
```

- `OPTIONS` choose between list mode and table mode, and set separators and widths.
- `FILE` is one or more files to format. If you leave it out, `column` reads standard input.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-t` | `--table` | Creates a table, with one row per input line |
| `-s SEP` | `--separator=SEP` | Sets the characters that separate fields in the input (used with `-t`) |
| `-o SEP` | `--output-separator=SEP` | Sets the text placed between columns in the output. The default is two spaces |
| `-N NAMES` | `--table-columns=NAMES` | Adds a header row. Give the names separated by commas |
| `-R COLUMNS` | `--table-right=COLUMNS` | Aligns the given columns to the right, for example numbers |
| `-c WIDTH` | `--output-width=WIDTH` | Sets the width of the output in characters |
| `-x` | `--fillrows` | Fills rows first, then columns (list mode) |
| `-L` | `--keep-empty-lines` | Keeps empty lines instead of removing them |
| `-J` | `--json` | Prints the table as JSON (needs `-N` for the column names) |

## Examples

### 1. Spread a list over several columns

```bash
printf "apple\nbanana\ncherry\ndate\nelderberry\nfig\ngrape\nkiwi\nlemon\nmango\n" > fruits.txt
column -c 60 fruits.txt
```

Example output:

```text
apple           elderberry      lemon
banana          fig             mango
cherry          grape
date            kiwi
```

`column` fills the first column from top to bottom, then the next one. The `-c 60` option limits the width to 60 characters. Without it, `column` uses the width of your terminal.

### 2. Fill rows instead of columns

```bash
column -x -c 60 fruits.txt
```

Example output:

```text
apple           banana          cherry
date            elderberry      fig
grape           kiwi            lemon
mango
```

### 3. Turn a CSV file into a table

```bash
printf "Name,Age,City\nalex,34,Berlin\nmaria,29,Madrid\nsam,41,Oslo\n" > people.csv
column -t -s, people.csv
```

Example output:

```text
Name   Age  City
alex   34   Berlin
maria  29   Madrid
sam    41   Oslo
```

`-t` creates a table, and `-s,` tells `column` that the fields are separated by commas.

### 4. Add a separator between the columns

```bash
column -t -s, -o " | " people.csv
```

Example output:

```text
Name  | Age | City
alex  | 34  | Berlin
maria | 29  | Madrid
sam   | 41  | Oslo
```

### 5. Show part of `/etc/passwd` as a table

The file `/etc/passwd` lists the user accounts. Its fields are separated by colons.

```bash
cut -d: -f1,6,7 /etc/passwd | head -5 | column -t -s:
```

Example output:

```text
root    /root      /bin/bash
daemon  /usr/sbin  /usr/sbin/nologin
bin     /bin       /usr/sbin/nologin
sys     /dev       /usr/sbin/nologin
sync    /bin       /bin/sync
```

The columns show the user name, the home directory and the login shell.

### 6. Add a header and align numbers to the right

```bash
tail -n +2 people.csv | column -t -s, -N NAME,AGE,CITY -R AGE
```

Example output:

```text
NAME   AGE  CITY
alex    34  Berlin
maria   29  Madrid
sam     41  Oslo
```

`tail -n +2` removes the first line of the file (the old header). `-N` adds new column names, and `-R AGE` aligns the `AGE` column to the right.

### 7. Make command output easier to read

```bash
mount | column -t
```

The output of `mount` has fields of different lengths. `column -t` lines them up so that each field starts at the same position.

## Tips and common mistakes

- `-s` only works together with `-t`. Without `-t`, `column` is in list mode and ignores fields.
- `column` does not understand quoted CSV fields. A value such as `"Berlin, Germany"` is split at the comma.
- Older versions of `column` do not have options such as `-N`, `-R`, `-o` or `-J`. Run `column --help` to see what your version supports.
- Very wide tables still wrap in a narrow terminal. Pipe the output to `less -S` to scroll sideways.

## Try it yourself

1. Run `ls /usr/bin | column -c 80` to show the program names in columns.
2. Create a small CSV file with three columns and show it as a table with `column -t -s,`.
3. Add `-o " | "` to the same command and look at the result.

## Going further

- `column -t -s, -N name,age,city -J` prints the table as JSON, which other programs can read.
- `-H COLUMNS` (`--table-hide`) hides columns, and `-O COLUMNS` (`--table-order`) changes their order.
- `-T COLUMNS` (`--table-truncate`) and `-W COLUMNS` (`--table-wrap`) shorten or wrap long text in the given columns.

## Related commands

- `cut`: takes out fields from each line.
- `paste`: joins files side by side.
- `sort`: sorts lines of text.
- `printf`: prints text with exact widths and alignment.
- `awk`: processes text in fields and can print formatted tables.
