# The `top` and `htop` commands

The `top` and `htop` commands show the running processes and the CPU and memory use of your system in real time.

## What it does

`top` shows a live view of your system. The screen updates every few seconds. At the top you see a summary: how long the system has been running, the load, and the CPU and memory use. Below it is a list of processes, sorted by CPU use, so the busiest programs are at the top.

Use `top` when the system feels slow and you want to know which program uses the CPU or the memory. You can also stop or change the priority of a process from inside `top`.

`htop` does the same job with a more friendly screen. It uses colors, shows a bar for each CPU core, and lets you scroll, search and use the mouse. You can select a process with the arrow keys and press a function key to stop it, so you do not have to type the PID.

`top` is installed on almost every Linux system (it is part of `procps`). `htop` usually needs to be installed first:

```bash
sudo apt install htop      # Ubuntu and Debian
sudo dnf install htop      # Fedora and Red Hat (on Red Hat, enable the EPEL repository first)
```

Both programs run until you press `q`. While they run, you control them with keys:

| Key in `top` | Key in `htop` | What it does |
|:---|:---|:---|
| `q` | `q` or `F10` | Quits |
| `h` | `h` or `F1` | Shows the help screen |
| `P` | `P` | Sorts by CPU use |
| `M` | `M` | Sorts by memory use |
| `k` | `k` or `F9` | Sends a signal to a process (asks for the PID in `top`) |
| `r` | `F7` / `F8` | Changes the priority (nice value) of a process |
| `u` | `u` | Shows only the processes of one user |
| `c` | | Shows the full command line |
| `1` | | Shows each CPU core on its own line |
| | `F3` or `/` | Searches for a process by name |
| | `F5` or `t` | Shows the processes as a tree |

## Syntax

```bash
top [OPTIONS]
htop [OPTIONS]
```

- `OPTIONS` change the update delay, the sort order, or which processes are shown. With no options, both show all processes, sorted by CPU use.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-d SECONDS` | | `top`: waits this many seconds between updates |
| `-n NUMBER` | | `top`: stops after this many updates |
| `-b` | | `top`: batch mode. Prints plain text instead of a live screen, so you can save it to a file |
| `-u USER` | | `top`: shows only the processes of `USER` |
| `-p PID` | | `top`: shows only these processes. Separate several PIDs with commas |
| `-o FIELD` | | `top`: sorts by this column, for example `%MEM` |
| `-u USER` | `--user=USER` | `htop`: shows only the processes of `USER` |
| `-p PID` | `--pid=PID` | `htop`: shows only these processes |
| `-s COLUMN` | `--sort-key=COLUMN` | `htop`: sorts by this column. `htop -s help` lists the columns |
| `-t` | `--tree` | `htop`: shows the processes as a tree |
| `-d DELAY` | `--delay=DELAY` | `htop`: waits this long between updates, in tenths of a second |

## Examples

### 1. Start `top`

```bash
top
```

Example output:

```text
top - 10:32:09 up 13 days,  5:28,  2 users,  load average: 0.48, 0.32, 0.55
Tasks: 214 total,   1 running, 213 sleeping,   0 stopped,   0 zombie
%Cpu(s):  4.3 us,  1.2 sy,  0.0 ni, 93.8 id,  0.7 wa,  0.0 hi,  0.0 si,  0.0 st
MiB Mem :   7856.9 total,   2769.0 free,   2888.9 used,   2202.2 buff/cache
MiB Swap:   2048.0 total,   2048.0 free,      0.0 used.   4968.0 avail Mem

    PID USER      PR  NI    VIRT    RES    SHR S  %CPU  %MEM     TIME+ COMMAND
   2471 alex      20   0  431204  98500  12300 S  12.3   1.2   1:05.32 python3
   1388 mysql     20   0 1790320 241200  35100 S   2.0   3.0  10:12.07 mysqld
      1 root      20   0  168208  12400   8300 S   0.0   0.2   0:02.11 systemd
```

The most useful parts are:

- `load average`: the number of processes that are running or waiting, averaged over 1, 5 and 15 minutes. A value higher than the number of CPU cores means the system is busy.
- `%Cpu(s)`: `us` is time used by programs, `sy` by the kernel, `id` is idle time and `wa` is time spent waiting for the disk.
- `avail Mem`: how much memory is still available for new programs.
- `NI`: the nice value (priority) of each process. See the `nice` chapter.
- `S`: the state. `R` means running, `S` means sleeping.

Press `q` to quit.

### 2. Sort by memory use

Start `top` sorted by memory:

```bash
top -o %MEM
```

You can also press `M` inside `top` to sort by memory, and `P` to go back to sorting by CPU.

### 3. Show only your processes

```bash
top -u alex
```

### 4. Save one snapshot to a file

Batch mode (`-b`) prints plain text. With `-n 1`, `top` prints one update and stops.

```bash
top -b -n 1 | head -15 > top-report.txt
```

This is useful in scripts, or to send the output to someone else.

### 5. Start `htop`

```bash
htop
```

`htop` shows a bar for each CPU core and for the memory at the top of the screen, and the process list below. Use the arrow keys to select a process. The function keys are listed at the bottom of the screen.

### 6. Stop a process in `htop`

1. Press `F3` and type part of the program name to find it.
2. Press `F9`. A list of signals opens, with `15 SIGTERM` selected.
3. Press Enter to send the signal.

If the process does not stop, repeat the steps and choose `9 SIGKILL`.

### 7. Show a process tree in `htop`

```bash
htop -t
```

You can also press `F5` inside `htop` to turn the tree on and off.

### 8. Watch one user's processes in `htop`, sorted by memory

```bash
htop -u alex -s PERCENT_MEM
```

## Tips and common mistakes

- `top` and `htop` use some CPU themselves. Close them when you are done.
- High memory use in `buff/cache` is normal. Linux uses free memory to cache files and gives it back when programs need it. Look at `avail Mem` instead of `free`.
- To change the priority of another user's process or to raise a priority, start `top` or `htop` with `sudo`.
- `htop` on older systems may not have every option in this chapter. Run `htop --help` to check your version.

## Try it yourself

1. Run `top`, press `M` to sort by memory, then press `q`.
2. Run `top -b -n 1 | head -5` and read the summary lines.
3. Install `htop`, start it, and press `F5` to see the process tree.

## Going further

- In `top`, press `f` to choose which columns to show, and `W` to save your settings to a file in your home directory.
- In `htop`, press `F2` to open the setup screen. You can add meters, such as disk or network activity, and change colors.
- `top -H` shows threads (parts of a process that run at the same time) as separate lines. In `htop`, press `H` to show or hide them.
- Other tools show different resources: `iotop` shows disk use per process, and `free` shows memory use.

## Related commands

- `ps`: shows a snapshot of the processes.
- `kill`: sends a signal to a process.
- `nice` and `renice`: change the priority of a process.
- `free`: shows memory use.
- `uptime`: shows the load average.
