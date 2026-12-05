# The `banner` command

The `banner` command prints text in large letters made of `#` characters.

## What it does

`banner` takes each argument and prints it as large letters, one argument per block of lines. You can use it to make a title in a script's output, a message on a login screen, or a sign that people can read from far away.

Each line can hold up to 10 characters. `banner` cuts off the rest. Lowercase letters are printed smaller than uppercase letters.

`banner` is not installed by default. On Ubuntu and Debian, install the `sysvbanner` package:

```bash
sudo apt install sysvbanner
```

On other distributions, search the package manager for `banner`, or use `figlet` (see "Related commands").

## Syntax

```bash
banner TEXT...
```

- `TEXT` is the text to print. Each argument starts a new block. Put words in quotes to keep them on the same line.

## Examples

### 1. Print a word

```bash
banner Hi
```

Example output:

```text
#     #
#     #     #
#     #     #
#######     #
#     #     #
#     #     #
#     #     #
```

### 2. Print two words on separate lines

```bash
banner Hello Linux
```

Each word is printed as its own block, one below the other. The lowercase letters are smaller than the first letter.

Example output (shortened):

```text
#     #
#     #  ######  #       #        ####
#     #  #       #       #       #    #
#######  #####   #       #       #    #
#     #  #       #       #       #    #
#     #  #       #       #       #    #
#     #  ######  ######  ######   ####
```

### 3. Print several words on one line

```bash
banner "Intro to" Linux
```

`Intro to` is printed on the first line and `Linux` on the second.

### 4. Text that is too long

```bash
banner 101LinuxCommands
```

Only the first 10 characters, `101LinuxCo`, are printed.

## Tips and common mistakes

- Each letter is 8 columns wide, so 10 characters need a terminal that is at least 80 columns wide.
- Put text with spaces or special characters, such as `!`, in single quotes: `banner 'Hi!'`.

## Related commands

- `figlet`: prints text in large letters with many fonts. Install it with `sudo apt install figlet` or `sudo dnf install figlet`.
- `echo`: prints text in normal size.
- `cmatrix` and `sl`: other fun terminal programs.
