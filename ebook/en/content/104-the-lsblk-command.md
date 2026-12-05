# The `lsblk` command

The `lsblk` command lists the disks, partitions and other block devices on your system as a tree.

## What it does

A block device is a storage device that the system reads and writes in blocks, such as a hard disk, an SSD, a USB stick or a partition on one of them. `lsblk` shows each device with its size, its type and the directory where it is mounted (attached to the file system tree).

Use `lsblk` before you partition, format or mount a disk. It shows the device names (such as `/dev/sda` or `/dev/nvme0n1`) so you can pick the right one.

By default, `lsblk` shows all block devices as a tree: each disk, with its partitions indented below it. It does not need root rights, and it only reads information, so it is safe to run at any time.

## Syntax

```bash
lsblk [OPTIONS] [DEVICE...]
```

- `OPTIONS` change which columns and devices are shown.
- `DEVICE` is a device to show, for example `/dev/sda`. If you leave it out, `lsblk` shows all devices.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-f` | `--fs` | Shows file system information: type, label, UUID and free space |
| `-o` | `--output` | Shows only the columns you list, for example `-o NAME,SIZE` |
| `-p` | `--paths` | Shows full device paths such as `/dev/sda1` |
| `-d` | `--nodeps` | Shows only whole disks, without their partitions |
| `-a` | `--all` | Also shows empty devices |
| `-b` | `--bytes` | Shows sizes in bytes instead of `20G` or `512M` |
| `-l` | `--list` | Shows a plain list instead of a tree |
| `-m` | `--perms` | Shows the owner, group and permissions of each device |
| `-n` | `--noheadings` | Leaves out the header line |
| `-J` | `--json` | Prints the output in JSON format |
| `-e` | `--exclude` | Hides devices by major number, for example `-e 7` hides loop devices |

## Examples

### 1. List all block devices

```bash
lsblk
```

Example output:

```text
NAME   MAJ:MIN RM   SIZE RO TYPE MOUNTPOINTS
sda      8:0    0 238.5G  0 disk 
├─sda1   8:1    0   512M  0 part /boot/efi
├─sda2   8:2    0     1G  0 part /boot
└─sda3   8:3    0   237G  0 part /
sdb      8:16   1  14.6G  0 disk 
└─sdb1   8:17   1  14.6G  0 part /media/alex/USB
```

The columns mean:

- `NAME`: the device name. Add `/dev/` in front to get the path, for example `/dev/sda1`.
- `MAJ:MIN`: the major and minor device numbers that the kernel uses.
- `RM`: `1` if the device is removable, such as a USB stick.
- `SIZE`: the size of the device.
- `RO`: `1` if the device is read-only.
- `TYPE`: `disk` for a whole disk, `part` for a partition, `loop` for a loop device (a file used as a disk).
- `MOUNTPOINTS`: where the device is mounted. It is empty if the device is not mounted.

### 2. Show one disk only

```bash
lsblk /dev/sdb
```

Example output:

```text
NAME   MAJ:MIN RM  SIZE RO TYPE MOUNTPOINTS
sdb      8:16   1 14.6G  0 disk 
└─sdb1   8:17   1 14.6G  0 part /media/alex/USB
```

### 3. Show file systems, labels and UUIDs

```bash
lsblk -f
```

Example output:

```text
NAME   FSTYPE FSVER LABEL UUID                                 FSAVAIL FSUSE% MOUNTPOINTS
sda                                                                           
├─sda1 vfat   FAT32       5A1B-2C3D                             505.8M     1% /boot/efi
├─sda2 ext4   1.0         0f3c2a6e-5b1d-4c8e-9a7f-2e6d8b4c1a90  776.4M    13% /boot
└─sda3 ext4   1.0         8d2e4f1a-3b6c-4e9d-a1f2-7c5b9e0d3a48  180.2G    18% /
sdb                                                                           
└─sdb1 vfat   FAT32 USB   1234-ABCD                              14.5G     1% /media/alex/USB
```

The UUID is a unique ID for the file system. You can use it in `/etc/fstab` to mount a disk at boot, because it does not change when the device name changes.

### 4. Choose the columns

```bash
lsblk -o NAME,SIZE,TYPE,MOUNTPOINTS
```

Example output:

```text
NAME     SIZE TYPE MOUNTPOINTS
sda    238.5G disk 
├─sda1   512M part /boot/efi
├─sda2     1G part /boot
└─sda3   237G part /
```

Run `lsblk --help` to see all column names, such as `MODEL`, `SERIAL`, `UUID` and `ROTA` (`1` for a spinning disk, `0` for an SSD).

### 5. Show only whole disks

```bash
lsblk -d -o NAME,SIZE,MODEL
```

Example output:

```text
NAME   SIZE MODEL
sda  238.5G Samsung SSD 860 EVO 250GB
sdb   14.6G USB Flash Drive
```

### 6. Hide loop devices

On Ubuntu, Snap packages create many `loop` devices. Loop devices have the major number `7`, so `-e 7` hides them.

```bash
lsblk -e 7
```

### 7. Find a USB stick you plugged in

Run `lsblk` before and after you plug in the device. The new line is your USB stick.

```bash
lsblk -p -o NAME,SIZE,RM,TYPE,MOUNTPOINTS
```

Example output:

```text
NAME           SIZE RM TYPE MOUNTPOINTS
/dev/sda     238.5G  0 disk 
├─/dev/sda1    512M  0 part /boot/efi
├─/dev/sda2      1G  0 part /boot
└─/dev/sda3    237G  0 part /
/dev/sdb      14.6G  1 disk 
└─/dev/sdb1   14.6G  1 part 
```

The `RM` column shows `1` for the removable device.

## Tips and common mistakes

- Always check the device name with `lsblk` before you run `fdisk`, `parted`, `mkfs` or `dd`. Choosing the wrong disk can destroy your data.
- Device names can change between reboots, especially for USB devices. Do not assume that `/dev/sdb` is always the same disk. Use the UUID or label from `lsblk -f` in scripts and in `/etc/fstab`.
- NVMe SSDs use names like `nvme0n1` for the disk and `nvme0n1p1` for the first partition. SATA and USB disks use names like `sda` and `sda1`.
- Some columns, such as `FSAVAIL` and `FSUSE%`, are only filled in for mounted file systems.

## Try it yourself

1. Run `lsblk` and find the partition that is mounted on `/`.
2. Run `lsblk -f` and write down the file system type of that partition.
3. Create a practice disk from a file and look at it:

```bash
truncate -s 100M disk.img
sudo losetup --find --show disk.img
lsblk /dev/loop0
sudo losetup -d /dev/loop0
```

The `losetup` command prints the name of the loop device it used. It may be a different number, such as `/dev/loop8`. Use that name in the next two commands.

## Going further

- `lsblk -J` prints JSON, which is useful in scripts together with a tool such as `jq`.
- `lsblk -t` shows topology information, such as the sector size and the I/O scheduler.
- `lsblk -S` shows only SCSI devices (this includes most SATA and USB disks), with their vendor and model.
- `lsblk` exits with code `32` if none of the devices you named exist, and `64` if only some of them exist.

## Related commands

- `blkid`: shows the type, label and UUID of each file system.
- `df`: shows how much space is used on mounted file systems.
- `mount`: attaches a file system to a directory.
- `fdisk`: shows and changes the partition table of a disk.
- `findmnt`: lists mounted file systems as a tree.
