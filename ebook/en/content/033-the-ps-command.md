# The `ps` command

The `ps` command shows a list of the processes that are running on your system.

## What it does

A process is a program that is running. Every process has a number called the process ID, or PID. You need the PID when you want to stop a process with `kill` or change its priority with `renice`.

The name `ps` means "process status". It takes a snapshot of the processes at the moment you run it. It does not update the list. To watch processes change in real time, use `top` or `htop`.

With no options, `ps` shows only the processes that belong to your current terminal. To see every process on the system, use `ps aux` or `ps -ef`. These two forms show the same processes with different columns, and you will see both in tutorials.

`ps` accepts two styles of options. Options with a dash, such as `-e` and `-f`, are the standard (UNIX) style. Options without a dash, such as `aux`, are the older BSD style. You can use either style, but do not add a dash to the BSD form (`ps -aux` is not the same as `ps aux`).

## Syntax

```bash
ps [OPTIONS]
```

- `OPTIONS` choose which processes to show and which columns to print. If you leave them out, `ps` shows the processes in the current terminal.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-e` | | Shows every process on the system. `-A` does the same |
| `-f` | | Shows the full format, with the user, the parent PID and the full command line |
| `aux` | | Shows every process with the user, CPU and memory use (BSD style, no dash) |
| `-u USER` | `--user USER` | Shows only the processes of `USER` |
| `-p PID` | `--pid PID` | Shows only the process with this PID. You can give a comma-separated list |
| `-C NAME` | | Shows only the processes whose command name is `NAME` |
| `-o FORMAT` | `--format FORMAT` | Shows only the columns you list, for example `-o pid,user,cmd` |
| | `--sort KEY` | Sorts the output by a column. Add `-` before the key to sort from high to low |
| `f` | `--forest` | Draws the parent and child processes as a tree |
| `x` | | Also shows processes that have no terminal, such as services |
| | `--no-headers` | Leaves out the header line |

## Examples

### 1. Show the processes in your terminal

```bash
ps
```

Example output:

```text
    PID TTY          TIME CMD
   4587 pts/0    00:00:00 bash
   4621 pts/0    00:00:00 ps
```

The columns are the PID, the terminal (`TTY`), the CPU time the process has used, and the command. Here you see your shell (`bash`) and the `ps` command itself.

### 2. Show every process on the system

```bash
ps aux
```

Example output:

```text
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
root           1  0.0  0.3 168208 12400 ?        Ss   10:15   0:02 /sbin/init
root         812  0.0  0.2  15432  9120 ?        Ss   10:15   0:00 sshd: /usr/sbin/sshd -D
alex        2471  0.5  3.2 431204 98500 ?        Sl   10:17   1:05 /usr/bin/python3 app.py
alex        2523  0.0  0.1  10072  3500 pts/0    R+   10:22   0:00 ps aux
```

- `%CPU` and `%MEM` show how much CPU and memory the process uses.
- `RSS` is the memory the process uses right now, in kilobytes.
- `STAT` is the state. `R` means running, `S` means sleeping (waiting for something), `Z` means zombie (a finished process whose parent has not cleaned it up yet).
- A `?` in the `TTY` column means the process is not connected to a terminal. Services usually look like this.

### 3. Show the full format with parent PIDs

```bash
ps -ef
```

Example output:

```text
UID          PID    PPID  C STIME TTY          TIME CMD
root           1       0  0 10:15 ?        00:00:02 /sbin/init
root         812       1  0 10:15 ?        00:00:00 sshd: /usr/sbin/sshd -D
alex        4587    4586  0 10:20 pts/0    00:00:00 -bash
```

The `PPID` column shows the parent process ID, which is the PID of the process that started this one.

### 4. Find a process by name

Use `ps` with `grep` to search the list.

```bash
ps aux | grep nginx
```

Example output:

```text
root        1021  0.0  0.1  55284  1584 ?        Ss   10:15   0:00 nginx: master process /usr/sbin/nginx
www-data    1022  0.0  0.2  55916  5304 ?        S    10:15   0:00 nginx: worker process
alex        4710  0.0  0.0   6480  2304 pts/0    S+   10:31   0:00 grep --color=auto nginx
```

The last line is the `grep` command itself. You can ignore it. To avoid it, use `ps -C nginx` or the `pgrep` command.

### 5. Show the processes of one user

```bash
ps -u alex
```

Example output:

```text
    PID TTY          TIME CMD
   2284 ?        00:00:00 systemd
   4586 ?        00:00:00 sshd
   4587 pts/0    00:00:00 bash
```

### 6. Find the processes that use the most memory

```bash
ps aux --sort=-%mem | head -5
```

This sorts all processes by memory use, from high to low, and shows the first lines. Use `--sort=-%cpu` to sort by CPU use instead.

### 7. Choose your own columns

```bash
ps -eo pid,user,%mem,cmd --sort=-%mem | head -4
```

Example output:

```text
    PID USER     %MEM CMD
   2471 alex      3.2 /usr/bin/python3 app.py
   1388 mysql     2.9 /usr/sbin/mysqld
      1 root      0.3 /sbin/init
```

### 8. Show processes as a tree

```bash
ps -ef --forest
```

Example output:

```text
UID          PID    PPID  C STIME TTY          TIME CMD
root         812       1  0 10:15 ?        00:00:00 sshd: /usr/sbin/sshd -D
root        4580     812  0 10:20 ?        00:00:00  \_ sshd: alex [priv]
alex        4586    4580  0 10:20 ?        00:00:00      \_ sshd: alex@pts/0
alex        4587    4586  0 10:20 pts/0    00:00:00          \_ -bash
```

The tree shows which process started which. This helps when a service starts many child processes.

## Tips and common mistakes

- `ps` shows a snapshot. If you run it twice, the numbers can change. Use `top` to watch processes over time.
- `ps aux` and `ps -aux` are different. Use `ps aux` without the dash.
- Long command lines are cut at the edge of the terminal. Pipe the output to `less -S` to scroll sideways, or add `ww` (for example `ps auxww`) to show the full lines.
- The `%CPU` value is the average over the whole life of the process. A process that was busy a minute ago can still show a high value. Use `top` to see the current CPU use.

## Try it yourself

1. Run `ps` and find the PID of your shell.
2. Run `ps aux | grep bash` and count how many shells are running.
3. Run `ps aux --sort=-%mem | head -5` and find the program that uses the most memory.

## Going further

- `ps -p PID -o pid,ppid,etime,cmd` shows how long a process has been running (`ELAPSED` column).
- `ps -eo pid,stat,cmd | awk '$2 ~ /^Z/'` lists zombie processes.
- `ps --help all` lists every option, because some systems do not have the manual pages installed.

## Related commands

- `top` and `htop`: show processes in real time.
- `pstree`: shows processes as a tree.
- `pgrep`: finds the PID of a process by name.
- `kill`: sends a signal to a process, for example to stop it.
- `pidof`: shows the PID of a running program.
