# The `mpstat` command

The `mpstat` command shows how busy the processors (CPUs) are, for all CPUs together or for each CPU on its own.

## What it does

`mpstat` stands for "multiprocessor statistics". Most computers have several CPUs (cores or threads). `mpstat` shows how much time each CPU spends running programs, running the kernel, waiting for the disk, or doing nothing.

Use it when a system is slow and you want to know whether the CPU is the cause. It also shows when one CPU is fully busy while the others are idle, which happens with programs that can use only one CPU.

With no arguments, `mpstat` prints one line with the average of all CPUs since the system started. If you give an interval, it prints new values every few seconds. `mpstat` is part of the `sysstat` package. Install it with `sudo apt install sysstat` on Ubuntu and Debian, or `sudo dnf install sysstat` on Fedora and RHEL.

## Syntax

```bash
mpstat [OPTIONS] [INTERVAL [COUNT]]
```

- `OPTIONS` choose which CPUs and which statistics to show.
- `INTERVAL` is the number of seconds between reports.
- `COUNT` is the number of reports. If you give an interval but no count, `mpstat` runs until you press `Ctrl+C`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-P LIST` | | Shows the CPUs in `LIST`, for example `-P 0`, `-P 0,2` or `-P ALL` |
| `-u` | | Shows CPU usage (this is the default report) |
| `-I KEYWORD` | | Shows interrupt statistics. `KEYWORD` is `SUM`, `CPU`, `SCPU` or `ALL` |
| `-A` | | Shows all reports for all CPUs and NUMA nodes |
| `-n` | | Shows a summary for each NUMA node |
| `-N LIST` | | Shows the NUMA nodes in `LIST` |
| `-T` | | Adds topology columns (socket and core) to the CPU report |
| `-o JSON` | | Prints the output as JSON |
| | `--dec=N` | Shows `N` decimal places (0, 1 or 2) |
| `-V` | | Shows the version and exits |

## Examples

### 1. Show the average CPU usage

```bash
mpstat
```

Example output:

```text
Linux 6.8.0-49-generic (web01) 	12/05/2026 	_x86_64_	(4 CPU)

10:32:14     CPU    %usr   %nice    %sys %iowait    %irq   %soft  %steal  %guest  %gnice   %idle
10:32:14     all    2.31    0.01    0.79    0.42    0.00    0.08    0.00    0.00    0.00   96.39
```

The main columns are:

- `%usr`: time spent running user programs.
- `%nice`: time spent running user programs with a lower priority.
- `%sys`: time spent in the kernel.
- `%iowait`: time the CPU was idle while waiting for a disk.
- `%irq` and `%soft`: time spent handling hardware and software interrupts.
- `%steal`: time a virtual machine waited because the host gave the CPU to another machine.
- `%idle`: time the CPU had nothing to do.

### 2. Show each CPU

```bash
mpstat -P ALL
```

Example output:

```text
Linux 6.8.0-49-generic (web01) 	12/05/2026 	_x86_64_	(4 CPU)

10:33:02     CPU    %usr   %nice    %sys %iowait    %irq   %soft  %steal  %guest  %gnice   %idle
10:33:02     all    2.31    0.01    0.79    0.42    0.00    0.08    0.00    0.00    0.00   96.39
10:33:02       0    2.58    0.01    0.85    0.40    0.00    0.21    0.00    0.00    0.00   95.95
10:33:02       1    2.19    0.00    0.77    0.44    0.00    0.03    0.00    0.00    0.00   96.57
10:33:02       2    2.27    0.01    0.76    0.43    0.00    0.04    0.00    0.00    0.00   96.49
10:33:02       3    2.20    0.01    0.78    0.41    0.00    0.04    0.00    0.00    0.00   96.56
```

CPUs are numbered from 0. The `all` line is the average of all CPUs.

### 3. Watch the CPU usage every second

```bash
mpstat 1 5
```

This prints 5 reports, 1 second apart, followed by an `Average:` line. The values show what happened in each second, not the average since startup.

### 4. Watch one CPU

```bash
mpstat -P 0 2 3
```

Example output:

```text
Linux 6.8.0-49-generic (web01) 	12/05/2026 	_x86_64_	(4 CPU)

10:35:10     CPU    %usr   %nice    %sys %iowait    %irq   %soft  %steal  %guest  %gnice   %idle
10:35:12       0   98.50    0.00    1.50    0.00    0.00    0.00    0.00    0.00    0.00    0.00
10:35:14       0   99.00    0.00    1.00    0.00    0.00    0.00    0.00    0.00    0.00    0.00
10:35:16       0   98.01    0.00    1.99    0.00    0.00    0.00    0.00    0.00    0.00    0.00
Average:       0   98.50    0.00    1.50    0.00    0.00    0.00    0.00    0.00    0.00    0.00
```

CPU 0 is fully busy. If the other CPUs are idle at the same time, one program that uses a single CPU is probably doing a lot of work.

### 5. Find a busy CPU

```bash
mpstat -P ALL 2 1
```

This prints one 2-second report for every CPU. Look for a CPU with a low `%idle` value.

### 6. Get the output as JSON

```bash
mpstat -o JSON 1 1
```

JSON output is useful when a script or a monitoring tool reads the values.

## Tips and common mistakes

- Without an interval, the values are averages since the system started. They can hide a problem that is happening now. Use an interval such as `mpstat 1 5`.
- A high `%iowait` value means the CPU waits for the disk, not that the CPU is busy. Check the disks with `iostat -x`.
- A high `%steal` value in a cloud server means the host is busy with other virtual machines. Your server gets less CPU time than it should.
- The time format in the first column depends on your locale. Some systems show `AM` and `PM`.

## Try it yourself

1. Install `sysstat` and run `mpstat -P ALL` to see how many CPUs you have.
2. Run `mpstat 1 5` and look at the `%idle` column.
3. In one terminal, run `yes > /dev/null` to keep one CPU busy. In another terminal, run `mpstat -P ALL 1 3` and find the busy CPU. Stop `yes` with `Ctrl+C`.

## Going further

- `mpstat -I SUM 1 3` shows the number of interrupts per second. This helps when you look for a busy network card or disk controller.
- `mpstat -A` shows every report for every CPU and node. The output is long.
- The `sar` command from the same package saves CPU statistics over time, so you can look at what happened in the past.

## Related commands

- `top`: shows the processes that use the most CPU. Press `1` inside `top` to see each CPU.
- `iostat`: shows CPU and disk statistics.
- `vmstat`: shows CPU, memory and I/O activity.
- `lscpu`: shows the number and model of the CPUs.
- `nproc`: prints the number of CPUs.
