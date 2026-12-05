# The `date` command

The `date` command shows the current date and time, or a date you describe, in the format you choose.

## What it does

Run `date` with no options to print the current date, time and time zone of the system. You can change the output with a format string that starts with `+`, for example `date +%F` prints only the date as `2026-12-05`.

`date` can also show a date other than now. You can describe it in words, such as `tomorrow` or `2 weeks ago`, or ask for the time a file was last changed. This is useful in shell scripts, for example to put the date in the name of a backup file.

`date` can also set the system clock, but only the root user can do that. On most modern systems the clock is set automatically from the network, and `timedatectl` is the better tool to change the time or time zone.

## Syntax

```bash
date [OPTIONS] [+FORMAT]
```

- `OPTIONS` choose which date to show, or set the clock.
- `+FORMAT` controls how the date is printed. It starts with `+` and contains format codes such as `%Y` (year) or `%H` (hour). Put it in quotes if it contains spaces.

### Format codes

These are the codes you use most often in `+FORMAT`:

| Code | Meaning | Example |
|:---|:---|:---|
| `%Y` | Year | `2026` |
| `%m` | Month (01-12) | `12` |
| `%d` | Day of the month (01-31) | `05` |
| `%H` | Hour, 24-hour clock (00-23) | `14` |
| `%I` | Hour, 12-hour clock (01-12) | `02` |
| `%M` | Minute (00-59) | `07` |
| `%S` | Second (00-60) | `09` |
| `%p` | AM or PM | `PM` |
| `%A` | Full weekday name | `Saturday` |
| `%a` | Short weekday name | `Sat` |
| `%B` | Full month name | `December` |
| `%b` | Short month name | `Dec` |
| `%F` | Full date, same as `%Y-%m-%d` | `2026-12-05` |
| `%T` | Time, same as `%H:%M:%S` | `14:07:09` |
| `%Z` | Time zone name | `UTC` |
| `%s` | Seconds since 1970-01-01 00:00:00 UTC | `1796479629` |

Run `date --help` to see the full list.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-d` | `--date=STRING` | Shows the date described by STRING instead of now, for example `"next friday"` |
| `-u` | `--utc` | Shows or sets the time in UTC (Coordinated Universal Time) |
| `-r` | `--reference=FILE` | Shows the time FILE was last changed |
| `-I` | `--iso-8601[=FMT]` | Prints the date in ISO 8601 format. FMT can be `date`, `hours`, `minutes`, `seconds` or `ns` |
| `-R` | `--rfc-email` | Prints the date in the format used in email headers |
| | `--rfc-3339=FMT` | Prints the date in RFC 3339 format. FMT can be `date`, `seconds` or `ns` |
| `-s` | `--set=STRING` | Sets the system clock to STRING. Needs `sudo` |
| `-f` | `--file=FILE` | Works like `-d` for each line of FILE |
| | `--debug` | Explains how `date` understood the date string |

## Examples

### 1. Show the current date and time

```bash
date
```

Example output:

```text
Sat Dec  5 10:32:26 UTC 2026
```

### 2. Print the date in your own format

```bash
date "+%Y-%m-%d %H:%M:%S"
date "+%A, %B %d"
```

Example output:

```text
2026-12-05 10:32:26
Saturday, December 05
```

### 3. Show the time in UTC or another time zone

```bash
date -u
TZ=Asia/Tokyo date
```

Example output:

```text
Sat Dec  5 10:32:26 UTC 2026
Sat Dec  5 19:32:26 JST 2026
```

Setting the `TZ` variable in front of the command changes the time zone for that one command only. The names of the time zones are in `/usr/share/zoneinfo/`.

### 4. Show a date in the past or future

```bash
date -d tomorrow
date -d "2 weeks ago" +%F
date -d "next friday"
```

Example output:

```text
Sun Dec  6 10:32:26 UTC 2026
2026-11-21
Fri Dec 11 00:00:00 UTC 2026
```

`-d` understands many descriptions, such as `yesterday`, `3 days`, `last monday` or a full date like `2027-01-15 09:00`.

### 5. Add the date to a file name

```bash
tar -czf backup-$(date +%F).tar.gz Documents
ls backup-*
```

Example output:

```text
backup-2026-12-05.tar.gz
```

The shell runs `date +%F` first and puts the result into the file name. Dates in the form `YYYY-MM-DD` also sort correctly by name.

### 6. Show when a file was last changed

```bash
date -r notes.txt
```

Example output:

```text
Sat Dec  5 10:32:26 UTC 2026
```

### 7. Convert between dates and Unix time

```bash
date +%s
date -d @1700000000
```

Example output:

```text
1796466746
Tue Nov 14 22:13:20 UTC 2023
```

Unix time is the number of seconds since 1 January 1970 (UTC). Many programs and log files use it. `-d @NUMBER` turns it back into a readable date.

### 8. Print the date in ISO 8601 format

```bash
date -I
date -Iseconds
```

Example output:

```text
2026-12-05
2026-12-05T10:32:26+00:00
```

## Tips and common mistakes

- The format string must start with `+`. `date %F` gives an error, `date +%F` works.
- Put the format in quotes when it contains spaces: `date "+%d %B %Y"`.
- `%m` is the month and `%M` is the minute. Mixing them up is a common mistake.
- In a crontab line, write `\%` instead of `%`, because cron treats `%` as a special character.
- To change the time zone permanently, use `sudo timedatectl set-timezone Europe/Berlin` instead of `date`.
- If the system clock is wrong, check that time sync is on with `timedatectl`. Changing the time by hand with `date -s` is usually undone by network time sync.

## Try it yourself

1. Print today's date as `DD/MM/YYYY` with `date +%d/%m/%Y`.
2. Find out which weekday your next birthday falls on, for example `date -d 2027-06-15 +%A`.
3. Create an empty file with the current date and time in its name: `touch log-$(date +%F-%H%M).txt`.

## Going further

- `sudo date -s "2026-12-05 14:30:00"` sets the system clock. Use it only on machines without network time sync.
- `date --debug -d "next friday"` shows how `date` read your text, which helps when the result is not what you expect.
- `date -f dates.txt +%F` converts every line of `dates.txt` to the same format.

## Related commands

- `timedatectl`: shows and changes the time zone and the clock sync settings on systemd systems.
- `cal`: shows a calendar.
- `touch`: changes the time stamp of a file.
- `stat`: shows all time stamps of a file.
- `uptime`: shows how long the system has been running.
