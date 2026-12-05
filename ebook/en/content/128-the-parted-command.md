# The `parted` command

The `parted` command creates, deletes, resizes and lists the partitions on a disk.

## What it does

`parted` (GNU Parted) edits the partition table of a disk, the small area that records where each partition starts and ends. It works with GPT and MBR (called `msdos` in `parted`) partition tables, and it handles very large disks.

You can use `parted` in two ways. Give it a disk and a command on the command line, and it runs that command and exits. Give it only a disk, and it starts an interactive session with a `(parted)` prompt where you type commands one by one.

Unlike `fdisk`, `parted` writes each change to the disk at once. There is no "save" step and no way to undo. `parted` needs root rights for real disks, so you run it with `sudo`.

## Syntax

```bash
parted [OPTIONS] [DEVICE [COMMAND [ARGUMENTS]...]]
```

- `OPTIONS` change how `parted` behaves, for example `-s` for script mode.
- `DEVICE` is a whole disk, such as `/dev/sdb`. If you leave it out, `parted` uses the first disk it finds.
- `COMMAND` is a `parted` command, such as `print` or `mkpart`. If you leave it out, `parted` starts the interactive session.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-l` | `--list` | Lists the partition layout of all disks |
| `-s` | `--script` | Never asks questions. Use it in scripts |
| `-a` | `--align` | Sets the alignment for new partitions: `none`, `cyl`, `min` or `opt` |
| `-m` | `--machine` | Prints output that is easy for programs to read |
| `-j` | `--json` | Prints output in JSON format |
| `-f` | `--fix` | In script mode, fixes problems instead of stopping |
| `-h` | `--help` | Shows the options and all `parted` commands |
| `-v` | `--version` | Shows the version |

The most used commands, which you type after the disk name or at the `(parted)` prompt, are:

- `print`: shows the partition table. `print free` also shows free space.
- `mklabel TYPE`: creates a new, empty partition table, for example `mklabel gpt`.
- `mkpart`: creates a partition.
- `rm NUMBER`: deletes a partition.
- `resizepart NUMBER END`: moves the end of a partition.
- `unit UNIT`: sets the unit for sizes, such as `MiB`, `GB` or `%`.
- `select DEVICE`: switches to another disk.
- `quit`: leaves the interactive session.

## Examples

### 1. List all disks and partitions

```bash
sudo parted -l
```

Example output:

```text
Model: ATA Samsung SSD 860 (scsi)
Disk /dev/sda: 256GB
Sector size (logical/physical): 512B/512B
Partition Table: gpt
Disk Flags: 

Number  Start   End     Size    File system  Name  Flags
 1      1049kB  538MB   537MB   fat32              boot, esp
 2      538MB   1612MB  1074MB  ext4
 3      1612MB  256GB   254GB   ext4
```

### 2. Show the partition table of one disk

```bash
sudo parted /dev/sdb print
```

### 3. Show sizes in MiB and show free space

```bash
sudo parted /dev/sdb unit MiB print free
```

### 4. Create a new GPT partition table

```bash
sudo parted /dev/sdb mklabel gpt
```

Example output:

```text
Warning: The existing disk label on /dev/sdb will be destroyed and all data on this disk will be lost. Do you want to continue?
Yes/No? Yes
```

This deletes every partition on the disk. Type `Yes` only if you are sure.

### 5. Create a partition

On a GPT disk, the arguments to `mkpart` are a name, a file system type, a start and an end:

```bash
sudo parted /dev/sdb mkpart data ext4 1MiB 100%
```

This creates one partition from 1 MiB to the end of the disk. Starting at `1MiB` gives good alignment, which matters for speed. On an `msdos` disk, the first argument is the partition type instead of a name, for example `mkpart primary ext4 1MiB 100%`.

The file system type only marks the partition. `parted` does not format it, so run `mkfs` afterwards:

```bash
sudo mkfs.ext4 /dev/sdb1
```

### 6. Run several commands in script mode

The `-s` option stops `parted` from asking questions, so you can use it in scripts.

```bash
sudo parted -s /dev/sdb mklabel gpt mkpart data ext4 1MiB 100%
```

### 7. Use the interactive session

```bash
sudo parted /dev/sdb
```

Example output:

```text
GNU Parted 3.6
Using /dev/sdb
Welcome to GNU Parted! Type 'help' to view a list of commands.
(parted) print
Model: USB Flash Drive (scsi)
Disk /dev/sdb: 15.7GB
Sector size (logical/physical): 512B/512B
Partition Table: gpt
Disk Flags: 

Number  Start   End     Size    File system  Name  Flags
 1      1049kB  15.7GB  15.7GB  ext4         data

(parted) quit
```

Type `help` at the prompt to see all commands, or `help mkpart` for help on one command.

## Tips and common mistakes

- **Warning: `parted` changes the disk at once.** Commands such as `mklabel`, `rm` and `resizepart` take effect as soon as you press Enter, and there is no undo. Check the disk name with `lsblk` before you start, and back up important data.
- Use `-s` with care. In script mode, `parted` does not ask before it deletes a partition table.
- Unmount all partitions of a disk before you change it.
- `resizepart` changes only the partition, not the file system inside it. To grow an ext4 file system after you grow its partition, run `sudo resize2fs /dev/sdb1`. To shrink, shrink the file system first, then the partition.
- Sizes in `MB` and `GB` are powers of 1000. Sizes in `MiB` and `GiB` are powers of 1024. Use `MiB` for start and end points to get exact alignment.
- `parted` is not always installed. Install it with `sudo apt install parted` on Ubuntu and Debian, or `sudo dnf install parted` on Fedora and RHEL.

## Try it yourself

Practice on a file instead of a real disk. You do not need `sudo` for a file you own.

1. Create a 100 MB file and give it a partition table:

```bash
truncate -s 100M disk.img
parted -s disk.img mklabel msdos
```

2. Create two partitions and print the table:

```bash
parted -s disk.img mkpart primary ext4 1MiB 50MiB
parted -s disk.img mkpart primary linux-swap 50MiB 100%
parted disk.img unit MiB print
```

Example output:

```text
Number  Start    End      Size     Type     File system  Flags
 1      1.00MiB  50.0MiB  49.0MiB  primary
 2      50.0MiB  100MiB   50.0MiB  primary               swap
```

3. Delete the second partition with `parted -s disk.img rm 2`, print the table again, then remove the file with `rm disk.img`.

## Going further

- `parted /dev/sdb align-check optimal 1` checks if partition 1 is aligned for best performance.
- `parted /dev/sdb set 1 esp on` marks partition 1 as an EFI System Partition on a GPT disk.
- `parted /dev/sdb name 1 backup` changes the name of a GPT partition.
- `rescue START END` looks for a lost partition between two points on the disk.
- GParted is a graphical program based on the same code. It can also move and resize file systems.

## Related commands

- `lsblk`: lists disks and partitions, so you can find the right device.
- `fdisk`: an interactive partition editor that saves changes only when you type `w`.
- `cfdisk`: a partition editor with a menu.
- `mkfs`: creates a file system on a partition.
- `resize2fs`: grows or shrinks an ext2, ext3 or ext4 file system.
