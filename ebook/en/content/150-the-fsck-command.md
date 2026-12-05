# The `fsck` command

The `fsck` command checks a file system for errors and can repair them.

## What it does

A file system can get damaged when the power fails, when a disk is unplugged without unmounting, or when the system crashes. Then the records of which blocks belong to which file can disagree with each other. `fsck` (file system check) reads these records, finds the problems and fixes them.

`fsck` is a front end. It finds out the file system type and runs the right checker, such as `e2fsck` (also called `fsck.ext4`) for ext2, ext3 and ext4, or `fsck.fat` for FAT. Options that `fsck` does not know, such as `-n` or `-y`, are passed on to that checker.

By default, `fsck` checks a file system only if it is marked as not clean, and it asks before each repair. Most Linux systems also run it at boot. Run `fsck` only on file systems that are not mounted, and use `sudo`.

## Syntax

```bash
fsck [OPTIONS] [DEVICE...]
```

- `OPTIONS` change what `fsck` checks and how it repairs.
- `DEVICE` is the partition to check, such as `/dev/sdb1`. You can also give a mount point or label from `/etc/fstab`.

## Common options

The options `-n`, `-y`, `-f` and `-p` are passed to the checker. They work for ext2, ext3 and ext4, and most other checkers support them as well.

| Option | Long form | What it does |
|:---|:---|:---|
| `-n` | | Checks only, makes no changes, and answers "no" to every question |
| `-y` | | Answers "yes" to every question and repairs everything it can |
| `-p` | | Repairs safe problems without asking (preen mode, used at boot) |
| `-f` | | Forces a full check, even if the file system is marked clean |
| `-A` | | Checks all file systems listed in `/etc/fstab` |
| `-R` | | With `-A`, skips the root file system |
| `-M` | | Skips file systems that are mounted |
| `-N` | | Shows what `fsck` would run, without running it |
| `-t` | | Sets the file system type, such as `-t ext4` |
| `-C` | | Shows a progress bar |
| `-V` | | Shows what `fsck` does (verbose) |

## Examples

### 1. Check an unmounted partition

```bash
sudo umount /dev/sdb1
sudo fsck /dev/sdb1
```

Example output:

```text
fsck from util-linux 2.39.3
e2fsck 1.47.0 (5-Feb-2023)
/dev/sdb1: clean, 11/950272 files, 88239/3801088 blocks
```

The file system is marked clean, so `fsck` does not run a full check. It shows how many files (inodes) and blocks are in use.

### 2. Force a full check

```bash
sudo fsck -f /dev/sdb1
```

Example output:

```text
fsck from util-linux 2.39.3
e2fsck 1.47.0 (5-Feb-2023)
Pass 1: Checking inodes, blocks, and sizes
Pass 2: Checking directory structure
Pass 3: Checking directory connectivity
Pass 4: Checking reference counts
Pass 5: Checking group summary information
/dev/sdb1: 11/950272 files (0.0% non-contiguous), 88239/3801088 blocks
```

The check for ext4 has five passes. If none of them prints a message, the file system has no errors.

### 3. Check without changing anything

```bash
sudo fsck -n /dev/sdb1
```

Start with `-n` when you are not sure about the state of a disk. It reports problems but does not touch the disk.

### 4. Repair all problems without questions

```bash
sudo fsck -fy /dev/sdb1
```

Example output:

```text
fsck from util-linux 2.39.3
e2fsck 1.47.0 (5-Feb-2023)
Pass 1: Checking inodes, blocks, and sizes
Pass 2: Checking directory structure
Pass 3: Checking directory connectivity
Unconnected directory inode 12 (was in /)
Connect to /lost+found? yes

Pass 4: Checking reference counts
Inode 12 ref count is 3, should be 2.  Fix? yes

Pass 5: Checking group summary information

/dev/sdb1: ***** FILE SYSTEM WAS MODIFIED *****
/dev/sdb1: 12/950272 files (8.3% non-contiguous), 88240/3801088 blocks
```

