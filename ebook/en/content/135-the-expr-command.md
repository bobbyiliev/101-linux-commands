# The `expr` command

The `expr` command calculates an expression, such as a sum or a comparison, and prints the result.

## What it does

`expr` takes an expression as a list of arguments, works out the result and prints it. It can do whole-number arithmetic (add, subtract, multiply, divide and find the remainder), compare values, and work with strings: find their length, cut out part of them, or match them against a pattern.

Each number and each operator must be a separate argument, so you put spaces around them: `expr 7 + 14`, not `expr 7+14`. Some operators, such as `*`, `<` and `>`, have a special meaning in the shell. You must put a backslash before them or quote them.

`expr` is an old tool from the time when shells could not do arithmetic. In Bash and other modern shells, `$(( ))` is faster and easier to use for numbers. You still see `expr` in older scripts and in scripts written for very basic shells.

## Syntax

```bash
expr EXPRESSION
```

- `EXPRESSION` is made of values and operators, each one a separate argument.

The most common operators are:

| Operator | What it does |
|:---|:---|
| `A + B`, `A - B` | Adds or subtracts |
| `A \* B` | Multiplies (the `*` needs a backslash) |
| `A / B` | Divides and drops the remainder, so `20 / 6` gives `3` |
| `A % B` | Gives the remainder of the division, so `20 % 6` gives `2` |
| `A = B`, `A != B` | Prints `1` if the comparison is true, `0` if it is false |
| `A \< B`, `A \> B` | Compares numbers or strings (the `<` and `>` need a backslash) |
| `length STRING` | Prints the number of characters in `STRING` |
| `substr STRING POS LEN` | Prints `LEN` characters of `STRING`, starting at position `POS` (the first character is 1) |
| `index STRING CHARS` | Prints the position of the first character in `STRING` that is one of `CHARS` |
| `STRING : REGEX` | Matches `STRING` against the pattern `REGEX` from the start |

## Examples

### 1. Add two numbers

```bash
expr 7 + 14
```

Example output:

```text
21
```

### 2. Multiply two numbers

```bash
expr 7 \* 8
```

Example output:

```text
56
```

The backslash stops the shell from treating `*` as a wildcard.

### 3. Divide and get the remainder

```bash
expr 20 / 6
expr 20 % 6
```

Example output:

```text
3
2
```

`expr` only works with whole numbers. The result of the division is rounded down.

### 4. Add one to a variable in a script

```bash
count=1
count=$(expr $count + 1)
echo $count
```

Example output:

```text
2
```

`$( )` runs `expr` and stores its output in the variable.

### 5. Compare two numbers

```bash
x=10
y=20
expr $x \< $y
```

Example output:

```text
1
```

`1` means true. `expr $x = $y` prints `0`, because the values are not equal.

### 6. Find the length of a string

```bash
expr length "HelloWorld"
```

Example output:

```text
10
```

### 7. Cut out part of a string

```bash
expr substr "HelloWorld" 6 5
```

Example output:

```text
World
```

This takes 5 characters, starting at the 6th character.

### 8. Match a pattern

```bash
expr "report.txt" : '\(.*\)\.txt'
```

Example output:

```text
report
```

The part of the pattern inside `\(` and `\)` is printed. Without them, `expr` prints the number of characters that match, for example `expr alphabet : alpha` prints `5`.

## Tips and common mistakes

- Put spaces around every operator. `expr 7+14` prints `7+14`, because `expr` sees a single string.
- Always escape `*`. In a directory with files, `expr 7 * 8` fails with an error such as `syntax error: unexpected argument 'notes.txt'`, because the shell replaces `*` with the file names.
- `expr` only works with whole numbers. `expr 3.5 + 1` prints `expr: non-integer argument`. Use `bc` for decimal numbers.
- `expr` returns exit status `1` when the result is `0` or empty. In a script with `set -e`, this can stop the script even though the calculation worked.
- In Bash, prefer `$(( ))`. For example, `echo $((7 * 8))` prints `56` and needs no backslash.

## Try it yourself

1. Use `expr` to calculate `100 - 37` and `100 % 7`.
2. Store your user name in a variable with `name=$USER`, then print its length with `expr length "$name"`.
3. Compare the result of `expr 15 / 4` with `echo $((15 / 4))`.

## Related commands

- `bc`: a calculator that works with decimal numbers.
- `let`: a Bash built-in command for arithmetic.
- `test`: checks conditions and compares values, often written as `[ ]`.
- `seq`: prints a sequence of numbers.
