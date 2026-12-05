# The `quota` command

The `quota` command shows how much disk space and how many files a user or group is using, and the limits that are set for them.

## What it does

On servers that many people share, an administrator can set disk quotas. A quota is a limit on how much space, and how many files, a user or a group may use on a file system. `quota` shows your current use and these limits.

Run `quota` with no options to see your own quotas. Only root can see the quotas of other users.

There are two kinds of limits:

- The soft limit (`quota` column) is the normal limit. You can go over it for a short time, called the grace period, usually 7 days.
- The hard limit (`limit` column) can never be exceeded. When you reach it, you cannot write more data.

If no quotas are set for you, `quota` prints nothing.

### Installation

The `quota` command is in the `quota` package, which is often not installed by default.

On Debian and Ubuntu:

```bash
sudo apt install quota
```

On Fedora and Red Hat Enterprise Linux:

```bash
sudo dnf install quota
```

## Syntax

```bash
quota [OPTIONS] [USERNAME | GROUPNAME]
```

- `OPTIONS` choose what to show and how.
- `USERNAME` or `GROUPNAME` is the user or group to check. If you leave it out, `quota` shows your own quotas.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-u` | `--user` | Shows the quotas of a user (the default) |
| `-g` | `--group` | Shows the quotas of a group |
| `-s` | `--human-readable` | Shows sizes in units such as `M` and `G` instead of blocks |
| `-v` | `--verbose` | Also shows file systems where quotas are enabled but your use is zero |
| `-q` | `--quiet` | Shows only file systems where you are over a limit |
| `-l` | `--local-only` | Does not check network (NFS) file systems |
| `-w` | `--no-wrap` | Does not wrap long lines |

## Examples

### 1. Show your own quotas

```bash
quota -s
```

Example output:

```text
Disk quotas for user alex (uid 1001): 
     Filesystem   space   quota   limit   grace   files   quota   limit   grace
      /dev/sdb1    780M    900M    950M            4210       0       0        
```

`alex` uses 780 MB. The soft limit is 900 MB and the hard limit is 950 MB. There is no limit on the number of files (`0` means no limit).

### 2. Show the quotas of another user

```bash
sudo quota -s maria
```

### 3. Show the quotas of a group

```bash
sudo quota -gs developers
```

### 4. Check whether you are over a limit

```bash
quota -q
```

Example output:

```text
Block limit reached on /dev/sdb1
```

If you are not over any limit, the command prints nothing.

### 5. See a user who is over the soft limit

```bash
sudo quota -s sam
```

Example output:

```text
Disk quotas for user sam (uid 1002): 
     Filesystem   space   quota   limit   grace   files   quota   limit   grace
      /dev/sdb1    920M*   900M    950M   6days    5120       0       0        
```

The `*` shows that `sam` is over the soft limit. `sam` has 6 days left to delete files. After that, `sam` cannot write more data until the use is below the soft limit again.

## Tips and common mistakes

- Without `-s`, sizes are shown in blocks of 1 KB, which are hard to read. Add `-s`.
- Quotas only work on file systems that are mounted with quota support. If the administrator has not set them up, `quota` shows nothing.
- When you reach a hard limit, programs fail with errors such as `Disk quota exceeded`. Delete files you do not need, or ask the administrator for more space.
- Use `du -sh ~` to see which of your directories use the most space.

## Try it yourself

1. Install the `quota` package and run `quota -v`.
2. Run `du -sh ~` to see how much space your home directory uses.
3. Run `df -h` to see how much space is free on each file system.

## Going further

- Administrators set up quotas with these tools: `quotacheck` creates the quota files, `quotaon` turns quotas on, `edquota` and `setquota` set the limits, and `repquota` shows a report for all users.
- On ext4, quotas are turned on with the mount options `usrquota` and `grpquota` in `/etc/fstab`. On XFS, use `xfs_quota` to manage them.

## Related commands

- `repquota`: shows the quotas of all users on a file system.
- `edquota`: changes the quota limits of a user or group.
- `du`: shows how much space files and directories use.
- `df`: shows the free space on each file system.
