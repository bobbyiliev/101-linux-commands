# The `echo` command

The `echo` command prints text to the terminal.

## What it does

`echo` prints its arguments, separated by single spaces, and adds a newline at the end. It is one of the most used commands in shell scripts. You use it to show messages, print the value of variables, and write text into files.

The shell processes the text before `echo` sees it. It replaces variables such as `$HOME` with their values, replaces wildcards such as `*.txt` with matching file names, and joins words that are separated by several spaces. Quotes control this: double quotes (`"..."`) keep spaces and still replace variables, and single quotes (`'...'`) keep the text exactly as written.

By default, `echo` prints a backslash followed by a letter, such as `\n`, as two normal characters. Add the `-e` option to turn these into special characters, for example a new line or a tab.

In Bash, `echo` is built into the shell. There is also a program `/usr/bin/echo`, which behaves almost the same way.

## Syntax

```bash
echo [OPTIONS] [STRING...]
```

- `OPTIONS` control the newline at the end and the handling of backslashes.
- `STRING` is the text to print. You can give several strings, and `echo` puts one space between them. With no string, `echo` prints an empty line.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-n` | | Does not print the newline at the end |
| `-e` | | Turns backslash sequences such as `\n` and `\t` into special characters |
| `-E` | | Prints backslash sequences as normal text. This is the default |

With `-e`, these are the most useful sequences:

- `\n`: a new line.
- `\t`: a tab.
- `\\`: one backslash.
- `\c`: stops the output there, without a newline.
- `\e` or `\033`: the escape character, used for colors (see "Going further").

## Examples

### 1. Print a message

```bash
echo "Hello, World"
```

Example output:

```text
Hello, World
```

### 2. Print the value of a variable

```bash
echo "Your home directory is $HOME"
```

Example output:

```text
Your home directory is /home/alex
```

The shell replaces `$HOME` with its value before `echo` runs.

### 3. See the difference between double and single quotes

```bash
echo 'Your home directory is $HOME'
```

Example output:

```text
Your home directory is $HOME
```

Inside single quotes, the shell does not replace variables, so `$HOME` is printed as it is.

### 4. Keep extra spaces

```bash
echo Hello     World
echo "Hello     World"
```

Example output:

```text
Hello World
Hello     World
```

Without quotes, the shell splits the text into two words, and `echo` prints them with one space. With quotes, the text is one argument and the spaces stay.

### 5. Use new lines and tabs

```bash
echo -e "Name:\tAlex\nCity:\tBerlin"
```

Example output:

```text
Name:   Alex
City:   Berlin
```

Without `-e`, `echo` prints `Name:\tAlex\nCity:\tBerlin` as it is.

### 6. Print without a newline at the end

```bash
echo -n "Enter your name: "
read name
```

The cursor stays on the same line after the message, so the user types the answer right after it.

### 7. Write text to a file

```bash
echo "first line" > notes.txt
echo "second line" >> notes.txt
cat notes.txt
```

Example output:

```text
first line
second line
```

`>` creates the file or replaces its content. `>>` adds the text to the end of the file.

### 8. Print the output of a command

```bash
echo "Today is $(date +%A)"
```

Example output:

```text
Today is Tuesday
```

The shell runs the command inside `$( )` and puts its output in the text. This is called command substitution.

## Tips and common mistakes

- Always put variables in double quotes, for example `echo "$name"`. Without quotes, extra spaces disappear and a `*` in the value is replaced by file names.
- Be careful with `>`. `echo "text" > important.txt` replaces everything in the file. Use `>>` to add to it.
- In a `sh` script, `echo` can behave differently. On Ubuntu and Debian, `/bin/sh` is `dash`, which always handles backslashes and prints `-e` as text. Use `printf` when you need the same result in every shell.
- To print an error message, send it to standard error with `>&2`: `echo "Error: file not found" >&2`.
- To write to a file that only root can change, `sudo echo "text" > /etc/file` does not work, because the redirection runs as your user. Use `echo "text" | sudo tee /etc/file` instead.

## Try it yourself

1. Run `echo $USER` and `echo $SHELL` to see your user name and your shell.
2. Run `echo *` in your home directory and compare the result with `ls`.
3. Create a file with three lines using `echo` and `>>`, then show it with `cat`.

## Going further

- `echo -e "\e[32mGreen text\e[0m"` prints text in color. The code `32` means green, `31` red, `33` yellow and `1` bold. `\e[0m` resets the color.
- `echo -e "Progress: 50%\r"` returns the cursor to the start of the line with `\r`, so the next output overwrites it. Scripts use this for simple progress indicators.
- `echo "$PATH" | tr ':' '\n'` prints each directory of your `PATH` on its own line.

## Related commands

- `printf`: prints formatted text and works the same way in every shell.
- `cat`: prints the content of files.
- `tee`: writes its input to a file and to the terminal at the same time.
- `read`: reads a line of input from the user.
