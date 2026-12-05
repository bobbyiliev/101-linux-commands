# The `fdisk` command

The `fdisk` command shows and changes the partition table of a disk.

## What it does

A disk is divided into partitions (separate areas, each of which can hold its own file system). The partition table is a small area at the start of the disk that records where each partition begins and ends. `fdisk` reads and edits this table. It supports the two common table types: GPT (used by modern systems) and MBR, also called DOS (older, limited to disks of 2 TB).

`fdisk` has two modes. With `-l`, it lists partition tables and exits without changing anything. With a disk name and no `-l`, it starts an interactive program where you type one-letter commands, such as `n` for a new partition and `w` to write the changes.

In interactive mode, changes stay in memory until you type `w`. If you type `q`, `fdisk` quits and the disk stays as it was. `fdisk` only edits the partition table. It does not create file systems; you use `mkfs` for that after partitioning.

## Syntax

```bash
fdisk [OPTIONS] DISK
fdisk -l [DISK...]
```

- `OPTIONS` change how `fdisk` works or what it shows.
- `DISK` is a whole disk, such as `/dev/sdb` or `/dev/nvme0n1`, not a partition such as `/dev/sdb1`.
- With `-l` and no disk, `fdisk` lists all disks.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-l` | `--list` | Lists the partition tables and exits |
| `-x` | `--list-details` | Like `-l`, but with more details |
| `-o` | `--output` | Chooses the columns to show, for example `-o Device,Size,Type` |
| `-t` | `--type` | Only recognizes the given table type, such as `gpt` or `dos` |
| | `--bytes` | Shows sizes in bytes |
| `-w` | `--wipe` | Wipes old file system signatures: `auto`, `always` or `never` |
| `-b` | `--sector-size` | Sets the sector size (`512`, `1024`, `2048` or `4096`) |
| `-L` | `--color` | Turns colors on or off: `auto`, `always` or `never` |

## Examples

### 1. List all disks and partitions

```bash
sudo fdisk -l
```

Example output (shortened):

```text
Disk /dev/sda: 238.47 GiB, 256060514304 bytes, 500118192 sectors
Disk model: Samsung SSD 860 
Units: sectors of 1 * 512 = 512 bytes
Sector size (logical/physical): 512 bytes / 512 bytes
I/O size (minimum/optimal): 512 bytes / 512 bytes
Disklabel type: gpt
Disk identifier: 3F8483F4-EA5B-41DB-9471-964B428BF863

Device       Start       End   Sectors   Size Type
/dev/sda1     2048   1050623   1048576   512M EFI System
/dev/sda2  1050624   3147775   2097152     1G Linux filesystem
/dev/sda3  3147776 500115455 496967680   237G Linux filesystem
```

`Disklabel type` shows the table type (`gpt` or `dos`). Each partition line shows where it starts and ends (in sectors of 512 bytes), its size and its type.

### 2. List one disk

```bash
sudo fdisk -l /dev/sdb
```

### 3. Show selected columns

```bash
sudo fdisk -l -o Device,Size,Type /dev/sda
```

### 4. Open a disk in interactive mode

```bash
sudo fdisk /dev/sdb
```

Example output:

```text
Welcome to fdisk (util-linux 2.39.3).
Changes will remain in memory only, until you decide to write them.
Be careful before using the write command.

Command (m for help):
```

At the prompt, type one letter and press Enter. The most used commands are:

- `m`: shows the help menu.
- `p`: prints the partition table.
- `n`: adds a new partition.
- `d`: deletes a partition.
- `t`: changes the type of a partition.
- `F`: lists free (unpartitioned) space.
- `g`: creates a new, empty GPT partition table.
- `o`: creates a new, empty MBR (DOS) partition table.
- `w`: writes the changes to the disk and exits.
- `q`: quits without saving any change.

### 5. Create a GPT table with one partition

This is a typical session on an empty disk. Press Enter to accept a default value.

```text
Command (m for help): g
Created a new GPT disklabel (GUID: 3F8483F4-EA5B-41DB-9471-964B428BF863).

Command (m for help): n
Partition number (1-128, default 1): 
First sector (2048-204766, default 2048): 
Last sector, +/-sectors or +/-size{K,M,G,T,P} (2048-204766, default 202751): 

Created a new partition 1 of type 'Linux filesystem' and of size 98 MiB.

Command (m for help): w
The partition table has been altered.
Syncing disks.
```

At the `Last sector` prompt you can type a size such as `+20G` instead of a sector number. After `w`, create a file system on the new partition, for example with `sudo mkfs.ext4 /dev/sdb1`.

### 6. Change the type of a partition

Inside `fdisk`, type `t`, choose the partition number, then type the type name or number. Type `L` at the prompt to see the list. For example, `swap` sets the type to Linux swap, and `uefi` sets it to EFI System on a GPT disk. Type `w` to save.

## Tips and common mistakes

- **Warning: `fdisk` can destroy all data on a disk.** Deleting a partition or creating a new partition table makes the old data very hard to recover. Check the disk name with `lsblk` before you start, and make a backup of important data first.
- Nothing changes until you type `w`. If you are not sure, type `q` to quit without saving.
- Give `fdisk` the whole disk (`/dev/sdb`), not a partition (`/dev/sdb1`).
- Do not change partitions on a disk that is mounted. Unmount its partitions first with `umount`.
- New partitions are empty. Format them with `mkfs` before you mount them.
- If the kernel does not see a new partition after `w`, run `sudo partprobe /dev/sdb` or reboot.
- Use GPT for new disks. MBR (DOS) is only needed for very old computers and some old devices.

## Try it yourself

Practice on a file instead of a real disk. `fdisk` can open a file as if it were a disk, and you do not need `sudo` for a file you own.

1. Create a 100 MB file:

```bash
truncate -s 100M disk.img
```

2. Open it with `fdisk disk.img`. Type `g` to create a GPT table, `n` to add a partition (press Enter three times to accept the defaults), `p` to print the table, and `w` to save.
3. Run `fdisk -l disk.img` and check that the partition `disk.img1` is listed. Delete the file with `rm disk.img` when you are done.

## Going further

- `sfdisk` is the script-friendly version of `fdisk`. `sudo sfdisk -d /dev/sdb > sdb-table.txt` saves the partition table to a file, and `sudo sfdisk /dev/sdb < sdb-table.txt` restores it.
- Inside `fdisk`, `O` saves the layout to a script file and `I` loads it.
- `x` opens an expert menu with low-level settings. Beginners do not need it.

## Related commands

- `lsblk`: lists disks and partitions, so you can find the right device.
- `parted`: another partition editor that can also run from scripts.
- `cfdisk`: a partition editor with a menu.
- `mkfs`: creates a file system on a partition.
- `partprobe`: tells the kernel to read the new partition table.
