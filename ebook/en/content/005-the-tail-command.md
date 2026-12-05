# The `tail` command

The `tail` command prints the last lines of a file and can keep showing new lines as they are added.

## What it does

`tail` shows the end of a file. By default, it prints the last 10 lines. This is the part you usually want in a log file, because new entries are written at the end.

With the `-f` option, `tail` does not stop after printing. It waits and prints each new line as soon as it is added to the file. This is called following a file, and it is the most common way to watch a log while a program runs. Press `Ctrl+C` to stop.

If you give `tail` more than one file, it prints a header line with the file name before each one. If you give no file, `tail` reads from standard input, so it can take the output of another command through a pipe (`|`).

## Syntax

```bash
tail [OPTIONS] [FILE...]
```

- `OPTIONS` change how many lines are printed and whether `tail` keeps following the file.
- `FILE` is one or more files to read. If you leave it out, `tail` reads standard input.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-n NUM` | `--lines=NUM` | Prints the last `NUM` lines instead of 10 |
| `-n +NUM` | `--lines=+NUM` | Prints everything starting from line `NUM` |
| `-c NUM` | `--bytes=NUM` | Prints the last `NUM` bytes instead of lines |
| `-f` | `--follow` | Keeps printing new lines as they are added to the file |
| `-F` | | Like `-f`, but keeps following when the file is renamed or created again |
| `-q` | `--quiet` | Never prints the file name headers |
| `-v` | `--verbose` | Always prints the file name headers, even for one file |
| `-s N` | `--sleep-interval=N` | With `-f`, waits about `N` seconds between checks |
| | `--pid=PID` | With `-f`, stops when the process with this ID ends |

## Examples

### 1. Show the last 10 lines

```bash
tail numbers.txt
```

### 2. Show a different number of lines

```bash
tail -n 3 numbers.txt
```

Example output:

```text
line 18
line 19
line 20
```

### 3. Follow a log file

```bash
sudo tail -f /var/log/syslog
```

Example output:

```text
Mar  3 10:15:01 server CRON[2314]: (root) CMD (command -v debian-sa1 > /dev/null && debian-sa1 1 1)
Mar  3 10:15:42 server systemd[1]: Starting apt-daily.service - Daily apt download activities...
Mar  3 10:15:43 server systemd[1]: apt-daily.service: Deactivated successfully.
```

New lines appear as they are written. Press `Ctrl+C` to stop. Many log files belong to root, so you need `sudo` to read them.

### 4. Show the last lines, then follow

```bash
tail -n 50 -f app.log
```

This prints the last 50 lines first, and then waits for new ones.

### 5. Follow several files at once

```bash
sudo tail -f /var/log/nginx/access.log /var/log/nginx/error.log
```

`tail` prints a header such as `==> /var/log/nginx/error.log <==` each time the output switches to another file.

### 6. Skip the first line of a file

A plus sign before the number means "start at this line".

```bash
tail -n +2 sales.csv
```

This prints the whole file except the first line. It is a common way to remove the header row from a CSV file.

### 7. Follow a log file that is rotated

Log rotation is when a program such as `logrotate` renames the old log file and starts a new, empty one. With `-f`, `tail` keeps watching the old renamed file and shows nothing new. Use `-F` to follow the new file instead.

```bash
sudo tail -F /var/log/nginx/access.log
```

### 8. Show the end of another command's output

```bash
dmesg | tail -n 20
```

This shows the 20 most recent kernel messages. On some systems, `dmesg` needs `sudo`.

## Tips and common mistakes

- `tail -f` runs until you stop it. Press `Ctrl+C` to return to the prompt.
- To search a followed log while it runs, pipe it to `grep`: `tail -f app.log | grep ERROR`.
- `tail` does not need to read the whole file, so it is fast even on very large files.
- On Debian and Ubuntu, the main system log is `/var/log/syslog`. On Fedora and Red Hat Enterprise Linux, it is `/var/log/messages`. On systems that use only the systemd journal, use `journalctl -f` to follow system messages.

## Try it yourself

1. Run `tail -n 5 /etc/passwd` to see the last user accounts on your system.
2. In one terminal, run `tail -f /tmp/test.log` after `touch /tmp/test.log`. In a second terminal, run `echo "hello" >> /tmp/test.log` a few times and watch the first terminal.
3. Run `seq 1 100 | tail -n +95` to see the numbers from 95 to 100.

## Going further

- `tail -f --pid=1234 app.log` stops following when the process with ID `1234` ends. This is useful in scripts.
- `--retry` keeps trying to open a file that does not exist yet. `-F` is the same as `--follow=name --retry`.
- `less +F file.log` also follows a file, and you can press `Ctrl+C` to stop following and scroll back.

## Related commands

- `head`: shows the first lines of a file.
- `less`: shows a long file one screen at a time.
- `grep`: shows only the lines that match a pattern.
- `journalctl`: reads system logs from the systemd journal.
