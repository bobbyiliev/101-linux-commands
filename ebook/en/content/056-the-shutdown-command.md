# The `shutdown` command

The `shutdown` command turns off or restarts the computer, either now or at a time you choose.

## What it does

`shutdown` stops all programs in a safe order, writes pending data to the disks, and then powers off or restarts the machine. Before it does this, it sends a message to every user who is logged in. During the last five minutes before the shutdown, new users cannot log in.

You can shut down right away with `now`, or schedule the shutdown for later. A scheduled shutdown gives users time to save their work, and you can cancel it.

If you give no time, `shutdown` waits one minute and then powers off the machine. Only the root user can shut down the system, so run the command with `sudo`. On systemd systems, `shutdown` is a short way to call `systemctl poweroff` or `systemctl reboot`.

## Syntax

```bash
shutdown [OPTIONS] [TIME] [MESSAGE]
```

- `OPTIONS` choose what to do, for example power off (the default) or reboot.
- `TIME` is when to do it:
  - `now` means right away.
  - `+MINUTES` means in that many minutes, for example `+10`.
  - `HH:MM` means at that time on the 24-hour clock, for example `23:30`.
- `MESSAGE` is an optional text that is sent to all logged-in users.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-P` | `--poweroff` | Powers off the machine. This is the default |
| `-r` | `--reboot` | Restarts the machine instead of powering it off |
| `-H` | `--halt` | Stops the system but does not power off the hardware |
| `-h` | | Same as `--poweroff` |
| `-c` | | Cancels a scheduled shutdown or reboot |
| | `--show` | Shows the scheduled shutdown, if there is one |
| `-k` | | Sends the warning message but does not shut down |
| | `--no-wall` | Does not send a message to logged-in users |

## Examples

### 1. Power off right away

```bash
sudo shutdown now
```

The machine stops all programs and turns off.

### 2. Restart right away

```bash
sudo shutdown -r now
```

This does the same as `sudo reboot`.

### 3. Shut down in 10 minutes

```bash
sudo shutdown +10
```

Example output:

```text
Shutdown scheduled for Sat 2026-12-05 10:45:00 UTC, use 'shutdown -c' to cancel.
```

The command returns right away, and the shutdown happens in the background at the scheduled time.

### 4. Reboot at a set time with a message

```bash
sudo shutdown -r 23:30 "The server restarts at 23:30 for updates. Please save your work."
```

Example output:

```text
Reboot scheduled for Sat 2026-12-05 23:30:00 UTC, use 'shutdown -c' to cancel.
```

Users who are logged in see the message in their terminal. If 23:30 has already passed today, the reboot happens at 23:30 tomorrow.

### 5. Check if a shutdown is scheduled

```bash
shutdown --show
```

Example output:

```text
Reboot scheduled for Sat 2026-12-05 23:30:00 UTC, use 'shutdown -c' to cancel.
```

### 6. Cancel a scheduled shutdown

```bash
sudo shutdown -c
```

The scheduled shutdown or reboot is removed, and users are told that it was cancelled. You can add a message, for example `sudo shutdown -c "Reboot moved to tomorrow"`.

## Tips and common mistakes

- `sudo shutdown` without a time does not shut down right away. It waits one minute. Use `now` when you want it to happen at once.
- If you connect to a remote server with SSH, powering it off means you cannot turn it on again from the terminal. Use `-r` if you only want a restart, and check that you have another way to reach the server, such as a web console from your hosting provider.
- The time uses the clock and time zone of the machine. Run `date` first to check them.
- If you see an `Access denied` error or a password prompt that you did not expect, run the command again with `sudo`.

## Try it yourself

1. Schedule a reboot far in the future with `sudo shutdown -r +60`.
2. Check it with `shutdown --show`.
3. Cancel it with `sudo shutdown -c`, then run `shutdown --show` again.

## Going further

- `sudo shutdown -k +5 "Test warning"` sends the warning to all users but does not shut down. Use it to test the message.
- `systemctl poweroff` and `systemctl reboot` do the same job as `shutdown now` and `shutdown -r now`.
- `last -x shutdown` shows when the system was shut down in the past.

## Related commands

- `reboot`: restarts the system right away.
- `poweroff` and `halt`: power off or stop the system right away.
- `systemctl`: manages services and can also power off or reboot the system.
- `wall`: sends a message to all logged-in users.
- `date`: shows the current time of the machine.
