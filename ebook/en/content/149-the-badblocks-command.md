# The `badblocks` command

The `badblocks` command searches a disk or partition for blocks that cannot be read or written correctly.

## What it does

A bad block is a small area of a disk that no longer stores data reliably. Old hard drives, cheap USB sticks and SD cards often develop bad blocks. `badblocks` tests a device block by block and prints the number of each block that fails.

`badblocks` has three test modes:

- **Read-only test** (the default): reads every block. It is safe for your data.
- **Non-destructive read-write test** (`-n`): reads each block, writes test patterns, then writes the original data back. It is slower, and the device must not be mounted.
- **Destructive write test** (`-w`): writes test patterns over the whole device and reads them back. It **erases all data** on the device.

The `badblocks` command is part of the `e2fsprogs` package, which is installed on most Linux systems. It needs root rights for real devices, so you run it with `sudo`.

## Syntax

```bash
badblocks [OPTIONS] DEVICE [LAST_BLOCK [FIRST_BLOCK]]
```

- `OPTIONS` choose the test mode and the output.
- `DEVICE` is the disk or partition to test, such as `/dev/sdb`.
- `LAST_BLOCK` and `FIRST_BLOCK` limit the test to a range of blocks. If you leave them out, the whole device is tested.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-s` | | Shows the progress of the test |
| `-v` | | Verbose mode, prints more details and the error count |
| `-n` | | Non-destructive read-write test |
| `-w` | | Destructive write test. Erases all data on the device |
| `-o` | | Writes the list of bad blocks to a file |
| `-b` | | Sets the block size in bytes (default `1024`) |
| `-c` | | Sets how many blocks are tested at once (default `64`) |
| `-p` | | Repeats the test until this many passes find no new bad blocks |
| `-t` | | Sets the test pattern for `-w`, such as `0xaa` or `random` |
| `-e` | | Stops the test after this many bad blocks |

## Examples

### 1. Run a read-only test

```bash
sudo badblocks -sv /dev/sdb
```

Example output:

```text
Checking blocks 0 to 15297535
Checking for bad blocks (read-only test): done                                                 
Pass completed, 0 bad blocks found. (0/0/0 errors)
```

The three numbers in brackets are read errors, write errors and data errors (corruption). On a large disk, this test can take hours.

### 2. Save the list of bad blocks to a file

```bash
sudo badblocks -sv -o sdb-bad.txt /dev/sdb
```

The file has one block number per line. It is empty if no bad blocks were found.

### 3. Use a larger block size

```bash
sudo badblocks -sv -b 4096 /dev/sdb
```

A block size of 4096 bytes matches most modern disks and ext4 file systems. The block numbers in the output use this size, so the range now ends at a smaller number.

### 4. Run a non-destructive read-write test

Unmount the device first.

```bash
sudo umount /dev/sdb1
sudo badblocks -nsv /dev/sdb1
```

Example output:

```text
Checking for bad blocks in non-destructive read-write mode
From block 0 to 15296511
Testing with random pattern: done                                                 
Pass completed, 0 bad blocks found. (0/0/0 errors)
```

### 5. Run a destructive write test on an empty disk

Use this mode only on a new disk, or a disk whose data you no longer need.

```bash
sudo badblocks -wsv /dev/sdb
```

Example output:

```text
Checking for bad blocks in read-write mode
From block 0 to 15297535
Testing with pattern 0xaa: done                                                 
Reading and comparing: done                                                 
Testing with pattern 0x55: done                                                 
Reading and comparing: done                                                 
Testing with pattern 0xff: done                                                 
Reading and comparing: done                                                 
Testing with pattern 0x00: done                                                 
Reading and comparing: done                                                 
Pass completed, 0 bad blocks found. (0/0/0 errors)
```

The test writes four patterns to every block and reads each one back. It is the most thorough test, and it takes the longest.

### 6. Let the file system avoid bad blocks

For ext4, do not call `badblocks` by hand for this. Let `e2fsck` run it with the right block size and record the result:

```bash
sudo umount /dev/sdb1
sudo e2fsck -fc /dev/sdb1
```

After this, the file system does not use the bad blocks it found.

## Tips and common mistakes

- **Warning: `-w` erases everything on the device.** Never use `-w` on a disk with data you want to keep. Check the device name with `lsblk` first, because testing `/dev/sda` instead of `/dev/sdb` can wipe your system.
- Unmount the device before a `-n` or `-w` test. `badblocks` refuses to run these tests on a mounted device.
- If you save a list with `-o` for use with `e2fsck -l` or `mkfs.ext4 -l`, use the same block size as the file system (`-b 4096` for most ext4 file systems). A wrong block size marks the wrong blocks.
- Modern disks hide bad sectors by moving them to spare areas. If `badblocks` finds errors on such a disk, the spare areas are often used up. Back up your data and replace the disk.
- On SSDs, prefer the read-only test or the SMART self-test (`smartctl`). Write tests add wear to the SSD and tell you little.
- Tests on large disks can take many hours. Run them in a `tmux` or `screen` session, or with `nohup`, so they keep running if your connection drops.

## Try it yourself

Practice on a file instead of a real disk. You do not need `sudo` for a file you own.

1. Create a 20 MB file:

```bash
truncate -s 20M disk.img
```

2. Run a read-only test, then a destructive write test, on the file:

```bash
badblocks -sv disk.img
badblocks -wsv disk.img
```

3. Save the result to a file with `badblocks -v -o bad.txt disk.img`, and check with `wc -l bad.txt` that the list is empty. Remove both files with `rm disk.img bad.txt`.

## Going further

- `sudo e2fsck -fcc /dev/sdb1` runs the non-destructive read-write test instead of the read-only test.
- `sudo mkfs.ext4 -c /dev/sdb1` checks for bad blocks before it creates a file system.
- `-t random` makes `-w` use random data. You can give `-t` several times to use several patterns.
- `sudo smartctl -a /dev/sdb` (from the `smartmontools` package) shows the disk's own health data, such as the number of reallocated sectors.

## Related commands

- `e2fsck`: checks an ext4 file system and can run `badblocks` for you with `-c`.
- `mkfs`: creates a file system, and can check for bad blocks first.
- `smartctl`: shows the health data that a disk reports about itself.
- `lsblk`: lists disks and partitions, so you can find the right device.
- `fsck`: checks and repairs file systems.
