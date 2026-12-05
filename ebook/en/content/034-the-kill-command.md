# The `kill` command

The `kill` command sends a signal to a process, usually to stop it.

## What it does

A signal is a short message that the system sends to a process. Each signal has a name and a number, for example `SIGTERM` (15) or `SIGKILL` (9). The process reacts to the signal: it can stop, reload its settings, pause or continue.

`kill` needs the process ID (PID) of the process. You can find the PID with `ps`, `pgrep` or `pidof`. To stop processes by name, use `killall` or `pkill` instead.

If you do not choose a signal, `kill` sends `SIGTERM` (15). This asks the process to stop. The process can save its work, close its files and then exit. Most programs stop within a second or two.

`SIGKILL` (9) is different. The process never receives it. The kernel stops the process at once, so the process cannot save data or clean up. Temporary files and lock files can stay behind, and data that was not written yet is lost. For this reason, always try `SIGTERM` first, wait a few seconds, and use `SIGKILL` only if the process does not stop.

These are the signals you use most often:

| Number | Name | What it does |
|:---|:---|:---|
| 1 | `SIGHUP` | "Hang up". Many services reload their settings when they get it |
| 2 | `SIGINT` | Interrupts the process. This is what `Ctrl+C` sends |
| 9 | `SIGKILL` | Stops the process at once. The process cannot catch or ignore it |
| 15 | `SIGTERM` | Asks the process to stop cleanly. This is the default |
| 18 | `SIGCONT` | Continues a process that was paused |
| 19 | `SIGSTOP` | Pauses the process. It cannot be caught or ignored |

## Syntax

```bash
kill [-SIGNAL] PID...
kill -l [SIGNAL]
```

- `SIGNAL` is the signal to send. You can write it as a number (`-9`), a name (`-KILL`) or a name with the `SIG` prefix (`-SIGKILL`). If you leave it out, `kill` sends `SIGTERM`.
- `PID` is the process ID. You can give several PIDs.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-SIGNAL` | | Sends this signal, for example `-9`, `-KILL` or `-HUP` |
| `-s SIGNAL` | | Sends this signal. Same as `-SIGNAL` |
| `-l` | | Lists the signal names. With a number, shows the name of that signal |
| `-L` | | Lists the signal names and numbers in a table |

## Examples

### 1. Stop a process by its PID

First find the PID, then send the default signal.

```bash
pgrep -a sleep
```

Example output:

```text
4890 sleep 600
```

```bash
kill 4890
```

`kill` prints nothing when it works. If the process was started from your terminal, the shell shows a line like `[1]+  Terminated  sleep 600` the next time you press Enter.

### 2. Force a process to stop

If the process is still running a few seconds after `kill`, send `SIGKILL`.

```bash
kill -9 4890
```

These three commands do the same thing:

```bash
kill -9 4890
kill -KILL 4890
kill -SIGKILL 4890
```

### 3. List all signals

```bash
kill -l
```

Example output:

```text
 1) SIGHUP       2) SIGINT       3) SIGQUIT      4) SIGILL       5) SIGTRAP
 6) SIGABRT      7) SIGBUS       8) SIGFPE       9) SIGKILL     10) SIGUSR1
11) SIGSEGV     12) SIGUSR2     13) SIGPIPE     14) SIGALRM     15) SIGTERM
16) SIGSTKFLT   17) SIGCHLD     18) SIGCONT     19) SIGSTOP     20) SIGTSTP
...
```

### 4. Find the name of a signal number

```bash
kill -l 9
```

Example output:

```text
KILL
```

### 5. Tell a service to reload its settings

Many services, such as `nginx`, reload their configuration when they get `SIGHUP`. The service keeps running.

```bash
sudo kill -HUP 1021
```

You need `sudo` because the process belongs to `root`. You can only send signals to your own processes unless you are root.

### 6. Pause and continue a process

```bash
kill -STOP 4890
kill -CONT 4890
```

`SIGSTOP` pauses the process. It stays in memory but does not use the CPU. `SIGCONT` lets it run again.

### 7. Stop several processes at once

```bash
kill 4890 4891 4892
```

## Tips and common mistakes

- Always try `kill PID` (SIGTERM) first. Use `kill -9` only when the process does not react. A program stopped with `-9` cannot save its data.
- Check the PID before you press Enter. Sending a signal to the wrong PID can stop another program or a system service.
- `kill: (4890) - No such process` means the process has already ended or the PID is wrong.
- `Operation not permitted` means the process belongs to another user. Use `sudo` if you are sure.
- Never run `kill -9 -1`. The PID `-1` means "every process you are allowed to signal". As a normal user it ends your whole session, and as root it can stop the system.
- A zombie process (state `Z` in `ps`) has already finished. `kill` has no effect on it. It goes away when its parent process cleans it up or exits.

## Try it yourself

1. Start a background process with `sleep 600 &`. The shell prints its PID.
2. Stop it with `kill PID` and run `jobs` to see that it is gone.
3. Run `kill -l 15` and `kill -l 9` to see the names of the two signals in this chapter.

## Going further

- In the shell, `kill %1` sends a signal to job number 1 (see the `jobs` command), so you do not need the PID.
- The shell has its own built-in `kill`. There is also a `/bin/kill` program, which also accepts long options such as `--signal` and `--list`. Run `/bin/kill --help` to see them.
- A program can catch `SIGTERM` and run its own cleanup code. That is why it sometimes takes a few seconds to stop.

## Related commands

- `ps`: lists processes and their PIDs.
- `pgrep`: finds the PID of a process by name.
- `pidof`: shows the PID of a running program.
- `killall`: sends a signal to all processes with a given name.
- `pkill`: sends a signal to processes that match a name or pattern.
- `top` and `htop`: show processes and can also send signals to them.
