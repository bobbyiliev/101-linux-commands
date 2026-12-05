# The `lscpu` command

The `lscpu` command shows information about the processor (CPU), such as its model, architecture, number of cores and cache sizes.

## What it does

`lscpu` collects details about the CPU from the files `/proc/cpuinfo` and `/sys` and prints them in a readable list. You do not need root rights to run it.

Use it to find out which processor a machine has, how many CPUs it can use at the same time, and whether it supports features such as hardware virtualization. This is useful before you install software with CPU requirements or when you choose how many parallel jobs to run.

By default, `lscpu` prints a summary of the whole processor. Options let you show one line per CPU, cache details or JSON output.

## Syntax

```bash
lscpu [OPTIONS]
```

- `OPTIONS` change the output format. With no options, `lscpu` prints the summary.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-e` | `--extended` | Shows a table with one line per CPU |
| `-p` | `--parse` | Shows one line per CPU in a format for scripts |
| `-C` | `--caches` | Shows details about each CPU cache |
| `-J` | `--json` | Prints the output as JSON |
| `-a` | `--all` | Includes offline CPUs. Use it with `-e` or `-p` |
| `-b` | `--online` | Shows only online CPUs. Use it with `-e` or `-p` |
| `-c` | `--offline` | Shows only offline CPUs. Use it with `-e` or `-p` |
| `-B` | `--bytes` | Shows cache sizes in bytes |
| `-y` | `--physical` | Shows physical IDs instead of logical IDs |
| `-V` | `--version` | Shows the version and exits |

## Examples

### 1. Show a summary of the processor

```bash
lscpu
```

Example output:

```text
Architecture:             x86_64
  CPU op-mode(s):         32-bit, 64-bit
  Address sizes:          39 bits physical, 48 bits virtual
  Byte Order:             Little Endian
CPU(s):                   8
  On-line CPU(s) list:    0-7
Vendor ID:                GenuineIntel
  Model name:             Intel(R) Core(TM) i7-10510U CPU @ 1.80GHz
    CPU family:           6
    Model:                142
    Thread(s) per core:   2
    Core(s) per socket:   4
    Socket(s):            1
    CPU max MHz:          4900.0000
    CPU min MHz:          400.0000
Virtualization features:
  Virtualization:         VT-x
Caches (sum of all):
  L1d:                    128 KiB (4 instances)
  L1i:                    128 KiB (4 instances)
  L2:                     1 MiB (4 instances)
  L3:                     8 MiB (1 instance)
```

The most useful lines are:

- `Model name`: the name of the processor.
- `CPU(s)`: the number of CPUs that Linux can use at the same time.
- `Socket(s)`, `Core(s) per socket` and `Thread(s) per core`: how the CPUs are built. A socket is a physical processor chip. Here, 1 socket x 4 cores x 2 threads gives 8 CPUs.
- `Virtualization`: `VT-x` (Intel) or `AMD-V` (AMD) means the processor can run virtual machines with hardware support.

### 2. Show only the model name

```bash
lscpu | grep "Model name"
```

Example output:

```text
  Model name:             Intel(R) Core(TM) i7-10510U CPU @ 1.80GHz
```

### 3. Show one line per CPU

```bash
lscpu -e
```

Example output:

```text
CPU NODE SOCKET CORE L1d:L1i:L2:L3 ONLINE    MAXMHZ   MINMHZ       MHZ
  0    0      0    0 0:0:0:0          yes 4900.0000 400.0000 1800.0000
  1    0      0    1 1:1:1:0          yes 4900.0000 400.0000 1800.0000
  4    0      0    0 0:0:0:0          yes 4900.0000 400.0000 1800.0000
  5    0      0    1 1:1:1:0          yes 4900.0000 400.0000 1800.0000
```

CPUs `0` and `4` have the same `CORE` number. They are two threads that run on the same physical core.

### 4. Show the CPU caches

```bash
lscpu -C
```

Example output:

```text
NAME ONE-SIZE ALL-SIZE WAYS TYPE        LEVEL SETS PHY-LINE COHERENCY-SIZE
L1d       32K     128K    8 Data            1   64        1             64
L1i       32K     128K    8 Instruction     1   64        1             64
L2       256K       1M    4 Unified         2 1024        1             64
L3         8M       8M   16 Unified         3 8192        1             64
```

A cache is a small, fast memory inside the processor. `L1` is the smallest and fastest, `L3` is the largest and slowest.

### 5. Count the CPUs

```bash
nproc
```

Example output:

```text
8
```

The `nproc` command prints the same number as the `CPU(s)` line of `lscpu`. Use it in scripts, for example `make -j$(nproc)`.

### 6. Get the output as JSON

```bash
lscpu -J
```

JSON output is useful when another program or script reads the information.

## Tips and common mistakes

- `CPU(s)` counts threads, not physical cores. A processor with 4 cores and 2 threads per core shows `CPU(s): 8`.
- In a virtual machine or a container, `lscpu` shows the virtual CPUs that the host gives you, not the real hardware of the host.
- The `CPU MHz` value changes all the time, because modern processors change their speed to save power.
- The exact layout of the output depends on the version of `lscpu` and on the processor. ARM systems show different fields, such as `Cluster(s)` instead of `Socket(s)`.

## Try it yourself

1. Run `lscpu` and find the model name and the number of CPUs.
2. Multiply the values of `Socket(s)`, `Core(s) per socket` and `Thread(s) per core`. Check that the result matches `CPU(s)`.
3. Run `nproc` and compare the result with `lscpu`.

## Going further

- `lscpu -e=CPU,CORE,ONLINE` shows only the columns you choose. Run `lscpu --help` to see all column names.
- `cat /proc/cpuinfo` shows the raw information for each CPU that `lscpu` reads.
- `lscpu` also lists known CPU security issues (lines that start with `Vulnerability`) and whether the kernel protects against them.

## Related commands

- `nproc`: prints the number of CPUs available.
- `uname`: shows the kernel version and the architecture.
- `lspci`: lists PCI devices, such as graphics and network cards.
- `dmidecode`: shows hardware details from the BIOS, such as memory modules.
- `mpstat`: shows how busy each CPU is.
