# The `who` command

The `who` command shows which users are logged in to the system right now.

## What it does

Linux is a multi-user system. Several people can be logged in at the same time, for example on the local screen and over SSH. `who` lists each login session with the user name, the terminal, the time of login and, for remote sessions, the address the user came from.

`who` reads this information from the file `/var/run/utmp`, which the system updates when users log in and out. With options, `who` can also show the time of the last system boot and the current run level.

## Syntax

```bash
who [OPTIONS] [FILE]
```

- `OPTIONS` choose what to show.
- `FILE` is another file to read instead of `/var/run/utmp`. You rarely need it.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-H` | `--heading` | Prints a line with column titles |
| `-b` | `--boot` | Shows the time of the last system boot |
| `-q` | `--count` | Shows only the user names and the number of users logged in |
| `-u` | `--users` | Adds the idle time and the process ID of each session |
| `-m` | | Shows only the session connected to your current terminal |
| `-r` | `--runlevel` | Shows the current run level |
| `-T` | `--mesg` | Shows whether each user accepts messages (`+`), does not (`-`), or is unknown (`?`) |
| `-a` | `--all` | Shows all available information |

## Examples

### 1. Show who is logged in

```bash
who
```

Example output:

```text
alex     tty2         2026-12-05 08:12 (tty2)
alex     pts/0        2026-12-05 09:30 (192.168.1.20)
maria    pts/1        2026-12-05 09:58 (192.168.1.35)
```

The columns are the user name, the terminal, the login date and time, and where the user logged in from. `tty2` is a local screen. `pts/0` and `pts/1` are terminal windows or SSH sessions.

### 2. Add column titles

```bash
who -H
```

Example output:

```text
NAME     LINE         TIME             COMMENT
alex     pts/0        2026-12-05 09:30 (192.168.1.20)
maria    pts/1        2026-12-05 09:58 (192.168.1.35)
```

### 3. Count the users

```bash
who -q
```

Example output:

```text
alex alex maria
# users=3
```

The count includes every session, so a user with two sessions is counted twice.

### 4. Show your own session

```bash
who am i
```

Example output:

```text
alex     pts/0        2026-12-05 09:30 (192.168.1.20)
```

This is the same as `who -m`. It shows only the session of the terminal you type in.

### 5. Show when the system started

```bash
who -b
```

Example output:

```text
         system boot  2026-12-05 08:01
```

### 6. Show idle time

```bash
who -uH
```

Example output:

```text
NAME     LINE         TIME             IDLE          PID COMMENT
alex     pts/0        2026-12-05 09:30   .          2481 (192.168.1.20)
maria    pts/1        2026-12-05 09:58 00:12        2734 (192.168.1.35)
```

A `.` in the `IDLE` column means the user was active in the last minute. `00:12` means `maria` has not typed anything for 12 minutes.

## Tips and common mistakes

- `who` shows only users who are logged in now. To see past logins, use `last`.
- Inside a container, or on some minimal systems, `who` may print nothing because no login sessions are recorded.
- Use `w` if you also want to know what each user is running at the moment.
- `whoami` and `who am i` are different. `whoami` shows the user you are acting as now. `who am i` shows the user who logged in on this terminal. After `sudo -i`, `whoami` prints `root`, but `who am i` still shows your own user.

## Try it yourself

1. Run `who` and find your own session in the list.
2. Open a second terminal window and run `who` again. A new `pts` line appears.
3. Run `who -b` to see when your system was last started, and compare it with `uptime`.

## Related commands

- `w`: shows who is logged in and what they are doing.
- `whoami`: prints your current user name.
- `last`: shows a history of logins and reboots.
- `users`: prints only the names of logged-in users.
- `uptime`: shows how long the system has been running.
