# The `ionice` command

The `ionice` command shows or changes the disk (I/O) priority of a process.

## What it does

I/O means input and output, for example reading from and writing to a disk. When several programs use the disk at the same time, Linux decides which one goes first. `ionice` lets you change this priority, so a big job such as a backup does not slow down the rest of the system.

`ionice` works like `nice`, but for the disk instead of the CPU. You can use it to start a new command, or to change a process that is already running.

There are three scheduling classes:

- **Real time** (class `1`): the process always gets the disk first. It can block other processes, so only root can use it.
- **Best effort** (class `2`): the normal class. It has 8 priority levels, from `0` (highest) to `7` (lowest). The default level is `4`.
- **Idle** (class `3`): the process uses the disk only when no other process needs it. Any user can use this class.

A process that has not set a class shows `none`. It is treated as best effort, and its level follows its CPU nice value.

With no arguments, `ionice` shows the class and priority of the current shell.

Whether the priority has an effect depends on the I/O scheduler that the disk uses. The `bfq` scheduler supports classes and levels. Other schedulers, such as `mq-deadline` or `none` (common on fast NVMe disks), may ignore them.

## Syntax

```bash
ionice [-c CLASS] [-n LEVEL] COMMAND [ARGUMENTS...]
ionice [-c CLASS] [-n LEVEL] -p PID...
```

- `CLASS` is `1` (realtime), `2` (best-effort) or `3` (idle). You can also write the name.
- `LEVEL` is the priority inside the class, from `0` (highest) to `7` (lowest).
- `COMMAND` is a new program to start with this priority.
- `PID` is a running process. Without `-c` and `-n`, `ionice -p PID` only shows its priority.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-c CLASS` | `--class CLASS` | Sets the class: `0` none, `1` realtime, `2` best-effort, `3` idle |
| `-n LEVEL` | `--classdata LEVEL` | Sets the level (`0` to `7`) for the realtime and best-effort classes |
| `-p PID` | `--pid PID` | Shows or changes running processes with these PIDs |
| `-P PGID` | `--pgid PGID` | Shows or changes all processes in these process groups |
| `-u UID` | `--uid UID` | Shows or changes all processes of these user IDs |
| `-t` | `--ignore` | Ignores a failure to set the priority and runs the command anyway |

## Examples

### 1. Show the priority of your shell

```bash
ionice
```

Example output:

```text
none: prio 0
```

`none` means the shell has not chosen a class, so the kernel treats it as best effort. On some older kernels, the same shell shows `none: prio 4`.

### 2. Show the priority of another process

```bash
ionice -p 1388
```

Example output, for a process that was started with `ionice -c 2 -n 6`:

```text
best-effort: prio 6
```

### 3. Run a backup in the idle class

```bash
ionice -c 3 tar -czf backup.tar.gz /home/alex
```

The backup uses the disk only when other programs do not need it. It takes longer on a busy system, but it does not slow down other work.

### 4. Run a command with low best-effort priority

```bash
ionice -c 2 -n 7 rsync -a /home/alex/ /mnt/backup/
```

### 5. Change a running process

```bash
ionice -c 3 -p 4890
ionice -p 4890
```

Example output:

```text
idle
```

The first command prints nothing. The second one shows the new class. The idle class has no level, so only `idle` is shown.

### 6. Give a process the highest priority

The realtime class needs root.

```bash
sudo ionice -c 1 -n 0 -p 1388
```

Without `sudo`, you see this error:

```text
ionice: ioprio_set failed: Operation not permitted
```

### 7. Combine `ionice` with `nice`

```bash
nice -n 19 ionice -c 3 ./big-job.sh
```

The script gets the lowest CPU priority and the lowest disk priority.

## Tips and common mistakes

- Use the realtime class with care. A process in this class can stop other processes from using the disk.
- `-n` has no effect with the idle class. If you combine them, `ionice` prints a warning and ignores the level.
- If you see no difference, check the scheduler of your disk with `cat /sys/block/sda/queue/scheduler` (replace `sda` with your disk name). The active scheduler is shown in square brackets.
- A normal user can change only their own processes and cannot use the realtime class.

## Try it yourself

1. Run `ionice` to see the priority of your shell.
2. Start `sleep 300 &`, then run `ionice -c 3 -p PID` with its PID and check the result with `ionice -p PID`.
3. Run `ionice -c 2 -n 7 ionice`. The inner `ionice` prints `best-effort: prio 7`.

## Related commands

- `nice` and `renice`: change the CPU priority of a process.
- `iotop`: shows which processes use the disk the most.
- `ps`: lists processes and their PIDs.
- `top` and `htop`: show processes in real time.
