# The `printf` command

The `printf` command prints text in a format that you define, for example with fixed widths or a set number of decimal places.

## What it does

`printf` takes a format string and a list of arguments. The format string is a template. It contains normal text, special characters such as `\n` (new line), and format specifiers such as `%s` or `%d`. Each format specifier is a placeholder that `printf` replaces with the next argument.

Unlike `echo`, `printf` does not add a newline at the end. You add it yourself with `\n`. `printf` also behaves the same way in every shell, so it is the better choice for scripts.

`printf` works like the `printf` function in the C programming language. In Bash, it is built into the shell. There is also a program `/usr/bin/printf`.

## Syntax

```bash
printf FORMAT [ARGUMENT...]
```

- `FORMAT` is the template. Put it in quotes.
- `ARGUMENT` is a value that replaces a format specifier. The first argument goes to the first specifier, the second to the second, and so on.

These are the format specifiers you use most often:

| Specifier | What it prints |
|:---|:---|
| `%s` | A string (text) |
| `%d` | A whole number (integer) |
| `%f` | A decimal number. Shows 6 decimal places by default |
| `%x` | A whole number in hexadecimal (base 16) |
| `%o` | A whole number in octal (base 8) |
| `%e` | A decimal number in scientific notation, such as `1.234568e+04` |
| `%c` | The first character of the argument |
| `%b` | A string, with backslash sequences such as `\n` turned into special characters |
| `%%` | A percent sign |

You can add a width and a precision between the `%` and the letter:

- `%10s` prints the text in a field of 10 characters, aligned to the right.
- `%-10s` does the same, aligned to the left.
- `%05d` pads a number with zeros to 5 digits.
- `%.2f` prints a number with 2 decimal places.

The backslash sequences in the format are the same as with `echo -e`: `\n` (new line), `\t` (tab) and `\\` (backslash).

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-v VAR` | | Saves the result in the shell variable `VAR` instead of printing it (Bash only) |

## Examples

### 1. Print a line of text

```bash
printf "Hello, %s\n" "Alex"
```

Example output:

```text
Hello, Alex
```

`%s` is replaced by `Alex`, and `\n` ends the line.

### 2. Combine text and numbers

```bash
printf "%s is %d years old\n" Alex 34
```

Example output:

```text
Alex is 34 years old
```

### 3. Round a number

```bash
printf "%.2f\n" 3.14159
```

Example output:

```text
3.14
```

### 4. Print a table with aligned columns

```bash
printf "%-10s %6s\n" Item Price
printf "%-10s %6.2f\n" Apples 1.5 Bread 2.25 Milk 0.99
```

Example output:

```text
Item        Price
Apples       1.50
Bread        2.25
Milk         0.99
```

`%-10s` puts each name in a column of 10 characters, aligned to the left. `%6.2f` puts each price in a column of 6 characters with two decimal places. The second command has six arguments but only two specifiers, so `printf` uses the format three times.

### 5. Print each argument on its own line

```bash
printf "%s\n" one two three
```

Example output:

```text
one
two
three
```

### 6. Pad numbers with zeros

```bash
printf "file_%03d.txt\n" 1 2 10
```

Example output:

```text
file_001.txt
file_002.txt
file_010.txt
```

This is useful for file names that sort in the right order.

### 7. Print a percent sign and other number formats

```bash
printf "Done: %d%%\n" 75
printf "%d in hex is %x\n" 255 255
```

Example output:

```text
Done: 75%
255 in hex is ff
```

### 8. Save the result in a variable

```bash
printf -v greeting "Hello, %s" "Alex"
echo "$greeting"
```

Example output:

```text
Hello, Alex
```

## Tips and common mistakes

- `printf` does not add a newline. If you forget `\n`, the shell prompt appears on the same line as the output.
- Put the format in quotes. Without quotes, the shell removes the backslashes before `printf` sees them.
- Do not put a variable directly in the format, as in `printf "$text"`. If the text contains `%` or `\`, the output is wrong. Use `printf "%s\n" "$text"` instead.
- If an argument is not a number, `%d` prints an error such as `printf: abc: invalid number` and uses `0`.
- If there are fewer arguments than specifiers, `printf` uses an empty string or `0` for the missing ones.
- Decimal numbers use a dot (`3.14`). In some language settings (locales), `printf` expects a comma instead.

## Try it yourself

1. Print your user name and home directory with `printf "User: %s\nHome: %s\n" "$USER" "$HOME"`.
2. Print the numbers 1 to 5 with three digits each, using `printf "%03d\n" 1 2 3 4 5`.
3. Make a small table of three items and their prices with aligned columns.

## Going further

- `%q` prints a string with quotes or backslashes so that it can be used again as shell input, for example `printf "%q\n" "my file.txt"` prints `my\ file.txt`.
- In Bash, `printf "%(%Y-%m-%d)T\n" -1` prints today's date without running `date`.
- `%e` and `%g` print numbers in scientific notation. Upper case versions (`%X`, `%E`, `%G`) use capital letters.

## Related commands

- `echo`: prints text with a newline at the end. It is shorter for simple messages.
- `column`: lines up text into columns.
- `seq`: prints sequences of numbers and also accepts a format with `-f`.
- `date`: prints the date and time in a format you choose.
