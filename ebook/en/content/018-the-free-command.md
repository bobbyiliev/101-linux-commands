# The `free` command

The `free` command shows how much memory (RAM) and swap space the system has, how much is in use, and how much is still available.

## What it does

RAM is the fast memory that running programs use. Swap is space on the disk that Linux uses as extra memory when RAM is full. Swap is much slower than RAM.

`free` prints one line for RAM (`Mem:`) and one line for swap (`Swap:`). Use it to check whether your system has enough memory, or to find out why it is slow.

By default, `free` shows the values in kibibytes (1 KiB is 1024 bytes). Most people add `-h` to see sizes such as `1.2Gi` or `512Mi`.

## Syntax

```bash
free [OPTIONS]
```

- `OPTIONS` choose the unit and how often the values are printed. With no options, `free` prints the values once, in kibibytes.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-h` | `--human` | Shows sizes in a readable unit, such as `Mi` or `Gi` |
| `-b` | `--bytes` | Shows sizes in bytes |
| `-k` | `--kibi` | Shows sizes in kibibytes (the default) |
| `-m` | `--mebi` | Shows sizes in mebibytes |
| `-g` | `--gibi` | Shows sizes in gibibytes |
| | `--si` | Uses powers of 1000 instead of 1024 |
| `-t` | `--total` | Adds a `Total:` line with RAM and swap added together |
| `-w` | `--wide` | Shows `buffers` and `cache` in two separate columns |
| `-s N` | `--seconds N` | Prints the values again every `N` seconds |
| `-c N` | `--count N` | Prints the values `N` times, then exits |

## Examples

### 1. Show memory usage in a readable format

```bash
free -h
```

Example output:

```text
               total        used        free      shared  buff/cache   available
Mem:            15Gi       4.5Gi       1.2Gi       380Mi       9.9Gi        11Gi
Swap:          2.0Gi          0B       2.0Gi
```

The columns mean:

- `total`: all the memory installed.
- `used`: memory that programs use right now.
- `free`: memory that nothing uses at all.
- `shared`: memory used by temporary file systems such as `tmpfs`, and memory that several programs share.
- `buff/cache`: memory that the kernel uses to keep recently used files in RAM, so they load faster the next time.
- `available`: an estimate of how much memory new programs can use without the system starting to swap.

### 2. Understand "free" and "available"

In the output above, `free` is only `1.2Gi`, but `available` is `11Gi`. This is normal and healthy.

Linux uses RAM that programs do not need as a cache for files. Unused RAM does nothing, so the kernel keeps file data in it to make the system faster. When a program asks for more memory, the kernel empties part of the cache and gives that memory to the program.

So look at the `available` column to see how much memory you really have left. A low `free` value alone does not mean that the system is out of memory. The system only runs low on memory when `available` is low and swap use keeps growing.

### 3. Show the values in mebibytes

```bash
free -m
```

Example output:

```text
               total        used        free      shared  buff/cache   available
Mem:           15812        4598        1236         380       10140       11214
Swap:           2047           0        2047
```

Whole numbers in one unit are easier to compare in scripts than values with mixed units.

### 4. Add a total line

```bash
free -h -t
```

Example output:

```text
               total        used        free      shared  buff/cache   available
Mem:            15Gi       4.5Gi       1.2Gi       380Mi       9.9Gi        11Gi
Swap:          2.0Gi          0B       2.0Gi
Total:          17Gi       4.5Gi       3.2Gi
```

The `Total:` line adds RAM and swap together.

### 5. Watch memory use over time

```bash
free -h -s 2 -c 5
```

This prints the memory usage every 2 seconds, 5 times. Run it while you start a large program to see how much memory it takes. Without `-c`, `free -s` keeps running until you press `Ctrl+C`.

### 6. Show buffers and cache separately

```bash
free -h -w
```

Example output:

```text
               total        used        free      shared     buffers       cache   available
Mem:            15Gi       4.5Gi       1.2Gi       380Mi       312Mi       9.6Gi        11Gi
Swap:          2.0Gi          0B       2.0Gi
```

## Tips and common mistakes

- Do not worry when `free` is close to zero. Check `available` instead.
- If swap `used` is high and keeps growing, and `available` is low, the system needs more RAM, or a program uses too much memory. Use `top` or `ps` to find it.
- `-h` uses binary units: `Gi` means gibibyte (1024 x 1024 x 1024 bytes). Use `--si` together with `-h` if you want units based on 1000.
- In a container, `free` may show the memory of the whole host, not the limit of the container.

## Try it yourself

1. Run `free -h` and find the values of `free` and `available`.
2. Run `free -h -s 1` in one terminal. Open a large program, such as a web browser, and watch the `used` value change. Press `Ctrl+C` to stop.
3. Run `free -h -t` and check that `Total:` is the sum of RAM and swap.

## Going further

- `free` reads its values from the file `/proc/meminfo`. Run `cat /proc/meminfo` to see all memory counters.
- `free -v` (`--committed`) adds a line that shows how much memory programs have asked for, compared to the limit the kernel allows.
- `swapon --show` lists the swap files and swap partitions in use.

## Related commands

- `top`: shows running processes and how much memory each one uses.
- `vmstat`: shows memory, swap and CPU activity over time.
- `ps`: lists processes. `ps aux --sort=-%mem | head` shows the processes that use the most memory.
- `df`: shows free space on disks.
