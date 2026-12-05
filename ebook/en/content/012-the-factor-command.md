# The `factor` command

The `factor` command prints the prime factors of one or more whole numbers.

## What it does

A prime number can only be divided evenly by 1 and by itself, such as 2, 3, 5 and 7. Every whole number greater than 1 is a product of prime numbers. These are its prime factors. For example, 12 is 2 x 2 x 3.

`factor` takes one or more positive whole numbers and prints each number, a colon, and its prime factors from smallest to largest. If a number is prime, the only factor is the number itself.

If you give no numbers, `factor` reads them from the standard input, for example from a pipe or from the keyboard. `factor` is part of GNU coreutils and is installed on almost every Linux system.

## Syntax

```bash
factor [OPTION] [NUMBER...]
```

- `OPTION` changes how the factors are printed.
- `NUMBER` is a positive whole number. You can give several. If you leave it out, `factor` reads numbers from the standard input.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-h` | `--exponents` | Prints repeated factors as a power, for example `2^3` instead of `2 2 2` |
| | `--help` | Shows the help message and exits |
| | `--version` | Shows the version and exits |

## Examples

### 1. Factor one number

```bash
factor 50
```

Example output:

```text
50: 2 5 5
```

50 is 2 x 5 x 5.

### 2. Check whether a number is prime

```bash
factor 17
```

Example output:

```text
17: 17
```

When the only factor is the number itself, the number is prime.

### 3. Factor several numbers at once

```bash
factor 12 75 100
```

Example output:

```text
12: 2 2 3
75: 3 5 5
100: 2 2 5 5
```

### 4. Show repeated factors as powers

```bash
factor -h 360
```

Example output:

```text
360: 2^3 3^2 5
```

This means 360 is 2 x 2 x 2 x 3 x 3 x 5. The `-h` option is available in recent versions of coreutils.

### 5. Read numbers from a pipe

```bash
echo 84 | factor
```

Example output:

```text
84: 2 2 3 7
```

### 6. Factor a large number

```bash
factor 1234567890123
```

Example output:

```text
1234567890123: 3 3541 116216501
```

`factor` is fast even for large numbers.

## Tips and common mistakes

- `factor` accepts only positive whole numbers. A negative number or text gives an error such as `factor: 'abc' is not a valid positive integer`.
- `factor 1` and `factor 0` print the number with no factors, because 0 and 1 have no prime factors.
- To find the prime numbers in a range, combine `factor` with `seq` and `awk`: `seq 1 20 | factor | awk 'NF==2 {print $2}'` prints the prime numbers from 1 to 20, because a prime has exactly one factor.

## Try it yourself

1. Run `factor 2026` and check the result by multiplying the factors with `bc`.
2. Find out whether 97 is a prime number.
3. Run `seq 10 15 | factor` to factor six numbers at once.

## Related commands

- `bc`: a command-line calculator.
- `seq`: prints a sequence of numbers.
- `expr`: evaluates simple integer expressions.
