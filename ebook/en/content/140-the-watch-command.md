# The `watch` command

The `watch` command runs another command again and again at a fixed interval and shows its output full screen.

## What it does

Some information changes over time: free disk space, memory use, the files in a download folder, or the state of a service. Instead of typing the same command many times, you run it with `watch`. `watch` clears the screen, runs the command, shows the output, waits, and repeats.

By default, `watch` runs the command every 2 seconds. The first line of the screen is a header with the interval, the command, the host name and the current time. `watch` keeps running until you press `Ctrl+C`.

`watch` is part of the `procps` package (`procps-ng` on Fedora and RHEL), which is installed on almost every Linux system.

## Syntax

```bash
watch [OPTIONS] COMMAND
```

- `OPTIONS` change the interval and the display.
- `COMMAND` is the command to run. If it contains pipes (`|`), redirections or quotes, put the whole command in single quotes, for example `watch 'ls -l | wc -l'`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-n` | `--interval` | Sets the time between runs in seconds, for example `-n 5` or `-n 0.5` |
| `-d` | `--differences` | Highlights the parts of the output that changed since the last run |
| `-t` | `--no-title` | Hides the header line |
| `-g` | `--chgexit` | Exits when the output of the command changes |
| `-e` | `--errexit` | Stops updating when the command fails (exits with a non-zero status), and exits after you press a key |
| `-b` | `--beep` | Beeps when the command fails |
| `-c` | `--color` | Shows the colors that the command prints |
| `-p` | `--precise` | Tries to run the command at exact intervals |
| `-x` | `--exec` | Runs the command directly instead of through `sh -c` |

## Examples

### 1. Watch memory use

```bash
watch free -h
```

Example output:

```text
Every 2.0s: free -h                          laptop: Sat Dec  5 10:35:03 2026

               total        used        free      shared  buff/cache   available
Mem:            15Gi       4.2Gi       8.1Gi       312Mi       3.3Gi        11Gi
Swap:          2.0Gi          0B       2.0Gi
```

The screen updates every 2 seconds. Press `Ctrl+C` to stop.

### 2. Set the interval

```bash
watch -n 5 df -h
```

This shows free disk space every 5 seconds. You can use fractions, such as `-n 0.5` for twice a second.

### 3. Highlight what changed

```bash
watch -d free -h
```

The numbers that changed since the last update are highlighted. This makes small changes easy to see.

### 4. Watch a command with a pipe

Put the command in single quotes so that `watch` runs the whole pipeline each time.

```bash
watch 'ls -l ~/Downloads | tail -5'
```

Without the quotes, the shell would send the output of `watch` itself to `tail`.

### 5. Wait until a file appears

`-g` makes `watch` exit as soon as the output changes. Use it to wait for an event.

```bash
watch -g ls /mnt/backup
```

When a new file shows up in `/mnt/backup`, `watch` exits and you get your prompt back.

### 6. Watch a service

```bash
watch -n 10 systemctl status nginx
```

### 7. Hide the header

```bash
watch -t -n 1 date
```

Example output:

```text
Sat Dec  5 10:35:03 UTC 2026
```

## Tips and common mistakes

- Press `Ctrl+C` to leave `watch`. It does not stop by itself (except with `-g` or `-e`).
- Quote commands that contain `|`, `>`, `;` or `&&`. Otherwise the shell applies them to `watch` instead of your command.
- Aliases do not work inside `watch`, because it runs the command with `sh -c`. Write the full command, for example `watch ls -l` instead of `watch ll`.
- Many commands turn off colors when their output is not a terminal. Add `-c` to `watch` and force colors in the command, for example `watch -c 'ls --color=always'`.
- Do not use a very short interval with a slow or heavy command. `watch -n 0.1` on a large `find` can slow down the whole system.
- To follow new lines in a log file, `tail -f` is a better tool than `watch`.

## Try it yourself

1. Run `watch -n 1 date` and see the time update every second. Press `Ctrl+C` to stop.
2. Open a second terminal. In the first, run `watch -d ls -l /tmp`. In the second, run `touch /tmp/test.txt` and watch the new file appear.
3. Run `watch -g ls /tmp`, then create another file in `/tmp` from the second terminal. `watch` exits by itself.

## Going further

- `watch -e` is useful to stop when a check starts to fail, for example `watch -e -n 30 curl -fs https://example.com`.
- `watch --differences=permanent` keeps all changes highlighted since `watch` started.
- `watch -x` runs the command without a shell. Use it when quoting through `sh -c` becomes confusing.
- To run a command repeatedly and keep all the output, use a loop instead: `while true; do date; sleep 5; done`.

## Related commands

- `top`: shows running processes and system load, updated live.
- `tail`: with `-f`, follows new lines in a log file.
- `free`: shows memory use.
- `df`: shows free disk space.
- `sleep`: pauses for a number of seconds. It is useful in loops.
