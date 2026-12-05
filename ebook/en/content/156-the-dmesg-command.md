# The `dmesg` command

The `dmesg` command shows the messages of the Linux kernel, such as hardware detection, driver events and errors.

## What it does

The kernel is the core of the operating system. It writes messages to a memory area called the kernel ring buffer. These messages tell you which hardware the kernel found at boot, which drivers it loaded, and what happens later, for example when you plug in a USB stick or when a disk reports an error.

Run `dmesg` to print the whole buffer, oldest message first. By default, each line starts with the number of seconds since the system started, in square brackets. The buffer has a fixed size, so the oldest messages are removed when new ones arrive.

On Ubuntu and many other distributions, normal users are not allowed to read the kernel messages. Run `sudo dmesg` instead. Without `sudo`, you see this error:

```text
dmesg: read kernel buffer failed: Operation not permitted
```

## Syntax

```bash
dmesg [OPTIONS]
```

- `OPTIONS` change the time format, filter the messages, or follow new ones.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-T` | `--ctime` | Shows a readable date and time instead of seconds since boot |
| `-H` | `--human` | Readable output with colors and a pager |
| `-w` | `--follow` | Keeps running and prints new messages as they arrive |
| `-W` | `--follow-new` | Like `-w`, but prints only messages that arrive after you start it |
| `-l` | `--level=LIST` | Shows only messages of these levels, for example `err,warn` |
| `-f` | `--facility=LIST` | Shows only messages from these sources, for example `kern` |
| `-x` | `--decode` | Adds the facility and level to the start of each line |
| `-k` | `--kernel` | Shows only messages from the kernel itself |
| `-t` | `--notime` | Hides the time stamps |
| `-L` | `--color[=WHEN]` | Turns colors on or off (`auto`, `always` or `never`) |
| `-c` | `--read-clear` | Prints all messages and then clears the buffer |
| `-C` | `--clear` | Clears the buffer without printing it |

## Examples

### 1. Show all kernel messages

```bash
sudo dmesg
```

Example output:

```text
[    0.000000] Linux version 6.8.0-49-generic (buildd@lcy02-amd64-103) (x86_64-linux-gnu-gcc-13 (Ubuntu 13.2.0-23ubuntu4) 13.2.0, GNU ld (GNU Binutils for Ubuntu) 2.42) #49-Ubuntu SMP PREEMPT_DYNAMIC Mon Nov  4 02:06:24 UTC 2024 (Ubuntu 6.8.0-49.49-generic 6.8.12)
[    0.000000] Command line: BOOT_IMAGE=/vmlinuz-6.8.0-49-generic root=/dev/vda1 ro console=ttyS0
[    0.512304] Memory: 3962104K/4193784K available
[    1.204117] virtio_net virtio1 ens3: renamed from eth0
[    2.871022] EXT4-fs (vda1): mounted filesystem with ordered data mode.
```

The output is often thousands of lines long. Pipe it into `less` to scroll, or into `tail` to see only the newest messages: `sudo dmesg | tail -20`.

### 2. Show readable time stamps

```bash
sudo dmesg -T | tail -3
```

Example output:

```text
[Sat Dec  5 10:32:28 2026] eth0: renamed from veth2b8b859
[Sat Dec  5 10:32:28 2026] docker0: port 3(veth9f11500) entered blocking state
[Sat Dec  5 10:32:28 2026] docker0: port 3(veth9f11500) entered forwarding state
```

The time from `-T` can be wrong by a few minutes or more if the machine was suspended since the last boot.

### 3. Show only errors and warnings

```bash
sudo dmesg -l err,warn
```

The levels are `emerg`, `alert`, `crit`, `err`, `warn`, `notice`, `info` and `debug`, from most to least serious. Start with `err` and `warn` when you look for hardware or driver problems.

### 4. Watch what happens when you plug in a device

```bash
sudo dmesg -W
```

Leave the command running, then plug in a USB stick. Example output:

```text
[ 5123.441207] usb 1-2: new high-speed USB device number 5 using xhci_hcd
[ 5123.590112] usb 1-2: New USB device found, idVendor=0781, idProduct=5581, bcdDevice= 1.00
[ 5123.590125] usb 1-2: Product: Ultra
[ 5123.590128] usb 1-2: Manufacturer: SanDisk
[ 5124.612340] sd 2:0:0:0: [sdb] 60088320 512-byte logical blocks: (30.8 GB/28.7 GiB)
[ 5124.640115]  sdb: sdb1
[ 5124.641002] sd 2:0:0:0: [sdb] Attached SCSI removable disk
```

Now you know the device name (`/dev/sdb`) and the partition (`/dev/sdb1`). Press `Ctrl+C` to stop.

### 5. Search for a device or driver

```bash
sudo dmesg | grep -i usb
sudo dmesg | grep -i -E 'sda|nvme'
```

`grep -i` ignores upper and lower case. This is a quick way to check if the kernel found a disk, a network card or a USB device.

### 6. Show the level and source of each message

```bash
sudo dmesg -x | tail -3
```

Example output:

```text
kern  :info  : [943347.665278] br-99aa43e50dbb: port 2(veth255a363) entered disabled state
kern  :info  : [943347.692239] br-04219cae59c0: port 1(veth2910949) entered disabled state
kern  :info  : [943347.692301] veth9717467: renamed from eth0
```

## Tips and common mistakes

- Use `sudo` if you see `Operation not permitted`.
- The buffer only holds recent messages. On a system that has been running for weeks, the boot messages may already be gone. Use `journalctl -k -b` to read kernel messages that the journal saved.
- `sudo dmesg -C` deletes the messages from the buffer. Only use it when you want a clean start before a test.
- Messages about the out-of-memory killer (`Out of memory: Killed process`) explain why a program suddenly stopped. Search for them with `sudo dmesg | grep -i 'out of memory'`.
- `dmesg` does not work inside most Docker containers without extra rights, because the buffer belongs to the host kernel.

## Try it yourself

1. Run `sudo dmesg | head -20` and find the kernel version on the first line.
2. Run `sudo dmesg -T -l err,warn` and read the most recent warnings.
3. Run `sudo dmesg -W`, then plug in a USB device and watch the new lines.

## Going further

- Newer versions of `dmesg` (util-linux 2.39 and later, as in Ubuntu 24.04) accept `--since` and `--until`, for example `sudo dmesg --since "1 hour ago"`.
- `dmesg -J` prints the messages as JSON.
- The setting `kernel.dmesg_restrict` controls if normal users can read the buffer. Check it with `sysctl kernel.dmesg_restrict` (`1` means only root).

## Related commands

- `journalctl`: shows all system logs; `journalctl -k` shows kernel messages.
- `lsusb`: lists USB devices.
- `lsblk`: lists disks and partitions.
- `lspci`: lists PCI devices, such as network and graphics cards.
- `grep`: filters the output of `dmesg`.
