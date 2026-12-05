# The `yes` command

The `yes` command prints the same line again and again until you stop it.

## What it does

With no arguments, `yes` prints the letter `y` on every line, without end. If you give it text, it prints that text instead. Press `Ctrl+C` to stop it.

The main use of `yes` is to answer questions from other commands. Some programs ask "Are you sure? (y/n)" before they do something. If you pipe `yes` into such a program, every question gets the answer `y`.

## Syntax

```bash
yes [STRING]...
```

- `STRING` is the text to print. If you give several words, `yes` prints them on one line, separated by spaces. If you leave it out, `yes` prints `y`.

`yes` has no other options than `--help` and `--version`.

## Examples

### 1. Print `y` without end

```bash
yes
```

Example output:

```text
y
y
y
y
...
```

Press `Ctrl+C` to stop it.

### 2. Print your own text

```bash
yes hello world
```

Example output:

```text
hello world
hello world
hello world
...
```

### 3. Print a limited number of lines

Pipe `yes` into `head` to stop after a number of lines.

```bash
yes | head -3
```

Example output:

```text
y
y
y
```

### 4. Answer every question with yes

`rm -i` asks before it deletes each file. `yes` answers all the questions.

```bash
yes | rm -i *.tmp
```

### 5. Answer every question with no

```bash
yes n | cp -i backup/*.txt .
```

`cp -i` asks before it overwrites a file. Here every answer is `n`, so no file is overwritten.

## Tips and common mistakes

- Be careful when you pipe `yes` into a command that deletes or changes files. It says yes to every question, including the ones you did not expect.
- Many commands have their own option to skip the questions, for example `apt install -y` or `rm -f`. Use that option when it exists.
- `yes` writes very fast. Do not send its output to a file without a limit such as `head`, or the file fills your disk.

## Try it yourself

1. Run `yes` and stop it with `Ctrl+C`.
2. Run `yes Linux | head -5`.

## Related commands

- `echo`: prints a line of text once.
- `head`: shows only the first lines of its input.
- `seq`: prints a sequence of numbers.
