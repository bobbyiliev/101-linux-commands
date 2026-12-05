# The `killall` command

The `killall` command sends a signal to every process that runs a program with a given name.

## What it does

`kill` needs a process ID (PID). `killall` uses the name of the program instead, for example `firefox` or `sleep`. It sends the signal to all processes with that name, so it can stop many processes with one command.

If you do not choose a signal, `killall` sends `SIGTERM` (15), which asks the processes to stop cleanly. You can choose another signal by name (`-HUP`, `-SIGHUP`), by number (`-1`) or with `-s`. See the `kill` chapter for what the common signals do and why you try `SIGTERM` before `SIGKILL` (9).

The name must match the process name exactly. `killall fire` does not stop `firefox`. If no process matches, `killall` prints `no process found` and returns a non-zero exit code.

`killall` is part of the `psmisc` package. If it is missing, install it with `sudo apt install psmisc` on Ubuntu and Debian, or `sudo dnf install psmisc` on Fedora and Red Hat.

## Syntax

```bash
killall [OPTIONS] [-SIGNAL] NAME...
```

- `OPTIONS` change how processes are selected, for example only for one user.
- `SIGNAL` is the signal to send. If you leave it out, `killall` sends `SIGTERM`.
- `NAME` is the name of the program. You can give several names.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-s SIGNAL` | `--signal SIGNAL` | Sends this signal instead of `SIGTERM` |
| `-i` | `--interactive` | Asks for confirmation before each process |
| `-v` | `--verbose` | Reports each process that got the signal |
| `-w` | `--wait` | Waits until all the processes have stopped |
| `-u USER` | `--user USER` | Selects only the processes of `USER` |
| `-I` | `--ignore-case` | Ignores upper and lower case in the name |
| `-e` | `--exact` | Requires an exact match for very long names |
| `-r` | `--regexp` | Reads `NAME` as a regular expression (a search pattern) |
| `-o TIME` | `--older-than TIME` | Selects only processes that started more than `TIME` ago |
| `-y TIME` | `--younger-than TIME` | Selects only processes that started less than `TIME` ago |
| `-q` | `--quiet` | Does not print a message when no process is found |
| `-l` | `--list` | Lists the signal names |

## Examples

### 1. Stop all processes with a name

```bash
killall sleep
```

This sends `SIGTERM` to every `sleep` process that you own. `killall` prints nothing when it works.

### 2. See which processes were stopped

```bash
killall -v sleep
```

Example output:

```text
Killed sleep(4890) with signal 15
Killed sleep(4891) with signal 15
```

### 3. Ask before each process

```bash
killall -i sleep
```

Example output:

```text
Kill sleep(4890) ? (y/N) y
Kill sleep(4891) ? (y/N) n
```

Type `y` to send the signal or `n` to skip the process.

### 4. Force a program to stop

If the program does not stop after `killall NAME`, send `SIGKILL`.

```bash
killall -9 firefox
```

These forms do the same thing: `killall -9 firefox`, `killall -KILL firefox` and `killall -s SIGKILL firefox`.

### 5. Reload a service

Some services reload their settings when they get `SIGHUP`.

```bash
sudo killall -HUP nginx
```

### 6. Stop the processes of one user

```bash
sudo killall -u alex python3
```

This stops only the `python3` processes that belong to `alex`. Other users' `python3` processes keep running.

### 7. Stop processes by age

`TIME` is a number followed by a unit: `s` (seconds), `m` (minutes), `h` (hours), `d` (days), `w` (weeks), `M` (months) or `y` (years).

```bash
killall -o 2h backup.sh
```

This stops only the `backup.sh` processes that have run for more than two hours.

### 8. Wait until the processes are gone

```bash
killall -w myapp && ./myapp
```

`-w` makes `killall` wait until every `myapp` process has stopped. Then the next command starts a new copy.

## Tips and common mistakes

- `killall` uses exact names. Run `ps -e` or `pgrep -l NAME` first to see the real process name.
- `no process found` means no process matched the name. Check the spelling and the case.
- As a normal user you can only signal your own processes. Use `sudo` to signal processes of other users.
- On some other Unix systems, such as Solaris, `killall` stops every process on the system. On Linux it uses names. Be careful if you work on such systems.
- `killall -w` can wait for a long time if a process ignores the signal.

## Try it yourself

1. Start two processes with `sleep 300 &` and `sleep 400 &`.
2. Run `killall -v sleep` and check that both are stopped.
3. Run `killall nosuchprogram` and look at the message.

## Going further

- `killall -r 'pattern'` matches names with an extended regular expression, for example `killall -r '^worker[0-9]+$'`.
- If a name contains a slash, such as `/usr/bin/python3`, `killall` selects the processes that run that exact file.
- `killall -l` lists the signal names that `killall` knows.

## Related commands

- `kill`: sends a signal to a process by PID.
- `pkill`: sends a signal to processes that match a pattern. It is part of `procps` and is installed almost everywhere.
- `pgrep`: finds processes by name and shows their PIDs.
- `pidof`: shows the PID of a running program.
- `ps`: lists processes.
