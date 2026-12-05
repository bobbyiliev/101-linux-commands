# The `bc` command

The `bc` command is a calculator for the command line that can work with decimal numbers, variables and math functions.

## What it does

`bc` stands for "basic calculator". It reads math expressions, calculates them and prints the result. It can use numbers of any size and as many decimal places as you ask for.

You can use `bc` in two ways. In interactive mode, you start `bc`, type expressions one per line, and type `quit` to exit. In scripts, you send an expression to `bc` with `echo` and a pipe (`|`), and it prints only the result.

By default, `bc` works with whole numbers. `10/3` gives `3`. To get decimal places, set the variable `scale` to the number of digits you want after the decimal point, or start `bc` with `-l`, which sets `scale` to 20 and loads extra math functions.

## Syntax

```bash
bc [OPTIONS] [FILE...]
```

- `OPTIONS` change how `bc` starts, for example `-l` for the math library.
- `FILE` is a file with `bc` expressions to run. If you leave it out, `bc` reads from the keyboard or from a pipe.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-l` | `--mathlib` | Loads the math library and sets `scale` to 20 |
| `-q` | `--quiet` | Does not print the welcome text in interactive mode |
| `-i` | `--interactive` | Forces interactive mode |
| `-s` | `--standard` | Treats extensions to the POSIX standard as errors |
| `-w` | `--warn` | Prints a warning for extensions to the POSIX standard |
| `-v` | `--version` | Shows the version and exits |
| `-h` | `--help` | Shows the help message |

## Examples

### 1. Do a quick calculation

```bash
echo "11+5" | bc
```

Example output:

```text
16
```

`bc` knows `+`, `-`, `*`, `/`, `%` (remainder) and `^` (power). Put the expression in quotes, so the shell does not treat characters such as `*` as special.

### 2. Get decimal places

```bash
echo "10/3" | bc
echo "scale=2; 10/3" | bc
```

Example output:

```text
3
3.33
```

Without `scale`, `bc` cuts off the decimal part. With `scale=2`, it keeps two digits after the decimal point. The semicolon (`;`) separates two statements on one line.

### 3. Use the math library

```bash
echo "10/3" | bc -l
```

Example output:

```text
3.33333333333333333333
```

The `-l` option sets `scale` to 20 and adds these functions: `s(x)` (sine), `c(x)` (cosine), `a(x)` (arctangent), `l(x)` (natural logarithm) and `e(x)` (e to the power of x). The angles are in radians.

### 4. Calculate a square root and a power

```bash
echo "scale=3; sqrt(2)" | bc
echo "2^10" | bc
```

Example output:

```text
1.414
1024
```

`sqrt` works without `-l`, but you need to set `scale` to see decimal places.

### 5. Use the calculator interactively

```bash
bc -q
```

Then type expressions and press `Enter` after each one:

```text
price=19.99
price*3
59.97
quit
```

Variables keep their values until you quit. Without `-q`, `bc` first prints a short copyright text.

### 6. Convert between number bases

```bash
echo "obase=2; 10" | bc
echo "ibase=16; FF" | bc
```

Example output:

```text
1010
255
```

`obase` sets the base of the output, and `ibase` sets the base of the input. Write hexadecimal digits in capital letters (`FF`, not `ff`).

### 7. Compare numbers in a script

```bash
echo "3.5 > 2.1" | bc
```

Example output:

```text
1
```

A comparison prints `1` if it is true and `0` if it is false. This is useful in shell scripts, because the shell itself cannot compare decimal numbers:

```bash
if [ "$(echo "3.5 > 2.1" | bc)" -eq 1 ]; then echo "bigger"; fi
```

### 8. Use a variable from the shell

```bash
total=250
echo "scale=2; $total * 0.19" | bc
```

Example output:

```text
47.50
```

Use double quotes, so that the shell replaces `$total` with its value before `bc` runs.

## Tips and common mistakes

- If you get a whole number when you expect decimals, set `scale` or use `bc -l`.
- `scale` affects division, square roots and functions. Addition and multiplication keep the decimal places of the numbers you give, for example `1.5 * 4` gives `6.0`.
- `bc` prints numbers smaller than 1 without the leading zero, for example `.3` for `0.1+0.2`.
- Division by zero prints `Runtime error (func=(main), adr=...): Divide by zero`.
- Set `obase` before `ibase`. After you change `ibase`, every number you type, including the value for `obase`, is read in the new base.

## Try it yourself

1. Use `echo "..." | bc` to calculate `365 * 24`, the number of hours in a year.
2. Calculate `22/7` with 5 decimal places.
3. Start `bc -q`, set `x=12`, calculate `x^2` and `x%5`, then type `quit`.

## Going further

- `bc` has `if`, `while` and `for` statements, and you can define your own functions with `define`. Save them in a file and run it with `bc -l myfile.bc`.
- The shell can do integer math itself with `$(( ))`, for example `echo $((7 * 6))`. Use `bc` when you need decimal numbers.
- Logical operators are also available: `&&` (and), `||` (or) and `!` (not). Like comparisons, they return `1` or `0`.
- The POSIX standard allows comparisons only inside `if`, `while` and `for`. GNU `bc` allows them anywhere, but with `-s` they cause an error and with `-w` a warning.

## Related commands

- `expr`: evaluates simple integer expressions.
- `factor`: prints the prime factors of a number.
- `awk`: can also do decimal math, for example `awk 'BEGIN { print 10/3 }'`.
- `echo`: prints text, often used to send expressions to `bc`.
