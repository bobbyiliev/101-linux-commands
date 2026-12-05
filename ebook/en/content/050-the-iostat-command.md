# The `iostat` command

The `iostat` command shows CPU usage and how much data each disk reads and writes.

## What it does

`iostat` stands for "input/output statistics". Input/output (I/O) means reading data from a disk and writing data to it. When a system is slow, `iostat` helps you see whether a disk is the cause, for example because it is busy all the time.

With no arguments, `iostat` prints one report with two parts: average CPU usage and one line per disk. These first values are averages since the system started. If you give an interval, such as `iostat 2`, it prints a new report every 2 seconds. Each new report shows only the activity since the report before.

`iostat` is part of the `sysstat` package, which is often not installed by default. Install it with `sudo apt install sysstat` on Ubuntu and Debian, or `sudo dnf install sysstat` on Fedora and RHEL.

## Syntax

```bash
iostat [OPTIONS] [DEVICE...] [INTERVAL [COUNT]]
```

- `OPTIONS` choose what to show and in which units.
- `DEVICE` is a disk name, such as `sda` or `nvme0n1`. If you leave it out, `iostat` shows all disks.
- `INTERVAL` is the number of seconds between reports.
- `COUNT` is the number of reports. If you give an interval but no count, `iostat` runs until you press `Ctrl+C`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-c` | | Shows only the CPU report |
| `-d` | | Shows only the disk (device) report |
| `-x` | | Shows extended statistics, such as wait times and how busy each disk is |
| `-h` | | Shows sizes in readable units, such as `1.2M` |
| `-k` | | Shows values in kilobytes per second |
| `-m` | | Shows values in megabytes per second |
| `-p DEVICE` | | Also shows the partitions of `DEVICE`, for example `-p sda`. Use `-p ALL` for all |
| `-t` | | Prints the time of each report |
| `-y` | | Skips the first report with the averages since startup |
| `-z` | | Hides disks that had no activity |
| `-N` | | Shows the names of LVM volumes instead of `dm-0`, `dm-1` |
| `-o JSON` | | Prints the output as JSON |

## Examples

### 1. Show one report

```bash
iostat
```

Example output:

```text
Linux 6.8.0-49-generic (web01) 	12/05/2026 	_x86_64_	(4 CPU)

avg-cpu:  %user   %nice %system %iowait  %steal   %idle
           2.31    0.01    0.87    0.42    0.00   96.39

Device             tps    kB_read/s    kB_wrtn/s    kB_dscd/s    kB_read    kB_wrtn    kB_dscd
loop0             0.01         0.05         0.00         0.00       1748          0          0
sda              12.48       145.32       210.77         0.00    5123456    7431204          0
```

In the CPU part, `%iowait` is the time the CPU waited for a disk. A high value means that programs are often waiting for data. In the disk part:

- `tps`: transfers (read or write requests) per second.
- `kB_read/s` and `kB_wrtn/s`: kilobytes read and written per second.
- `kB_read` and `kB_wrtn`: the total kilobytes read and written.
- `kB_dscd`: data discarded (freed with TRIM on SSDs).

### 2. Show only the disks, in readable units

```bash
iostat -dh
```

Example output:

```text
Linux 6.8.0-49-generic (web01) 	12/05/2026 	_x86_64_	(4 CPU)

      tps    kB_read/s    kB_wrtn/s    kB_dscd/s    kB_read    kB_wrtn    kB_dscd Device
     0.01         0.0k         0.0k         0.0k       1.7M       0.0k       0.0k loop0
    12.48       145.3k       210.8k         0.0k       4.9G       7.1G       0.0k sda
```

### 3. Watch the disks every 2 seconds

```bash
iostat -d 2 5
```

This prints 5 disk reports, 2 seconds apart. The first report shows averages since startup. The next ones show what happened in each 2-second period. Add `-y` to skip the first report.

### 4. Show the CPU report only

```bash
iostat -c 1 3
```

Example output:

```text
Linux 6.8.0-49-generic (web01) 	12/05/2026 	_x86_64_	(4 CPU)

avg-cpu:  %user   %nice %system %iowait  %steal   %idle
           2.31    0.01    0.87    0.42    0.00   96.39

avg-cpu:  %user   %nice %system %iowait  %steal   %idle
           4.02    0.00    1.26    0.25    0.00   94.47

avg-cpu:  %user   %nice %system %iowait  %steal   %idle
           3.77    0.00    1.01    0.00    0.00   95.22
```

### 5. Show extended statistics for one disk

```bash
iostat -x sda 2 3
```

The extended report has many columns. The most useful ones are:

- `r/s` and `w/s`: read and write requests per second.
- `r_await` and `w_await`: the average time in milliseconds that a read or write request takes.
- `%util`: how much of the time the disk was busy. A value close to 100% for a long time means the disk is a bottleneck.

### 6. Show partitions and hide idle devices

```bash
iostat -dz -p sda
```

This shows `sda` and its partitions, such as `sda1` and `sda2`, and hides the lines with no activity.

## Tips and common mistakes

- The first report always shows averages since the system started. To see what happens right now, use an interval and look at the second and later reports, or add `-y`.
- On SSDs and NVMe disks, `%util` near 100% does not always mean the disk is full of work, because these disks handle many requests at the same time. Check `r_await` and `w_await` as well.
- Disk names depend on the hardware: `sda` for SATA and USB disks, `nvme0n1` for NVMe disks, `vda` for many virtual machines. Run `lsblk` to see the names on your system.

## Try it yourself

1. Install `sysstat` and run `iostat` to see the averages since startup.
2. Run `iostat -dh 2` and copy a large file in another terminal. Watch the `kB_wrtn/s` value change. Press `Ctrl+C` to stop.
3. Run `iostat -c 1 5` and look at the `%idle` column.

## Going further

- `iostat -t -x 5 > disk-report.txt` saves extended reports with timestamps to a file, so you can study them later.
- `iostat -o JSON` gives machine-readable output for scripts and monitoring tools.
- The `sysstat` package also includes `mpstat` (per-CPU statistics) and `sar` (history of system activity).

## Related commands

- `vmstat`: shows memory, CPU and I/O activity in one line per interval.
- `mpstat`: shows usage for each CPU.
- `top`: shows running processes and CPU usage.
- `lsblk`: lists disks and partitions.
- `df`: shows free space on each file system.
