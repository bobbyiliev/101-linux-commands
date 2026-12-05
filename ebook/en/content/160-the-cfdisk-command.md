# The `cfdisk` command

The `cfdisk` command edits the partition table of a disk through a full-screen menu in the terminal.

## What it does

`cfdisk` does the same job as `fdisk`: it creates, deletes, resizes and changes the type of partitions. The difference is the interface. `cfdisk` shows the disk as a table of partitions and free space, with a row of buttons at the bottom. You move with the arrow keys and press Enter to choose an action.

Changes stay in memory until you choose `[ Write ]` and type `yes`. If you choose `[ Quit ]` before that, the disk stays as it was. Like `fdisk`, `cfdisk` only edits the partition table. It does not create file systems, so you run `mkfs` afterwards.

If the disk has no partition table, `cfdisk` first asks you to choose a table type: `gpt` (for modern systems), `dos` (MBR, for old systems), `sgi` or `sun`. You need root rights for real disks, so run it with `sudo`.

## Syntax

```bash
cfdisk [OPTIONS] [DISK]
```

- `OPTIONS` change how `cfdisk` starts.
- `DISK` is a whole disk, such as `/dev/sdb`. If you leave it out, `cfdisk` opens `/dev/sda`, so always name the disk.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-r` | `--read-only` | Opens the disk in read-only mode, so you can look without risk |
| `-z` | `--zero` | Starts with an empty partition table and ignores the current one |
| `-L` | `--color` | Turns colors on or off: `auto`, `always` or `never` |
| | `--lock` | Locks the disk while you edit it: `yes`, `no` or `nonblock` |
| `-h` | `--help` | Shows the options |
| `-V` | `--version` | Shows the version |

## Examples

### 1. Look at a disk without changing it

```bash
sudo cfdisk -r /dev/sda
```

Example output:

```text
                    Disk: /dev/sda
     Size: 238.47 GiB, 256060514304 bytes, 500118192 sectors
  Label: gpt, identifier: 3F8483F4-EA5B-41DB-9471-964B428BF863

    Device          Start        End    Sectors   Size Type
>>  /dev/sda1        2048    1050623    1048576   512M EFI System
    /dev/sda2     1050624    3147775    2097152     1G Linux filesystem
    /dev/sda3     3147776  500115455  496967680   237G Linux filesystem

 [ Delete ]  [ Resize ]  [  Quit  ]  [  Type  ]  [  Help  ]  [  Dump  ]
```

The `>>` marks the selected row. The lower part of the screen shows details about it, such as the partition UUID and type. In read-only mode there is no `[ Write ]` button, and the screen shows `Device is open in read-only mode`.

### 2. Open a disk to edit it

```bash
sudo cfdisk /dev/sdb
```

When a partition is selected, the buttons are `[ Delete ]`, `[ Resize ]`, `[ Quit ]`, `[ Type ]`, `[ Help ]`, `[ Write ]` and `[ Dump ]`. When free space is selected, you see `[ New ]` instead of `[ Delete ]` and `[ Resize ]`. On a `dos` disk there is also `[ Bootable ]`.

Use these keys:

- Up and Down arrows: select a partition or free space.
- Left and Right arrows: select a button.
- Enter: run the selected button.
- `q`: quit without writing.

### 3. Create a new partition

1. Select the `Free space` row.
2. Choose `[ New ]`.
3. Type a size, such as `20G`, or press Enter to use all free space.
4. On a `dos` disk, choose `primary` or `extended`.
5. Choose `[ Write ]` and type `yes` to save.
6. Choose `[ Quit ]`.

### 4. Change the type of a partition

Select the partition, choose `[ Type ]`, and pick a type from the list, for example `Linux swap` or `EFI System`. Then choose `[ Write ]` and type `yes`.

### 5. Start with an empty partition table

```bash
sudo cfdisk -z /dev/sdb
```

`cfdisk` ignores the current table and asks you to choose a table type. Nothing changes on the disk until you choose `[ Write ]`, but if you write, all old partitions are gone.

### 6. Format and mount the new partition

`cfdisk` does not format partitions. After you write and quit, create a file system and mount it:

```bash
sudo mkfs.ext4 /dev/sdb1
sudo mkdir -p /mnt/data
sudo mount /dev/sdb1 /mnt/data
```

## Tips and common mistakes

- **Warning: `cfdisk` can destroy all data on a disk.** After you choose `[ Write ]` and type `yes`, deleted partitions are gone. Check the disk name with `lsblk` first, and back up important data.
- Always name the disk. Running `sudo cfdisk` with no disk opens `/dev/sda`, which is often the disk your system runs from.
- Use `-r` when you only want to look. In read-only mode, `cfdisk` cannot write.
- Unmount all partitions on the disk before you change them.
- Before big changes, save the current table: `sudo sfdisk -d /dev/sdb > sdb-table.txt`. You can restore it with `sudo sfdisk /dev/sdb < sdb-table.txt`.
- If the kernel does not see the new partitions, run `sudo partprobe /dev/sdb` or reboot.

## Try it yourself

Practice on a file instead of a real disk. You do not need `sudo` for a file you own.

1. Create a 100 MB file and open it:

```bash
truncate -s 100M disk.img
cfdisk disk.img
```

2. Choose `gpt` as the label type. Select `Free space`, choose `[ New ]` and type `50M`. Create a second partition from the rest of the free space, and set its type to `Linux swap` with `[ Type ]`.
3. Choose `[ Write ]`, type `yes`, then `[ Quit ]`. Run `fdisk -l disk.img` to check the result, then remove the file with `rm disk.img`.

## Going further

- `[ Dump ]` saves the partition layout to a script file in `sfdisk` format. Press `L` on the label type screen to load such a file.
- `[ Resize ]` changes only the partition. Grow or shrink the file system with a tool such as `resize2fs` as well.
- On a `dos` (MBR) disk you can have at most four primary partitions. Create an extended partition if you need more. GPT does not have this limit.

## Related commands

- `fdisk`: a partition editor where you type one-letter commands.
- `parted`: a partition editor that can also run from scripts.
- `lsblk`: lists disks and partitions, so you can find the right device.
- `mkfs`: creates a file system on a partition.
- `sfdisk`: saves and restores partition tables.