Files and directories that lost their place are moved to the `lost+found` directory at the top of the file system. Their names are replaced by numbers, such as `#12`.

### 5. See which checker fsck would run

```bash
sudo fsck -N /dev/sdb1
```

Example output:

```text
fsck from util-linux 2.39.3
[/usr/sbin/fsck.ext4 (1) -- /dev/sdb1] fsck.ext4 /dev/sdb1 
```

### 6. Check the exit status

`fsck` reports the result in its exit status. Show it with `echo $?` right after `fsck`.

```bash
sudo fsck -n /dev/sdb1
echo $?
```

The most important values are:

- `0`: no errors.
- `1`: errors were found and fixed.
- `2`: errors were fixed, and the system should be rebooted.
- `4`: errors were found and not fixed.
- `8`: `fsck` itself failed, for example because the device does not exist.

## Tips and common mistakes

- **Warning: never run `fsck` on a mounted file system.** Repairing a file system while it is in use can destroy data. Unmount it first. For ext4, `e2fsck` stops with `/dev/sdb1 is mounted.` and `Cannot continue, aborting.`
- **Warning: `-y` can make things worse on a badly damaged disk.** It accepts every repair without asking. If the data is important, copy the whole disk first (for example with `ddrescue`) and run `fsck` on the copy.
- To check the root file system (`/`), you cannot unmount it. Boot from a live USB stick and check it from there, or let the system check it at the next boot.
- Do not stop `fsck` while it repairs. Wait until it finishes, even if it takes a long time on a large disk.
- Give `fsck` a partition (`/dev/sdb1`), not the whole disk (`/dev/sdb`).
- XFS does not use `fsck`. Use `sudo xfs_repair -n /dev/sdb1` to check and `sudo xfs_repair /dev/sdb1` to repair.
- `fsck` skips plain image files. To check a file system inside a file, run the checker directly, for example `fsck.ext4 disk.img`.

## Try it yourself

Practice on a file, not on a real disk.

1. Create a file with an ext4 file system and attach it as a loop device (a file used as a disk):

```bash
truncate -s 100M disk.img
mkfs.ext4 -q disk.img
sudo losetup --find --show disk.img
```

`losetup` prints the device it used, for example `/dev/loop0`. Use that name in the next steps.

2. Check it, then force a full check:

```bash
sudo fsck /dev/loop0
sudo fsck -f /dev/loop0
sudo losetup -d /dev/loop0
```

3. Damage the file system on purpose and repair it. The `debugfs` command here removes the directory entry of `docs`, so `docs` loses its place:

```bash
debugfs -w -R "mkdir docs" disk.img
debugfs -w -R "unlink docs" disk.img
fsck.ext4 -fy disk.img
```

You see the same messages as in example 4. Remove the file with `rm disk.img` when you are done.

## Going further

- If the main superblock (the block that describes the file system) is damaged, `e2fsck` can use a backup copy: `sudo e2fsck -b 32768 /dev/sdb1`. Run `sudo mkfs.ext4 -n /dev/sdb1` to list the backup locations without writing anything.
- `sudo e2fsck -fc /dev/sdb1` runs `badblocks` and marks bad blocks so that the file system does not use them.
- `sudo tune2fs -l /dev/sdb1 | grep -i 'last checked'` shows when the file system was last checked.
- The last field of each line in `/etc/fstab` sets the check order at boot: `1` for the root file system, `2` for others, `0` for no check.
- On systems with systemd, add `fsck.mode=force` to the kernel command line to force a check at the next boot.

## Related commands

- `e2fsck`: the checker for ext2, ext3 and ext4 that `fsck` calls.
- `umount`: unmounts a file system before you check it.
- `mkfs`: creates a new file system.
- `badblocks`: searches a device for damaged blocks.
- `tune2fs`: shows and changes settings of an ext4 file system.
- `lsblk`: lists disks and partitions, so you can find the right device.
