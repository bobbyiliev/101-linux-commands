# The `w` command

The `w` command shows who is logged in, what each user is running, and how busy the system is.

## What it does

`w` combines the information of `uptime` and `who` and adds the program each user is running. It is a quick way to see who is working on a server and what they are doing.

The first line of the output is a summary. It shows the current time, how long the system has been running, how many users are logged in, and the load average. The load average is the number of programs that are running or waiting to run, as an average over the last 1, 5 and 15 minutes.

Below the summary, `w` prints one line for each login session.

## Syntax

```bash
w [OPTIONS] [USER]
```

- `OPTIONS` change the output format.
- `USER` shows only the sessions of this user. If you leave it out, `w` shows all users.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-h` | `--no-header` | Does not print the summary line and the column titles |
| `-s` | `--short` | Short format, without the login time and the CPU times |
| `-f` | `--from` | Shows or hides the `FROM` column (the remote host) |
| `-i` | `--ip-addr` | Shows IP addresses instead of host names in the `FROM` column |
| `-u` | `--no-current` | Ignores the user name when it works out the current process and CPU times |
| `-o` | `--old-style` | Old output style. Prints blank space for idle times under one minute |

## Examples

### 1. Show all logged-in users

```bash
w
```

Example output:

```text
 10:15:32 up  2:14,  2 users,  load average: 0.08, 0.12, 0.10
USER     TTY      FROM             LOGIN@   IDLE   JCPU   PCPU  WHAT
alex     pts/0    192.168.1.20     09:30    0.00s  0.05s  0.00s w
maria    pts/1    192.168.1.35     09:58   12:04   0.02s  0.02s -bash
```

The columns mean:

- `USER`: the user name.
- `TTY`: the terminal of the session. `pts/0` is a terminal window or an SSH session.
- `FROM`: the computer the user logged in from.
- `LOGIN@`: the time the user logged in.
- `IDLE`: how long since the user last typed something. `12:04` means 12 minutes and 4 seconds.
- `JCPU`: the CPU time used by all programs started from this terminal.
- `PCPU`: the CPU time used by the current program.
- `WHAT`: the program the user is running now. `-bash` means the user is at the shell prompt.

### 2. Show only one user

```bash
w maria
```

Example output:

```text
 10:16:05 up  2:15,  2 users,  load average: 0.06, 0.11, 0.10
USER     TTY      FROM             LOGIN@   IDLE   JCPU   PCPU  WHAT
maria    pts/1    192.168.1.35     09:58   12:37   0.02s  0.02s -bash
```

The summary line still shows all users on the system.

### 3. Use the short format

```bash
w -s
```

Example output:

```text
 10:16:20 up  2:15,  2 users,  load average: 0.05, 0.11, 0.10
USER     TTY      FROM               IDLE WHAT
alex     pts/0    192.168.1.20       0.00s w -s
maria    pts/1    192.168.1.35      12:52  -bash
```

### 4. Hide the header

```bash
w -h
```

Example output:

```text
alex     pts/0    192.168.1.20     09:30    0.00s  0.05s  0.00s w -h
maria    pts/1    192.168.1.35     09:58   13:10   0.02s  0.02s -bash
```

This is useful in scripts, for example `w -h | wc -l` counts the sessions.

## Tips and common mistakes

- The load average is easier to understand if you know how many CPU cores the system has. Run `nproc` to see it. A load of 2.00 on a system with 4 cores means the CPUs are about half busy.
- A long `IDLE` time often means the user forgot to log out.
- `w` shows only users who are logged in now. Use `last` to see past logins.
- Inside a container, `w` may show `0 user` because no login sessions are recorded there.

## Try it yourself

1. Run `w` and find your own session. Look at the `WHAT` column: it shows `w`.
2. Open a second terminal, start `top` in it, then run `w` in the first terminal. The second session now shows `top` in the `WHAT` column.
3. Compare the first line of `w` with the output of `uptime`.

## Related commands

- `who`: shows who is logged in, without the load and the running programs.
- `uptime`: shows the same summary line as `w`.
- `last`: shows a history of logins.
- `ps`: shows all running processes.
- `top`: shows running processes and the system load, updated live.
