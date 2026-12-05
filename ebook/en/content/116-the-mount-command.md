# The `mount` command

The `mount` command attaches a file system, such as a disk partition or a USB stick, to a directory so you can use its files.

## What it does

On Linux, all files are part of one directory tree that starts at `/`. A new disk or USB stick does not appear in this tree by itself. You attach it to a directory, called the mount point, and then the files on the device show up inside that directory. This is called mounting.

Run `mount` with no arguments to list all file systems that are mounted now. To mount a device, give `mount` the device and the mount point. Mounting needs root rights, so you use `sudo`.

To detach a file system again, use the `umount` command (note the spelling: there is no `n` after the `u`). Desktop systems often mount USB sticks for you under `/media/USERNAME`. On servers you usually mount devices yourself.

## Syntax

```bash
mount [OPTIONS] DEVICE DIRECTORY
mount [OPTIONS] DEVICE_OR_DIRECTORY
```

- `OPTIONS` change how the file system is mounted, for example read-only.
- `DEVICE` is the partition or file to mount, for example `/dev/sdb1`. You can also write `UUID=...` or `LABEL=...`.
- `DIRECTORY` is the mount point. It must already exist (create it with `mkdir`).
- With only one argument, `mount` looks up the other part in `/etc/fstab`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-t` | `--types` | Sets the file system type, such as `ext4`, `vfat` or `ntfs`. With no device, lists only that type |
| `-o` | `--options` | Sets mount options as a comma-separated list, for example `-o ro,noexec` |
| `-r` | `--read-only` | Mounts the file system read-only (same as `-o ro`) |
| `-w` | `--rw` | Mounts the file system read-write. This is the default |
| `-a` | `--all` | Mounts all file systems listed in `/etc/fstab` |
| `-l` | `--show-labels` | Shows file system labels when listing mounts |
| `-v` | `--verbose` | Prints what `mount` does |
| `-f` | `--fake` | Does everything except the real mount. Useful to test `/etc/fstab` |
| `-B` | `--bind` | Makes a directory also visible at a second place |
| `-L` | `--label` | Mounts the file system with the given label |
| `-U` | `--uuid` | Mounts the file system with the given UUID |

## Examples

### 1. List mounted file systems

```bash
mount
```

Example output (shortened):

```text
sysfs on /sys type sysfs (rw,nosuid,nodev,noexec,relatime)
proc on /proc type proc (rw,nosuid,nodev,noexec,relatime)
/dev/sda3 on / type ext4 (rw,relatime)
/dev/sda2 on /boot type ext4 (rw,relatime)
/dev/sda1 on /boot/efi type vfat (rw,relatime,fmask=0077,dmask=0077)
```

Each line shows the device, the mount point, the file system type and the mount options. The list is long because Linux also mounts many virtual file systems, such as `/proc` and `/sys`.

### 2. List only one file system type

```bash
mount -t ext4
```

Example output:

```text
/dev/sda3 on / type ext4 (rw,relatime)
/dev/sda2 on /boot type ext4 (rw,relatime)
```

### 3. Mount a USB stick

First find the device name with `lsblk`. Then create a mount point and mount the partition.

```bash
sudo mkdir -p /mnt/usb
sudo mount /dev/sdb1 /mnt/usb
ls /mnt/usb
```

`mount` detects the file system type by itself in most cases. When you are done, unmount it before you unplug the stick:

```bash
sudo umount /mnt/usb
```

### 4. Mount read-only

Read-only mode protects the data on the device. This is a good idea when you look at a disk from another computer or a disk that may be damaged.

```bash
sudo mount -o ro /dev/sdb1 /mnt/usb
```

### 5. Mount a FAT USB stick so your user can write to it

FAT and exFAT do not store Linux owners. The `uid` and `gid` options set who owns the files. `1000` is the ID of the first user on most systems (check yours with `id -u`).

```bash
sudo mount -t vfat -o uid=1000,gid=1000 /dev/sdb1 /mnt/usb
```

### 6. Mount a disk image file

The `loop` option lets you mount a file that contains a file system, such as an ISO image.

```bash
sudo mkdir -p /mnt/iso
sudo mount -o loop ubuntu-24.04-desktop-amd64.iso /mnt/iso
```

Example output:

```text
mount: /mnt/iso: WARNING: source write-protected, mounted read-only.
```

An ISO image is always read-only, so this warning is normal.

### 7. Remount with different options

You can change the options of a mounted file system without unmounting it. This example makes the root file system writable again, which you may need in a recovery shell.

```bash
sudo mount -o remount,rw /
```

### 8. Mount everything in /etc/fstab

The file `/etc/fstab` lists the file systems that the system mounts at boot. After you add a line to it, test it with:

```bash
sudo mount -a
```

If there is an error in the file, `mount -a` shows it now, instead of at the next boot. A line in `/etc/fstab` looks like this:

```text
UUID=8d2e4f1a-3b6c-4e9d-a1f2-7c5b9e0d3a48  /mnt/data  ext4  defaults  0  2
```

The fields are: the device, the mount point, the type, the options, the dump flag (almost always `0`) and the order for `fsck` at boot (`1` for `/`, `2` for other disks, `0` for no check).

## Tips and common mistakes

- The mount point must exist before you mount. If it does not, you get `mount point does not exist`. Create it with `sudo mkdir -p /mnt/usb`.
- If the mount point directory already has files in it, they are hidden while something is mounted on top. They come back after `umount`.
- `umount` fails with `target is busy` if a program uses a file on the device, or if your terminal is inside the mount point. Run `cd ~` and close the program, then try again.
- Always unmount a USB stick before you unplug it. Linux keeps some writes in memory, and unplugging early can lose data.
- A mistake in `/etc/fstab` can stop the system from booting. Run `sudo mount -a` after every change, and use UUIDs instead of names like `/dev/sdb1`, which can change.
- To mount NTFS or exFAT disks, your system needs support for them. Most current distributions include it. On older systems, install the `ntfs-3g` or `exfatprogs` package with `apt` or `dnf`.

## Try it yourself

This practice uses a file as a disk, so your real disks are not touched.

1. Create a file and put an ext4 file system on it:

```bash
truncate -s 100M disk.img
mkfs.ext4 -q disk.img
```

2. Mount it, write a file and look at it:

```bash
sudo mkdir -p /mnt/practice
sudo mount -o loop disk.img /mnt/practice
sudo touch /mnt/practice/hello.txt
ls /mnt/practice
mount -t ext4
```

3. Unmount it with `sudo umount /mnt/practice` and check that `hello.txt` is no longer visible in `/mnt/practice`.

## Going further

- `findmnt` shows mounted file systems as a tree and is easier to read than `mount`. `findmnt /mnt/usb` shows one mount point.
- `mount --bind /srv/data /var/www/data` makes the same directory visible at two places.
- On recent versions of util-linux, `mount --mkdir` creates the mount point for you.
- Options such as `noexec` (do not allow programs to run), `nosuid` and `nodev` make a mount safer. They are common for `/tmp` and USB devices.
- On systems with systemd, entries in `/etc/fstab` become systemd mount units. After you edit the file, run `sudo systemctl daemon-reload`.

## Related commands

- `umount`: detaches a mounted file system.
- `lsblk`: lists disks and partitions, with their mount points.
- `findmnt`: shows mounted file systems as a tree.
- `df`: shows free space on mounted file systems.
- `blkid`: shows the UUID and type of each file system.
