# The `cal` command

The `cal` command shows a calendar for a month or a year in the terminal.

## What it does

Run `cal` with no options to see the current month, with today's date highlighted. You can also ask for another month, a whole year, or the months around today.

On Ubuntu and Debian, `cal` is not always installed. If you see `cal: command not found`, install the `ncal` package:

```bash
sudo apt install ncal
```

On Fedora and Red Hat Enterprise Linux, `cal` is part of the `util-linux` package and is usually already installed. The two versions show the same calendar, but a few options are different. See the tips below.

## Syntax

```bash
cal [OPTIONS] [[MONTH] YEAR]
```

- `OPTIONS` choose how many months to show and how.
- `MONTH` is a number from 1 to 12. If you give a month, you must also give the year.
- `YEAR` is the full year, for example `2027`. With only a year, `cal` shows all twelve months of that year.

## Common options

The options below are for the `ncal` package on Ubuntu and Debian.

| Option | Long form | What it does |
|:---|:---|:---|
| `-1` | | Shows only one month. This is the default |
| `-3` | | Shows the previous, current and next month |
| `-y` | | Shows the whole year |
| `-j` | | Shows the day of the year (1-366) instead of the day of the month |
| `-m MONTH` | | Shows MONTH of the current year, as a number or a name such as `feb` |
| `-A NUMBER` | | Also shows NUMBER months after the month you chose |
| `-B NUMBER` | | Also shows NUMBER months before the month you chose |
| `-d YYYY-MM` | | Acts as if the current month is YYYY-MM |

## Examples

### 1. Show the current month

```bash
cal
```

Example output:

```text
   December 2026
Su Mo Tu We Th Fr Sa
       1  2  3  4  5
 6  7  8  9 10 11 12
13 14 15 16 17 18 19
20 21 22 23 24 25 26
27 28 29 30 31
```

In a terminal, today's date is highlighted.

### 2. Show a specific month

```bash
cal 2 2027
```

Example output:

```text
   February 2027
Su Mo Tu We Th Fr Sa
    1  2  3  4  5  6
 7  8  9 10 11 12 13
14 15 16 17 18 19 20
21 22 23 24 25 26 27
28
```

Give the month first and then the full year.

### 3. Show the months around today

```bash
cal -3
```

Example output:

```text
   November 2026         December 2026          January 2027
Su Mo Tu We Th Fr Sa  Su Mo Tu We Th Fr Sa  Su Mo Tu We Th Fr Sa
 1  2  3  4  5  6  7         1  2  3  4  5                  1  2
 8  9 10 11 12 13 14   6  7  8  9 10 11 12   3  4  5  6  7  8  9
15 16 17 18 19 20 21  13 14 15 16 17 18 19  10 11 12 13 14 15 16
22 23 24 25 26 27 28  20 21 22 23 24 25 26  17 18 19 20 21 22 23
29 30                 27 28 29 30 31        24 25 26 27 28 29 30
                                            31
```

### 4. Show a whole year

```bash
cal 2027
```

This prints all twelve months of 2027, three months per row. Use `cal -y` for the current year.

### 5. Show the day of the year

```bash
cal -j 12 2026
```

Example output:

```text
       December 2026
 Su  Mo  Tu  We  Th  Fr  Sa
        335 336 337 338 339
340 341 342 343 344 345 346
347 348 349 350 351 352 353
354 355 356 357 358 359 360
361 362 363 364 365
```

Each day shows its number in the year. For example, 31 December 2026 is day 365.

### 6. Show a month and the months after it

```bash
cal -A 2 12 2026
```

This shows December 2026 and the two months after it, January and February 2027.

## Tips and common mistakes

- `cal 2027` shows the whole year, but `cal 12` shows the year 12 (almost 2,000 years ago), not December. To see December of this year, use `cal 12 2026` or `cal -m 12` on Ubuntu.
- On Fedora, `cal -m` means "start the week on Monday", not "show this month". Use `cal 12 2026` there, which works on every system.
- On Fedora, the long form options such as `--three` and `--year` also work. The `ncal` version on Ubuntu only accepts the short options.
- `ncal`, from the same package on Ubuntu, shows the calendar turned on its side, with the weekdays in the first column. Run `ncal -b` to get the usual layout, and add `-M` to start the week on Monday.

## Try it yourself

1. Run `cal` and find today's date.
2. Find out on which weekday your birthday falls next year, for example `cal 6 2027`.
3. Run `cal -3` to see last month, this month and next month side by side.

## Related commands

- `date`: shows the current date and time, or a date you describe.
- `ncal`: shows the calendar in another layout (Ubuntu and Debian).
- `timedatectl`: shows the time zone and clock settings.
