# The `sleep` command

The `sleep` command waits for a given amount of time and then exits.

## What it does

`sleep` pauses for the time you give it. It does nothing else and prints nothing. When the time is over, it exits, and the shell runs the next command.

You use `sleep` mostly in shell scripts and command lines. It adds a pause between two commands, waits before trying something again, or slows down a loop.

The time is in seconds by default. Add a suffix to use another unit: `s` for seconds, `m` for minutes, `h` for hours and `d` for days. The number does not have to be a whole number, so `sleep 0.5` waits half a second. If you give more than one time, `sleep` waits for the sum of all of them.

## Syntax

```bash
sleep NUMBER[SUFFIX]...
```

- `NUMBER` is how long to wait. It can have a decimal point, for example `1.5`.
- `SUFFIX` is the unit: `s` (seconds, the default), `m` (minutes), `h` (hours) or `d` (days).

`sleep` has no other options than `--help` and `--version`.

## Examples

### 1. Wait for 5 seconds

```bash
sleep 5
```

The prompt comes back after 5 seconds.

### 2. Use other units

```bash
sleep 2m
sleep 1h
sleep 0.5
```

The first command waits 2 minutes, the second one hour, and the third half a second.

### 3. Add several times together

```bash
sleep 1m 30s
```

This waits 1 minute and 30 seconds.

### 4. Pause between two commands

```bash
echo "Starting"; sleep 3; echo "Done"
```

Example output:

```text
Starting
Done
```

`Done` appears 3 seconds after `Starting`.

### 5. Repeat a command every few seconds

```bash
while true; do date; sleep 2; done
```

Example output:

```text
Sat Dec  5 10:15:00 UTC 2026
Sat Dec  5 10:15:02 UTC 2026
Sat Dec  5 10:15:04 UTC 2026
```

Press `Ctrl+C` to stop the loop.

### 6. Wait until a service answers

```bash
until curl -s http://localhost:8080 > /dev/null; do
    echo "Waiting for the server..."
    sleep 5
done
echo "Server is up"
```

The script tries every 5 seconds until the server answers.

### 7. Run a command later

```bash
sleep 10m && echo "Time for a break"
```

The message appears after 10 minutes. `&&` runs the second command only if `sleep` finished normally.

## Tips and common mistakes

- Press `Ctrl+C` to stop `sleep` before the time is over.
- `sleep 10m` means 10 minutes. There is no unit for months or years.
- `sleep` blocks the terminal while it waits. Add `&` to run it in the background, for example `sleep 60 &`.
- For tasks that must run at a fixed time every day, use `cron` or a systemd timer instead of a long `sleep`.

## Try it yourself

1. Run `time sleep 2` and look at the `real` time. It is a little more than 2 seconds.
2. Run `sleep 1m 5s` and count how long it takes.
3. Write a loop that prints the time 3 times, one second apart: `for i in 1 2 3; do date; sleep 1; done`.

## Related commands

- `watch`: runs a command again and again and shows its output.
- `timeout`: runs a command and stops it after a given time.
- `wait`: waits for background jobs to finish.
- `at` and `cron`: run commands at a given time.
