# The `df` command

The `df` command shows how much disk space is used and how much is free on each mounted file system.

## What it does

`df` stands for "disk free". A file system is a disk or partition that Linux has mounted (attached) to a directory, such as `/` or `/home`. `df` prints one line for each mounted file system, with its total size, the used space, the free space and where it is mounted.

Use `df` when you want to know whether a disk is getting full, for example before you download large files or when a program reports "No space left on device".

With no arguments, `df` lists all mounted file systems and shows sizes in blocks of 1 KiB. Add `-h` to see readable sizes such as `52G`. If you give `df` a file or directory, it shows only the file system that contains it.

## Syntax

```bash
df [OPTIONS] [FILE...]
```

- `OPTIONS` change the units and which file systems are shown.
- `FILE` is a file or directory. `df` shows the file system it is on. If you leave it out, `df` shows all file systems.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-h` | `--human-readable` | Shows sizes in powers of 1024, such as `512M` or `52G` |
| `-H` | `--si` | Shows sizes in powers of 1000, such as `1.1G` |
| `-T` | `--print-type` | Shows the type of each file system, such as `ext4` or `xfs` |
| `-i` | `--inodes` | Shows inode use instead of space use |
| `-t TYPE` | `--type=TYPE` | Shows only file systems of type `TYPE` |
| `-x TYPE` | `--exclude-type=TYPE` | Hides file systems of type `TYPE` |
| `-l` | `--local` | Shows only local file systems, not network ones |
| `-a` | `--all` | Also shows pseudo, duplicate and inaccessible file systems |
| | `--total` | Adds a line with the grand total |
| | `--output=FIELDS` | Shows only the columns you list |
| `-B SIZE` | `--block-size=SIZE` | Shows sizes in units of `SIZE`, for example `-BM` for mebibytes |

## Examples

### 1. Show disk space in a readable format

```bash
df -h
```

Example output:

```text
Filesystem      Size  Used Avail Use% Mounted on
tmpfs           1.6G  2.1M  1.6G   1% /run
/dev/sda2        98G   41G   52G  45% /
tmpfs           7.8G     0  7.8G   0% /dev/shm
tmpfs           5.0M  4.0K  5.0M   1% /run/lock
/dev/sda1       1.1G  6.1M  1.1G   1% /boot/efi
tmpfs           1.6G  120K  1.6G   1% /run/user/1000
```

The columns mean:

- `Filesystem`: the device or source of the file system. `/dev/sda2` is the second partition of the first disk.
- `Size`, `Used` and `Avail`: the total size, the used space and the space you can still use.
- `Use%`: how full the file system is.
- `Mounted on`: the directory where the file system is attached.

The `tmpfs` lines are temporary file systems that live in RAM. Their content is gone after a restart.

### 2. Check the disk of one directory

```bash
df -h /home
```

Example output:

```text
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda2        98G   41G   52G  45% /
```

Here `/home` is not a separate partition, so `df` shows the root file system (`/`). Use `df -h .` to check the file system of the current directory.

### 3. Show the file system type

```bash
df -hT /
```

Example output:

```text
Filesystem     Type  Size  Used Avail Use% Mounted on
/dev/sda2      ext4   98G   41G   52G  45% /
```

### 4. Hide temporary file systems

```bash
df -h -x tmpfs -x devtmpfs
```

Example output:

```text
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda2        98G   41G   52G  45% /
/dev/sda1       1.1G  6.1M  1.1G   1% /boot/efi
```

This makes the list shorter, so you see only the real disks. You can use `-x` more than once.

### 5. Check inode use

```bash
df -i /
```

Example output:

```text
Filesystem      Inodes  IUsed   IFree IUse% Mounted on
/dev/sda2      6553600 412318 6141282    7% /
```

Every file and directory uses one inode (a small record that describes the file). A file system can run out of inodes before it runs out of space, for example when a program creates millions of small files. When that happens, you cannot create new files even though `df -h` shows free space.

### 6. Choose the columns

```bash
df -h --output=source,size,avail,pcent,target
```

Example output:

```text
Filesystem      Size Avail Use% Mounted on
/dev/sda2        98G   52G  45% /
/dev/sda1       1.1G  1.1G   1% /boot/efi
```

The output above is shortened. Valid field names are `source`, `fstype`, `itotal`, `iused`, `iavail`, `ipcent`, `size`, `used`, `avail`, `pcent`, `file` and `target`.

### 7. Show a grand total

```bash
df -h --total -x tmpfs
```

The last line, `total`, adds up all the listed file systems.

## Tips and common mistakes

- `Used` and `Avail` together are often smaller than `Size`. On `ext4` file systems, about 5% of the space is kept for the root user, so the system can still work when the disk is full.
- `df` shows space per file system. To find out which directories use the space, use `du`, for example `du -sh /var/*`.
- If you delete a large file that a running program still has open, `df` does not show the space as free until that program closes the file or stops.
- The output of `df` also includes `squashfs` lines for each Snap package on Ubuntu. Add `-x squashfs` to hide them.

## Try it yourself

1. Run `df -h` and find the file system mounted on `/`. Note how full it is.
2. Run `df -hT` and find the type of each file system.
3. Run `df -h ~` to see which file system your home directory is on.

## Going further

- `-P` (`--portability`) prints each file system on one line in the POSIX format. This is safer when a script reads the output.
- `df --sync` asks the system to write pending data to the disks before it reads the values, so the numbers are more exact.
- `lsblk` shows all disks and partitions, including the ones that are not mounted.

## Related commands

- `du`: shows how much space files and directories use.
- `ncdu`: shows disk usage in an interactive screen.
- `lsblk`: lists disks and partitions.
- `mount`: attaches a file system to a directory, or lists mounted file systems.
- `free`: shows how much memory (RAM) is used and free.
