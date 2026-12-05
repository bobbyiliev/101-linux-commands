# The `uname` command

The `uname` command prints information about the system, such as the kernel name, the kernel version and the processor architecture.

## What it does

The kernel is the core part of the operating system. It talks to the hardware and runs your programs. `uname` tells you which kernel your system runs, which version it is, and what type of processor it is built for.

You use `uname` when you install software that needs a specific kernel or architecture, when you report a bug, or when you want to check which kernel is running after an update.

With no options, `uname` prints only the kernel name, which is `Linux` on every Linux system.

## Syntax

```bash
uname [OPTIONS]
```

- `OPTIONS` choose which pieces of information to print. You can combine them, for example `uname -sr`. The values are always printed in the same order, no matter the order of the options.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-a` | `--all` | Prints all information. Leaves out `-p` and `-i` if they are unknown |
| `-s` | `--kernel-name` | Prints the kernel name (this is the default) |
| `-n` | `--nodename` | Prints the host name of the machine on the network |
| `-r` | `--kernel-release` | Prints the kernel release, for example `6.8.0-49-generic` |
| `-v` | `--kernel-version` | Prints the kernel build version and date |
| `-m` | `--machine` | Prints the hardware architecture, for example `x86_64` or `aarch64` |
| `-p` | `--processor` | Prints the processor type, or `unknown` |
| `-i` | `--hardware-platform` | Prints the hardware platform, or `unknown` |
| `-o` | `--operating-system` | Prints the operating system, usually `GNU/Linux` |

## Examples

### 1. Print the kernel name

```bash
uname
```

Example output:

```text
Linux
```

### 2. Print all information

```bash
uname -a
```

Example output:

```text
Linux web01 6.8.0-49-generic #49-Ubuntu SMP PREEMPT_DYNAMIC Mon Nov  4 02:06:24 UTC 2024 x86_64 x86_64 x86_64 GNU/Linux
```

From left to right, the line shows the kernel name, the host name, the kernel release, the kernel version, the machine architecture, the processor, the hardware platform and the operating system.

### 3. Check the kernel release

```bash
uname -r
```

Example output:

```text
6.8.0-49-generic
```

This is the value you need most often, for example when you look for kernel headers or drivers that match your kernel.

### 4. Check the architecture

```bash
uname -m
```

Example output:

```text
x86_64
```

`x86_64` means a 64-bit Intel or AMD processor. `aarch64` means a 64-bit ARM processor, as used in many cloud servers and in a Raspberry Pi with a 64-bit system. Download programs built for the architecture you see here.

### 5. Combine several options

```bash
uname -srm
```

Example output:

```text
Linux 6.8.0-49-generic x86_64
```

### 6. Use the kernel release in a path

The shell replaces `$(uname -r)` with the output of the command before it runs the rest of the line.

```bash
ls /lib/modules/$(uname -r)
```

This lists the kernel modules (drivers) that belong to the running kernel.

## Tips and common mistakes

- `uname` shows the kernel, not the distribution. To see the distribution name and version, such as Ubuntu 24.04, use `cat /etc/os-release` or `lsb_release -a`.
- After a kernel update, `uname -r` still shows the old version until you restart the system.
- `-p` and `-i` are not portable. On some systems they print `unknown`. Use `-m` to check the architecture.
- `uname -n` and the `hostname` command show the same host name.

## Try it yourself

1. Run `uname -a` and find the kernel release in the output.
2. Run `uname -m` and check whether your system is `x86_64` or `aarch64`.
3. Compare the output of `uname -n` with the output of `hostname`.

## Related commands

- `hostname`: shows or sets the host name of the system.
- `lsb_release`: shows the name and version of the Linux distribution.
- `hostnamectl`: shows the host name, operating system and kernel on systemd systems.
- `lscpu`: shows details about the processor.
