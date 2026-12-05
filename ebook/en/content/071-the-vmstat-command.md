# The `vmstat` command

The `vmstat` command shows a short report about processes, memory, swap, disk activity and CPU usage.

## What it does

`vmstat` stands for "virtual memory statistics". It prints one line of numbers that sums up what the system is doing. This helps you find out why a system is slow: too little memory, a busy CPU, or programs that wait for the disk.

With no arguments, `vmstat` prints one line with averages since the system started. If you give an interval, such as `vmstat 2`, it prints a new line every 2 seconds. Each new line shows the activity in that period. This is the most common way to use it.

`vmstat` is part of the `procps` package and is installed on most Linux systems.

## Syntax

```bash
vmstat [OPTIONS] [DELAY [COUNT]]
```

- `OPTIONS` choose a different report or unit.
- `DELAY` is the number of seconds between lines.
- `COUNT` is the number of lines. If you give a delay but no count, `vmstat` runs until you press `Ctrl+C`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-a` | `--active` | Shows active and inactive memory instead of buffers and cache |
| `-s` | `--stats` | Shows a list of memory and CPU counters, one per line |
| `-d` | `--disk` | Shows read and write statistics for each disk |
| `-D` | `--disk-sum` | Shows a summary of disk activity |
| `-S UNIT` | `--unit UNIT` | Shows memory in another unit: `k`, `K`, `m` or `M` |
| `-w` | `--wide` | Uses wider columns, which are easier to read for large numbers |
| `-t` | `--timestamp` | Adds the date and time to each line |
| `-n` | `--one-header` | Prints the header only once |
| `-y` | `--no-first` | Skips the first line with the averages since startup |
| `-f` | `--forks` | Shows the number of processes started since the system started |

## Examples

### 1. Show one report

```bash
vmstat
```

Example output:

```text
procs -----------memory---------- ---swap-- -----io---- -system-- -------cpu-------
 r  b   swpd   free   buff  cache   si   so    bi    bo   in   cs us sy id wa st gu
 1  0      0 1235848  98412 9283640    0    0    37    52  211  389  3  1 96  0  0  0
```

The columns are grouped:

- `procs`: `r` is the number of processes that are running or waiting for the CPU. `b` is the number of processes that wait for I/O, usually the disk.
- `memory`: `swpd` is the swap in use, `free` is unused memory, and `buff` and `cache` are memory the kernel uses to keep file data. Values are in KiB.
- `swap`: `si` and `so` are the amount of memory moved in from swap and out to swap each second.
- `io`: `bi` and `bo` are blocks read from and written to disks each second.
- `system`: `in` is interrupts per second, `cs` is context switches (the CPU switching between processes) per second.
- `cpu`: percentage of CPU time spent on user programs (`us`), the kernel (`sy`), idle (`id`), waiting for I/O (`wa`), and taken by a hypervisor (`st`). On newer versions, `gu` is the time spent running virtual machines.

### 2. Print a line every 2 seconds

```bash
vmstat 2 5
```

Example output:

```text
procs -----------memory---------- ---swap-- -----io---- -system-- -------cpu-------
 r  b   swpd   free   buff  cache   si   so    bi    bo   in   cs us sy id wa st gu
 1  0      0 1235848  98412 9283640    0    0    37    52  211  389  3  1 96  0  0  0
 0  0      0 1236120  98412 9283652    0    0     0    28  412  702  2  1 97  0  0  0
 2  0      0 1229904  98420 9283660    0    0     0   112  988 1621 14  3 83  0  0  0
 0  0      0 1235212  98420 9283664    0    0     0     0  356  611  1  0 99  0  0  0
 0  0      0 1235340  98428 9283668    0    0     0    44  398  655  2  1 97  0  0  0
```

The first line shows averages since startup. The other lines show what happened in each 2-second period.

### 3. Show memory in megabytes

```bash
vmstat -S M 2
```

`-S M` shows the memory columns in mebibytes, which are easier to read. Press `Ctrl+C` to stop.

### 4. Show active and inactive memory

```bash
vmstat -a
```

Example output:

```text
procs -----------memory---------- ---swap-- -----io---- -system-- -------cpu-------
 r  b   swpd   free  inact active   si   so    bi    bo   in   cs us sy id wa st gu
 1  0      0 1235848 5120344 6018772    0    0    37    52  211  389  3  1 96  0  0  0
```

Active memory was used recently. Inactive memory has not been used for a while, so the kernel can free it first when it needs memory.

### 5. Show a summary of counters

```bash
vmstat -s
```

Example output:

```text
     16191744 K total memory
      4120380 K used memory
      6018772 K active memory
      5120344 K inactive memory
      1235848 K free memory
        98412 K buffer memory
      9283640 K swap cache
      2097148 K total swap
            0 K used swap
      2097148 K free swap
```

### 6. Add a timestamp to each line

```bash
vmstat -t 5
```

The date and time at the end of each line help when you save the output to a file and read it later.

## Tips and common mistakes

- Ignore the first line when you look for current problems. It shows averages since startup. Use `-y` to skip it.
- `si` and `so` above zero for a long time mean the system is short of memory and uses swap. This makes everything slow.
- A high `wa` value, or a `b` value above zero most of the time, means processes wait for the disk. Use `iostat -x` to find the busy disk.
- If `r` is often larger than the number of CPUs (see `nproc`), the CPU is a bottleneck.
- Like `free`, the `free` column is often small. This is normal, because Linux uses unused memory as a file cache.

## Try it yourself

1. Run `vmstat 1 5` and look at the `id` column. A value near 100 means the CPU is mostly idle.
2. Run `vmstat -S M 1` in one terminal and start a large program in another. Watch `free` and `cache` change. Press `Ctrl+C` to stop.
3. Run `vmstat -s` and find the total memory and the used swap.

## Going further

- `vmstat -d` shows the total reads and writes of each disk since startup, with the time spent on them.
- `vmstat -p sda1` shows the reads and writes of one partition.
- `vmstat -m` shows kernel slab caches (memory the kernel uses for its own data). It needs `sudo`.

## Related commands

- `free`: shows memory and swap use.
- `iostat`: shows disk and CPU statistics in more detail.
- `mpstat`: shows usage for each CPU.
- `top`: shows running processes and their CPU and memory use.
