# The `last` command

The `last` command shows a list of the most recent logins, logouts and system reboots.

## What it does

Linux records every login, logout, reboot and shutdown in the file `/var/log/wtmp`. `last` reads this file and prints the history, newest entries first. Use it to see who logged in to a server and when, how long sessions lasted, and when the system was restarted.

By default, `last` prints every entry in the file. At the end it shows the date when the file starts (`wtmp begins ...`). Old entries disappear when the system rotates (archives and replaces) the log file, usually once a month.

## Syntax

```bash
last [OPTIONS] [USERNAME...] [TTY...]
```

- `OPTIONS` limit or change the output.
- `USERNAME` shows only the logins of this user. The special name `reboot` shows only system boots.
- `TTY` shows only logins on this terminal, for example `tty2`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-n NUMBER` | `--limit NUMBER` | Shows only this many lines. `-5` is a short form of `-n 5` |
| `-F` | `--fulltimes` | Shows full dates and times for login and logout |
| `-s TIME` | `--since TIME` | Shows logins since this time, for example `yesterday` or `2026-12-01` |
| `-t TIME` | `--until TIME` | Shows logins until this time |
| `-p TIME` | `--present TIME` | Shows who was logged in at this time |
| `-x` | `--system` | Also shows shutdowns and run level changes |
| `-i` | `--ip` | Shows IP addresses instead of host names |
| `-a` | `--hostlast` | Shows the host name in the last column |
| `-R` | `--nohostname` | Hides the host name column |
| `-f FILE` | `--file FILE` | Reads another file instead of `/var/log/wtmp` |

## Examples

### 1. Show the login history

```bash
last
```

Example output:

```text
alex     pts/0        192.168.1.20     Sat Dec  5 09:30   still logged in
maria    pts/1        192.168.1.35     Fri Dec  4 14:02 - 17:45  (03:43)
reboot   system boot  6.8.0-49-generic Fri Dec  4 08:01   still running
alex     tty2         tty2             Thu Dec  3 08:15 - down   (09:12)

wtmp begins Mon Sep 28 11:27:55 2026
```

Each line shows the user, the terminal, where the user came from, the login time, the logout time and how long the session lasted (hours:minutes). `still logged in` means the session is still open. `down` means the system was shut down while the user was logged in.

### 2. Show only the last 5 entries

```bash
last -5
```

### 3. Show the logins of one user

```bash
last maria
```

### 4. Show full dates and times

```bash
last -F -n 2
```

Example output:

```text
alex     pts/0        192.168.1.20     Sat Dec  5 09:30:12 2026   still logged in
maria    pts/1        192.168.1.35     Fri Dec  4 14:02:40 2026 - Fri Dec  4 17:45:03 2026  (03:43)
```

### 5. Show when the system was restarted

```bash
last reboot
```

Example output:

```text
reboot   system boot  6.8.0-49-generic Fri Dec  4 08:01   still running
reboot   system boot  6.8.0-49-generic Mon Nov 30 07:55 - 08:00 (4+00:05)
```

`4+00:05` means 4 days, 0 hours and 5 minutes.

### 6. Show logins in a time range

```bash
last -s yesterday -t today
```

This shows the sessions from yesterday. You can also use dates, such as `last -s 2026-12-01 -t 2026-12-03`.

## Tips and common mistakes

- `last` shows only successful logins. To see failed login attempts, use `sudo lastb`, which reads `/var/log/btmp`.
- If `last` shows only the line `wtmp begins ...`, there are no entries. This is normal inside containers. On some newer distributions, the login history is stored in a database by `wtmpdb` instead, and `last` reads it from there.
- To see older history, read a rotated file: `last -f /var/log/wtmp.1`.

## Try it yourself

1. Run `last -10` and find your own logins.
2. Run `last reboot` to see when your computer was last started.
3. Run `last -F $USER` to see the full dates of your sessions.

## Going further

- `last -p "2026-12-04 15:00"` shows who was logged in at that exact time. This helps when you look into a problem on a shared server.
- `lastlog` shows the most recent login of every user account, including accounts that never logged in. Some newer distributions replace it with `lastlog2`.

## Related commands

- `lastb`: shows failed login attempts.
- `who`: shows who is logged in now.
- `w`: shows who is logged in and what they are doing.
- `uptime`: shows how long the system has been running since the last boot.
