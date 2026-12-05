# The `nice` and `renice` commands

The `nice` command starts a program with a changed CPU priority, and `renice` changes the priority of a program that is already running.

## What it does

When several programs want the CPU at the same time, Linux decides which one runs first. The nice value of a process is one of the things that decides this. It goes from `-20` to `19`:

- `-20` is the highest priority. The process gets more CPU time.
- `0` is the default for most processes.
- `19` is the lowest priority. The process gets CPU time when other processes do not need it.

The name comes from the idea that a process with a high nice value is "nice" to the other processes and lets them go first.

Use `nice` when you start a long job that should not slow down the rest of the system, such as a backup, a compression or a big build. Use `renice` when a program is already running and you want to change its priority.

`nice` with no command prints the current nice value. `nice COMMAND` without `-n` adds 10 to the nice value.

A normal user can only make a process less important (a higher nice value). To set a negative value, or to lower a value again, you need `sudo`.

## Syntax

```bash
nice [-n ADJUSTMENT] COMMAND [ARGUMENTS...]
renice [-n] PRIORITY [-p PID... | -u USER... | -g GROUP...]
```

- `ADJUSTMENT` is the number that `nice` adds to the current nice value. The default is `10`.
- `COMMAND` is the program to start, with its `ARGUMENTS`.
- `PRIORITY` is the new nice value for `renice`.
- `PID`, `USER` and `GROUP` choose which running processes `renice` changes. `GROUP` is a process group ID.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-n N` | `--adjustment=N` | `nice`: adds `N` to the nice value of the new command |
| `-n N` | `--priority N` | `renice`: sets the nice value to `N` |
| `-p PID` | `--pid PID` | `renice`: changes the processes with these PIDs. This is the default |
| `-u USER` | `--user USER` | `renice`: changes all processes of these users |
| `-g PGID` | `--pgrp PGID` | `renice`: changes all processes in these process groups |

## Examples

### 1. Show the current nice value

```bash
nice
```

Example output:

```text
0
```

### 2. Start a program with a lower priority

```bash
nice -n 15 tar -czf backup.tar.gz /home/alex
```

The `tar` command runs with nice value `15`. It still finishes, but other programs get the CPU first when they need it.

### 3. Start a program with the default adjustment

```bash
nice ./build.sh
```

Without `-n`, `nice` adds `10`, so the script runs with nice value `10`.

### 4. Start a program with a higher priority

Negative values need administrator rights.

```bash
sudo nice -n -5 ./important-job.sh
```

Without `sudo`, `nice` prints a warning and starts the program with the normal priority:

```text
nice: cannot set niceness: Permission denied
```

### 5. Change the priority of a running process

```bash
renice -n 10 -p 4890
```

Example output:

```text
4890 (process ID) old priority 0, new priority 10
```

### 6. Check the nice value of a process

```bash
ps -o pid,ni,cmd -p 4890
```

Example output:

```text
    PID  NI CMD
   4890  10 tar -czf backup.tar.gz /home/alex
```

The `NI` column shows the nice value. `top` and `htop` show it in the `NI` column too.

### 7. Change all processes of a user

```bash
sudo renice -n 5 -u alex
```

Example output:

```text
1001 (user ID) old priority 0, new priority 5
```

## Tips and common mistakes

- A higher number means a lower priority. `19` is the least important, `-20` the most important.
- The old form `nice -10 COMMAND` means "add 10". The dash is part of the option. To give a negative value in this form, you write `nice --10 COMMAND`. Use `-n` to avoid this confusion.
- After you raise the nice value of your own process, you cannot lower it again without `sudo`.
- The nice value changes only CPU priority. A program that reads or writes a lot of data can still slow down the disk. Use `ionice` for disk priority.
- On an idle system, a process with nice value `19` still runs at full speed. The nice value matters only when processes compete for the CPU.

## Try it yourself

1. Run `nice` to see your current nice value.
2. Run `nice -n 5 nice`. The inner `nice` prints the new value, `5`.
3. Start `sleep 300 &`, then run `renice -n 10 -p PID` with its PID and check the result with `ps -o pid,ni,cmd -p PID`.

## Going further

- `nice` and `ionice` work well together for background jobs: `nice -n 19 ionice -c 3 tar -czf backup.tar.gz /home/alex`.
- `top` and `htop` can also change the nice value. Press `r` in `top`, or `F7` and `F8` in `htop`.
- Administrators can set limits on nice values for users in `/etc/security/limits.conf`.

## Related commands

- `ionice`: changes the disk (I/O) priority of a process.
- `ps`: shows the nice value with `ps -o pid,ni,cmd`.
- `top` and `htop`: show the nice value and can change it.
- `kill`: sends a signal to a process.
