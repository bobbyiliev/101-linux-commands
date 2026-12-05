# The `mkfs` command

The `mkfs` command formats a partition or disk by creating a new file system on it.

## What it does

A new partition is empty space. Before you can store files on it, it needs a file system: the structure that keeps track of file names, folders and where the data is. `mkfs` (make file system) writes this structure. Common file systems are ext4 (the default on most Linux systems), XFS (the default on Fedora Server and RHEL), FAT32 and exFAT (for USB sticks that also work on Windows and macOS) and NTFS (for Windows).

`mkfs` is a front end. It calls a separate tool for each file system type, such as `mkfs.ext4`, `mkfs.xfs` or `mkfs.fat`. You can use either form: `mkfs -t ext4 /dev/sdb1` and `mkfs.ext4 /dev/sdb1` do the same thing. If you do not give a type, `mkfs` creates ext2, which is old, so always choose a type.

Creating a file system replaces everything that was on the partition. You need root rights for real devices, so you run it with `sudo`.

## Syntax

```bash
mkfs [-t TYPE] [FS_OPTIONS] DEVICE
mkfs.TYPE [FS_OPTIONS] DEVICE
```

- `TYPE` is the file system type, such as `ext4`, `xfs` or `vfat`.
- `FS_OPTIONS` are options for that type. They are passed on to `mkfs.TYPE`.
- `DEVICE` is the partition to format, such as `/dev/sdb1`. It can also be an image file.

## Common options

The `-t` option belongs to `mkfs` itself. The other options in this table are for `mkfs.ext4`, the most used tool. Other types use different options (see the examples).

| Option | Long form | What it does |
|:---|:---|:---|
| `-t` | `--type` | Sets the file system type for `mkfs`, for example `-t ext4` |
| `-L` | | Sets a label (a name) for the file system |
| `-F` | | Forces formatting, even if the device already has a file system or is not a partition |
| `-q` | | Quiet mode, prints less output |
| `-n` | | Dry run: shows what would be done without writing anything |
| `-m` | | Sets the percentage of space reserved for root (default `5`) |
| `-b` | | Sets the block size in bytes, such as `4096` |
| `-T` | | Tunes the file system for a usage type, such as `largefile` or `small` |
| `-c` | | Checks the device for bad blocks before formatting |
| `-U` | | Sets the UUID of the file system |

## Examples

### 1. Create an ext4 file system

```bash
sudo mkfs.ext4 /dev/sdb1
```

Example output:

```text
mke2fs 1.47.0 (5-Feb-2023)
Creating filesystem with 3801088 4k blocks and 950272 inodes
Filesystem UUID: 6a1f2c3d-8e4b-4f5a-9c7d-0b1e2f3a4b5c
Superblock backups stored on blocks: 
	32768, 98304, 163840, 229376, 294912, 819200, 884736, 1605632, 2654208

Allocating group tables: done                            
Writing inode tables: done                            
Creating journal (16384 blocks): done
Writing superblocks and filesystem accounting information: done
```

The tool that does the work for ext4 is called `mke2fs`, so its name appears in the output. Keep a note of the superblock backups. `fsck` can use them to repair a damaged file system.

### 2. Use the -t form

```bash
sudo mkfs -t ext4 /dev/sdb1
```

This gives the same result as example 1.

### 3. Give the file system a label

```bash
sudo mkfs.ext4 -L backup /dev/sdb1
```

A label makes the disk easy to recognize. It shows in `lsblk -f`, and you can mount by label with `sudo mount LABEL=backup /mnt/backup`.

### 4. Format a USB stick for Windows and macOS

FAT32 works on almost every system. The label for FAT is set with `-n`, and should be in capital letters.

```bash
sudo mkfs.fat -F 32 -n MYUSB /dev/sdb1
```

FAT32 cannot store a file larger than 4 GB. For bigger files, use exFAT with `sudo mkfs.exfat -L MYUSB /dev/sdb1`.

### 5. Create an XFS file system

```bash
sudo mkfs.xfs -L data /dev/sdb1
```

If the partition already has a file system, `mkfs.xfs` refuses to continue. Add `-f` to overwrite it.

### 6. Answer the safety question

When `mkfs.ext4` finds an old file system on the device, it asks before it continues.

```bash
sudo mkfs.ext4 /dev/sdb1
```

Example output:

```text
mke2fs 1.47.0 (5-Feb-2023)
/dev/sdb1 contains a ext4 file system labelled 'old'
	created on Sat Dec  5 10:35:31 2026
Proceed anyway? (y,N) 
```

Type `y` only if you are sure that you no longer need the data. Press Enter to cancel.

### 7. Check what mkfs would do without writing

```bash
sudo mkfs.ext4 -n /dev/sdb1
```

The `-n` option prints the same summary as a real run, but writes nothing. This is useful to find the superblock backup locations of an existing file system.

## Tips and common mistakes

- **Warning: `mkfs` erases everything on the device.** Run `lsblk -f` first and check the device name twice. Formatting `/dev/sda1` instead of `/dev/sdb1` can wipe your system.
- Format a partition (`/dev/sdb1`), not the whole disk (`/dev/sdb`), unless you know you want no partition table.
- Unmount the partition before you format it. `mkfs` refuses to format a mounted file system.
- A new ext4 file system is owned by `root`. After you mount it, give your user access with `sudo chown alex:alex /mnt/data` (use your own user name).
- Some tools are in separate packages. Install `dosfstools` for `mkfs.fat`, `exfatprogs` for `mkfs.exfat`, `xfsprogs` for `mkfs.xfs` and `ntfs-3g` for `mkfs.ntfs`. Use `apt` on Ubuntu and Debian, or `dnf` on Fedora and RHEL.
- Run `ls /sbin/mkfs.*` to see which file system types your system can create.

## Try it yourself

Practice on a file instead of a real disk. You do not need `sudo` for a file you own.

1. Create a 100 MB file and format it as ext4 with a label:

```bash
truncate -s 100M disk.img
mkfs.ext4 -L practice disk.img
```

2. Check the result with `blkid disk.img`. It shows the label, the UUID and the type.

Example output:

```text
disk.img: LABEL="practice" UUID="b3482035-365c-4f99-abd7-61b16be8c0bd" BLOCK_SIZE="4096" TYPE="ext4"
```

3. Mount it to look inside, then clean up:

```bash
sudo mkdir -p /mnt/practice
sudo mount -o loop disk.img /mnt/practice
ls /mnt/practice
sudo umount /mnt/practice
rm disk.img
```

The new file system contains only the `lost+found` directory, which `fsck` uses for recovered files.

## Going further

- By default, ext4 reserves 5% of the space for `root`. On a large data disk you can lower this with `-m 1`, or later with `sudo tune2fs -m 1 /dev/sdb1`.
- `mkfs.ext4 -T largefile` creates fewer inodes, for disks that store a few big files such as videos. `-T small` creates more inodes, for many small files.
- To encrypt a disk, set up LUKS with `cryptsetup` first, then run `mkfs` on the opened device in `/dev/mapper/`.
- `mkswap` prepares a partition for swap space. It is not a `mkfs` type.

## Related commands

- `lsblk`: lists disks and partitions, with `-f` for file system details.
- `fdisk`, `parted`, `cfdisk`: create the partitions that you format with `mkfs`.
- `mount`: attaches the new file system to a directory.
- `fsck`: checks and repairs a file system.
- `blkid`: shows the type, label and UUID of a file system.
- `tune2fs`: changes settings of an existing ext4 file system.
