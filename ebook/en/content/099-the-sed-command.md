# The `sed` command

The `sed` command edits text line by line as it passes through, most often to find and replace text.

## What it does

`sed` stands for stream editor. It reads text from a file or from a pipe, changes it with the commands you give, and prints the result. You do not open the file in an editor, so `sed` works well in scripts and in pipelines.

The command you use most often is substitution, written `s/OLD/NEW/`. It replaces the text `OLD` with `NEW`. Other simple commands print lines (`p`) or delete lines (`d`).

By default, `sed` prints every line to the screen, changed or not, and does not change the file. To change the file itself, use the `-i` option.

## Syntax

```bash
sed [OPTIONS] 'SCRIPT' [FILE...]
```

- `OPTIONS` change how `sed` works, for example `-i` to edit the file in place.
- `SCRIPT` is the `sed` command to run, such as `s/cat/dog/`. Put it in single quotes so the shell does not change it.
- `FILE` is one or more files to read. If you leave it out, `sed` reads from standard input (for example, from a pipe).

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-i` | `--in-place` | Changes the file itself instead of printing the result |
| `-i.bak` | `--in-place=.bak` | Changes the file and keeps a copy of the original with `.bak` added to the name |
| `-n` | `--quiet` | Prints only the lines you ask for with the `p` command |
| `-E` | `--regexp-extended` | Uses extended regular expressions, so special characters such as `+`, `?` and `( )` work without a backslash |
| `-e SCRIPT` | `--expression=SCRIPT` | Adds a command. Use it several times to run several commands |

## Examples

The examples use this file, `pets.txt`:

```text
The cat sat on the mat.
The cat is black.
A dog barks.
```

### 1. Replace a word

```bash
sed 's/cat/dog/' pets.txt
```

Example output:

```text
The dog sat on the mat.
The dog is black.
A dog barks.
```

The file `pets.txt` does not change. `sed` only prints the new text.

### 2. Replace every match on a line

Without the `g` flag, `sed` replaces only the first match on each line. Add `g` (global) to replace all of them.

```bash
echo "cat cat cat" | sed 's/cat/dog/g'
```

Example output:

```text
dog dog dog
```

Without `g`, the output is `dog cat cat`.

### 3. Change a file and keep a backup

This example uses a file named `config.txt`:

```text
port=8080
host=localhost
# debug=true

user=alex
```

```bash
sed -i.bak 's/8080/9090/' config.txt
```

This replaces `8080` with `9090` in `config.txt`. The original file is saved as `config.txt.bak`. Use `-i` without `.bak` if you do not want a backup.

### 4. Delete lines

This deletes comment lines (lines that start with `#`) and prints the rest.

```bash
sed '/^#/d' config.txt
```

Example output:

```text
port=9090
host=localhost

user=alex
```

`/^#/` selects the lines, and `d` deletes them. Use `'/^$/d'` to delete empty lines.

### 5. Print only some lines

```bash
sed -n '2,3p' pets.txt
```

Example output:

```text
The cat is black.
A dog barks.
```

`-n` turns off the normal output, and `2,3p` prints lines 2 to 3. Use `sed -n '/cat/p' pets.txt` to print only lines that contain `cat`.

### 6. Replace text that contains slashes

You can use another character, such as `|`, to separate the parts of the `s` command. This is easier to read when the text contains `/`.

```bash
echo "/usr/local/bin" | sed 's|/usr/local|/opt|'
```

Example output:

```text
/opt/bin
```

## Tips and common mistakes

- Always test a command without `-i` first. Check the output, then add `-i` (or `-i.bak`) to change the file.
- Use single quotes around the script. In double quotes, the shell changes `$` and other characters before `sed` sees them.
- The search text is a regular expression. A dot (`.`) means "any character", so write `\.` to match a real dot.
- Add `I` after the last slash to ignore case: `sed 's/cat/dog/I'`. This works in GNU `sed` on Linux.
- On macOS, `sed -i` needs an argument, for example `sed -i '' 's/a/b/' FILE`. The examples here are for GNU `sed` on Linux.

## Try it yourself

1. Run `echo "Hello World" | sed 's/World/Linux/'`.
2. Print lines 1 to 5 of `/etc/passwd` with `sed -n '1,5p' /etc/passwd`.
3. Copy a file with `cp /etc/hostname ~/host.txt`, change it with `sed -i 's/^/name: /' ~/host.txt`, and look at the result with `cat ~/host.txt`.

## Going further

- Run several commands at once: `sed -e 's/cat/dog/' -e '/^$/d' FILE`.
- Use `&` in the replacement to insert the matched text: `echo "port 8080" | sed 's/[0-9][0-9]*/[&]/'` prints `port [8080]`.
- With `-E`, parentheses capture text that you can reuse with `\1`, `\2`: `echo "alex smith" | sed -E 's/(\w+) (\w+)/\2 \1/'` prints `smith alex`.
- Change many files at once with `find`: `find . -name "*.txt" -exec sed -i 's/old/new/g' {} +`.
- The full manual is at [https://www.gnu.org/software/sed/manual/sed.html](https://www.gnu.org/software/sed/manual/sed.html).

## Related commands

- `grep`: prints lines that match a pattern.
- `awk`: works with columns of text and can do calculations.
- `tr`: replaces or deletes single characters.
- `cut`: prints selected columns from each line.
- `find`: finds files, often used together with `sed -i`.
