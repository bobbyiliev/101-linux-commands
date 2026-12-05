# Linux cheat sheet

A short reference of Linux basics: the file system layout, wildcards, regular expressions, redirection, editors, users, permissions, SSH, cron jobs and package managers. For a full explanation of each command, see the chapters of the [101 Linux Commands ebook](README.md#chapters).

## Basics

### File Hierarchy Standard (FHS)

| Path     | Content                             |
| -------- | ----------------------------------- |
| `/bin`   | Binaries (User)                     |
| `/boot`  | Static boot loader files            |
| `/etc`   | Host specific configs               |
| `/lib`   | Shared libraries and kernel modules |
| `/sbin`  | Binaries (System/root)              |
| `/var`   | Varying files (e.g. Logs)           |
| `/usr`   | 3rd party software                  |
| `/proc`  | Pseudo file system                  |
| `/sys`   | Pseudo file system                  |
| `/mnt`   | Mountpoint for internal drives      |
| `/media` | Mountpoint for external drives      |
| `/home`  | User homes                          |
| `/run`   | PID files of running processes      |

---

### Commands

**File System Commands**

| Command                                                                                                         | Options          | Description                                       |
| --------------------------------------------------------------------------------------------------------------- | ---------------- | ------------------------------------------------- |
| [`cd`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/002-the-cd-command.md)       | `-`              | Navigate to last dir                              |
|                                                                                                                 | `~`              | Navigate to home                                  |
|                                                                                                                 | `~username`      | Navigate to home of specified user                |
| [`pwd`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/006-the-pwd-command.md)     |                  | Print working dir                                 |
| [`ls`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/001-the-ls-command.md)       |                  | Print dir content                                 |
|                                                                                                                 | `-l`             | Format as list                                    |
|                                                                                                                 | `-a`             | Show hidden items (`-A` without `.` and `..`)     |
|                                                                                                                 | `-r`             | Invert order                                      |
|                                                                                                                 | `-R`             | Recurse                                           |
|                                                                                                                 | `-S`             | Sort by size                                      |
|                                                                                                                 | `-t`             | Sort by date modified                             |
| [`mkdir`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/014-the-mkdir-command.md) | `-p`             | Create dir with parents                           |
| [`cp`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/031-the-cp-command.md)       | `-r`             | Copy dir                                          |
| [`rmdir`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/103-the-rmdir-command.md) | `-p`             | Remove dir and empty parents                      |
| [`rm`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/040-the-rm-command.md)       | `-rf`            | Remove dir recursively, `-f` without confirmation |
| [`mv`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/032-the-mv-command.md)       |                  | Move recursively                                  |
| [`find`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/102-the-find-command.md)   | `-iname pattern` | Search dir/file case-insensitive                  |
|                                                                                                                 | `-mmin n`        | Last modified n minutes ago                       |
|                                                                                                                 | `-mtime n`       | Last modified n days ago                          |
|                                                                                                                 | `-regex pattern` | Path matches pattern                              |
|                                                                                                                 | `-size n[kMG]`   | By file size (`-n` less than; `+n` greater than)  |
|                                                                                                                 | `! searchparams` | Invert search                                     |

---

**File Manipulation**

| Command                                                                                                         | Options                                    | Description                                |
| --------------------------------------------------------------------------------------------------------------- | ------------------------------------------ | ------------------------------------------ |
| [`cat`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/003-the-cat-tac-command.md) | `file`                                     | Print content                              |
| [`tac`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/003-the-cat-tac-command.md) | `file`                                     | Print content inverted                     |
| [`sort`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/059-the-sort-command.md)   | `file`                                     | Print sorted                               |
|                                                                                                                 | `file -r -u`                               | Print sorted descending without dublicates |
| [`head`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/004-the-head-command.md)   | `-n10 file`                                | Print lines 5-10                           |
| [`tail`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/005-the-tail-command.md)   | `-f file`                                  | Print new lines automatically              |
| [`cut`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/098-the-cut-command.md)     | `-f -4,7-10,12,15- file`                   | Print selected fields (tab delimited)      |
|                                                                                                                 | `-c -4,7-10,12,15- file`                   | Print selected characters positions        |
|                                                                                                                 | `-f 2,4 -d, --output-delimiter=$'\t' file` | Change delimiter (but use tab for output)  |
| [`uniq`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/074-the-uniq-command.md)   | `file`                                     | Hide consecutive identical lines           |
|                                                                                                                 | `file -c`                                  | Show consecutive identical line count      |
|                                                                                                                 | `file -u`                                  | Hide consecutive identical lines           |
| `file`                                                                                                          | `file`                                     | Get file type                              |
| `wc`                                                                                                            | `file`                                     | Count Lines, Words, Chars (Bytes)          |

---

**Archiving**

| Command                                                                                                         | Options                          | Description                                         |
| --------------------------------------------------------------------------------------------------------------- | -------------------------------- | --------------------------------------------------- |
| [`tar`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/063-the-tar-command.md)     | `cfv archiv.tar file1 file2`     | Create archive / add or overwrite content           |
|                                                                                                                 | `tfv archiv.tar`                 | Show content                                        |
|                                                                                                                 | `xf archiv.tar [-C ~/extracted]` | Extract (and decompress) archive (to ~ / extracted) |
|                                                                                                                 | `cfvj archiv.tar.bz2 file`       | Create bzip2 compressed archive                     |
|                                                                                                                 | `cfvz archiv.tar.gz file`        | Create gzip compressed archive                      |
|                                                                                                                 | `cfa archiv.tar.[komp] file`     | create compressed archive (auto type based on name) |
| [`bzip2`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/069-the-bzip2-command.md) | `file1 file2`                    | Dateien (einzeln) komprimieren                      |
|                                                                                                                 | `-d file1 file2`                 | Compress files (one at a time)                      |
| [`gzip`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/015-the-gzip-command.md)   | `file1 file2`                    | Dateien (einzeln) komprimieren                      |
|                                                                                                                 | `-d file1 file2`                 | Decompress files                                    |

---

## Disk and File System Management

### General Disk Manipulation (non-LVM)

Creating physical partitions is **not required**! You can create PVs directly!

| Command                                                                                                   | Options                               | Description                          |
| --------------------------------------------------------------------------------------------------------- | ------------------------------------- | ------------------------------------ |
| `fdisk`                                                                                                   | `-l`                                  | List physical disks and partitions   |
|                                                                                                           | `/dev/sdb`<br>`n`                     | Create new partition                 |
|                                                                                                           | `/dev/sdb`<br>`t`<br>`8e`             | Change partition type to _Linux LVM_ |
| `mkfs.xfs`                                                                                                | `/dev/myVG/myVol`                     | Format LV with XFS                   |
| `mkfs.ext4`                                                                                               | `-f /dev/myVG/myVol`                  | Format LV with EXT4 (overwrite)      |
| `blkid`                                                                                                   | `/dev/myVG/myVol`                     | Show UUID and formatting of volume   |
| `mount`                                                                                                   |                                       | Show current mounted file systems    |
|                                                                                                           | `-t ext4 /dev/myVG/myVol /mountpoint` | Mount LV to /mountpoint              |
|                                                                                                           | `-a`                                  | Mount as configured in /etc/fstab    |
| `umount`                                                                                                  |                                       | Unmount a file system                |
|                                                                                                           | `/dev/myVG/myVol`                     | Unmount LV from /mountpoint          |
|                                                                                                           | `/mountpoint`                         | Unmount LV from /mountpoint          |
| [`df`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/010-the-df-command.md) | -                                     | Show disk usage                      |
| `xfs_growfs`                                                                                              | `/dev/myVG/myVol`                     | Resize xfs filesystem                |
| `resize2fs`                                                                                               | ` /dev/myVG/myVol`                    | Resize ext3/4 filesystem             |

---

**Other**

| Command                                                                                                     | Options         | Description                                |
| ----------------------------------------------------------------------------------------------------------- | --------------- | ------------------------------------------ |
| `<command>`                                                                                                 | `--help`        | Help of current command (not standardized) |
|                                                                                                             | `-h`            |                                            |
|                                                                                                             | `-?`            |                                            |
| [`man`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/024-the-man-command.md) | `<command>`     | Manual page of command                     |
|                                                                                                             | `-k keyword`    | Search command by keyword (oder `apropos`) |
| `alias`                                                                                                     |                 | Show aliases                               |
|                                                                                                             | `name='befehl'` | Create alias                               |

---

### Globs (Wildcards)

The dot `.` in front of hidden items is ignored by glob patterns!

| Character | Description             |
| --------- | ----------------------- |
| `?`       | Any single character    |
| `*`       | Any characters          |
| `[ac-e]`  | 1 character in enum     |
| `[!ac-e]` | 1 character not in enum |

### Regex

Bash itself does not know regex. Use programs like `grep`, `sed`, `awk`.

**Control characters**

| Character      | Description             |
| -------------- | ----------------------- |
| `.`            | Any single character    |
| `[ac-e]`       | 1 character in enum     |
| `[^ac-e]`      | 1 character not in enum |
| `^`            | Start of string         |
| `$`            | End of string           |
| `\d`           | Digit                   |
| `\D`           | Not a digit             |
| `\s`           | Whitespace              |
| `\S`           | Not a Whitespace        |
| `\<`           | Start of word           |
| `\>`           | End of word             |
| `pattern?`     | Quantifier 0 or 1       |
| `pattern*`     | Quantifier 0..n         |
| `pattern+`     | Quantifier 1..n         |
| `pattern{x}`   | Quantifier exactly x    |
| `pattern{x,}`  | Quantifier x..n         |
| `pattern{x,y}` | Quantifier x..y         |
| `pattern{,y}`  | Quantifier 0..y         |

**Grep**

| Command                                                                                                       | Options           | Description    |
| ------------------------------------------------------------------------------------------------------------- | ----------------- | -------------- |
| [`grep`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/107-the-grep-command.md) | `pattern file`    | Extended Regex |
|                                                                                                               | `-E pattern file` | Extended Regex |
|                                                                                                               | `-v pattern file` | Invert match   |
|                                                                                                               | `-w pattern file` | Word match     |
|                                                                                                               | `-i pattern file` | Ignore case    |

### Stream redirection

- `>` overwrite
- `>>` append

| Character             | Description                     |
| --------------------- | ------------------------------- |
| `> file` or `1> file` | STDOUT to file                  |
| `< file`              | Datei to STDIN                  |
| `2> file`             | STDERR to file                  |
| `2>&1`                | STDERR to same target as STDOUT |
| `> file 2>&1`         | STDOUT and STDERR to file       |

## Text Readers & Editors

### Less

| Command             | Description                     |
| ------------------- | ------------------------------- |
| `q`                 | Quit                            |
| `R`                 | Refresh content                 |
| `F`                 | Auto scroll                     |
| `g number`          | Go to line                      |
| `m lowercaseLetter` | Mark line                       |
| `' lowercaseLetter` | Go to mark                      |
| `/pattern`          | Search forward                  |
| `?pattern`          | Search backward                 |
| `n`                 | Next search result              |
| `N`                 | Last search result              |
| `ESC u`             | Remove highlighting from search |

### VI

[`VI/VIM`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/100-the-vim-command.md)
**Editing**

To leave editing mode press `ESC`.

| Command   | Description           |
| --------- | --------------------- |
| `i`       | insert before cursor  |
| `a`       | insert after cursor   |
| `A`       | insert at end of line |
| `o`       | new line below        |
| `O`       | new line above        |
| `u`       | undo                  |
| `.`       | repeat last command   |
| `yy`      | copy line             |
| `5yy`     | copy 5 lines          |
| `p`       | paste below           |
| `P`       | paste above           |
| `x`       | delete character      |
| `5x`      | delete 5 characters   |
| `dd`      | delete line           |
| `5dd`     | delete 5 lines        |
| `:10,20d` | delete lines 10-20    |
| `d0`      | delete to line begin  |
| `d$`      | delete to line end    |

**Navigation**

Navigate as usual with `arrow keys`, `home`, `end`, `pg up`, `pg dn`.

| Command | Description            |
| ------- | ---------------------- |
| `5G`    | go to line 5           |
| `H`     | go to top of screen    |
| `M`     | go to middle of screen |
| `L`     | go to end of screen    |
| `5w`    | move over 7 words      |
| `5b`    | move back 5 words      |

**Other**

| Command     | Description                  |
| ----------- | ---------------------------- |
| `/foo`      | search forward               |
| `?foo`      | search backwards             |
| `n`         | repeat search                |
| `:w`        | save                         |
| `:q`        | close                        |
| `:wq`       | save and close               |
| `:q!`       | close without saving         |
| `:!command` | run bash command             |
| `:r foo`    | read file foo into this file |

## User and Group Management

**UID**

| UID   | Type           |
| ----- | -------------- |
| <1000 | system account |
| >1000 | user account   |

**User Database**

User info without passwords is stored in `/etc/passwd`.

| username | PW  | UID  | GID  | GECOS | HOME        | SHELL     |
| -------- | --- | ---- | ---- | ----- | ----------- | --------- |
| hfict    | x   | 1000 | 1000 |       | /home/hfict | /bin/bash |

**Group Database**

Group info with secondary group members are stored in `/etc/group`.
Primary group members are identified by GID in user database.

| groupname | PW  | GID | Users       |
| --------- | --- | --- | ----------- |
| wheel     | x   | 10  | hfict,user2 |

**Password Database**

Hashed user passwords are stored in `/etc/shadow`.
Password encryption is configured in `/etc/login.defs`.

| username | PW     | Last PW change | Minimum | Maximum | Warn | Inactive | Expire |
| -------- | ------ | -------------- | ------- | ------- | ---- | -------- | ------ |
| hfict    | [hash] | 17803          | 0       | 99999   | 7    |          |        |

PW:

- `[hash]` Encrypted test password
- `! [hash]` Account locked
- `!!` or `*` Account locked, no password set

**Commands**

| Command                                                                                                             | Param                                         | Description                                           |
| ------------------------------------------------------------------------------------------------------------------- | --------------------------------------------- | ----------------------------------------------------- |
| `id`                                                                                                                | `username`                                    | Show a user's ID and groups                           |
| [`who`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/017-the-who-command.md)         |                                               | Show logged in users                                  |
| [`last`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/048-the-last-command.md)       |                                               | Show last logins                                      |
| `lastb`                                                                                                             |                                               | Show last failed logins                               |
| [`sudo`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/051-the-sudo-command.md)       | `-u user command`                             | Execute command with user rights (default is root)    |
|                                                                                                                     | `-i` or` su -`                                | Shell with root rights                                |
| [`su`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/044-the-su-command.md)           |                                               | Shell as root (non-login shell)                       |
|                                                                                                                     | `-`                                           | Shell as root (login shell)                           |
|                                                                                                                     | `- user`                                      | Shell as user                                         |
| [`useradd`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/080-the-useradd-command.md) | `-u 2101 -g primarygroup -c comment username` | Create user (without `-g`, new group will be created) |
| [`usermod`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/082-the-usermod-command.md) | `-G group1, group2`                           | Define (overwrite) secondary groups                   |
|                                                                                                                     | `-ag group, group2`                           | Add secondary groups                                  |
|                                                                                                                     | `-l username`                                 | Change username                                       |
|                                                                                                                     | `-L`                                          | Lock Account                                          |
|                                                                                                                     | `-U`                                          | Unlock Account                                        |
|                                                                                                                     | `-s shellpath`                                | Change shell                                          |
| [`userdel`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/081-the-userdel-command.md) | `-r username`                                 | Delete user including home and mail spool             |
| [`passwd`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/025-the-passwd-command.md)   | `username`                                    | Change password (interactive)                         |
| `groupadd`                                                                                                          | `groupname`                                   | Create group (optionally set GID with `-g`)           |
| `groupdel`                                                                                                          | `groupname`                                   | Delete group                                          |

## File System Permissions

Permissions can be set on:

- User (owner)
- Group (owner)
- Others

Only root can change _User_. _User_ can change _Group_.

Basic permissions (Add binary flags to combine):

| Char | Binary Flag | Permission |
| ---- | ----------- | ---------- |
| r    | 4           | read       |
| w    | 2           | write      |
| x    | 1           | execute    |

Advanced permissions (place in front of basic permissions: `chmod 1777 shared`).:

| Char  | Binary Flag | Name       | Description                                                                |
| ----- | ----------- | ---------- | -------------------------------------------------------------------------- |
| t / T | 1           | Sticky Bit | _Others_ can't delete content (only applicable for directories)            |
| s / S | 2           | SGID-Bit   | File: run with permissions of _Group_<br>Dir: New elements inherit _Group_ |
| s / S | 4           | SUID-Bit   | File is run with permissions of _User_ (only applicable for files)         |

Advanced permissions replace the **x** when using `ls -l`. Lower case if **x** is set, upper case if **x** is not set.

_Read_ permission on a directory only allows to see the directory itself but not it's contents. Use _execute_ permission to show contents.

**Commands**

| Command                                                                                                         | Options                  | Description                                       |
| --------------------------------------------------------------------------------------------------------------- | ------------------------ | ------------------------------------------------- |
| [`chmod`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/106-the-chmod-command.md) | `-R [uog] dirname`       | Set permissions recursively using binary flags    |
|                                                                                                                 | `+[suog] filename`       | Add permissions using binary flags                |
|                                                                                                                 | `-[suog] filename`       | Remove permissions using binary flags             |
|                                                                                                                 | `u+x filename`           | Add _execute_ permission for _User_               |
|                                                                                                                 | `g+wx filename`          | Add _write_ and _execute_ permissions for _Group_ |
|                                                                                                                 | `o-r filename`           | Remove _read_ permission for _Others_             |
| [`chown`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/101-the-chown-command.md) | `-R user:group filename` | Change owner (_User_ & _Group_) recursively       |
|                                                                                                                 | `user filename`          | Change owner (_User_)                             |
|                                                                                                                 | `:group filename`        | Change owner (_Group_)                            |
| `chgroup`                                                                                                       | `group filename`         | Change owner (_Group_)                            |

## SSH

[`SSH`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/089-the-ssh-command.md)
Configuration is done in `/etc/ssh/sshd_config`.

Reload SSH service with `systemctl reload sshd` to apply changes!

DenyUsers, AllowUsers, DenyGroups, AllowGroups override each other and are applied in the order listed above.

| Config            | Option             | Description                                   |
| ----------------- | ------------------ | --------------------------------------------- |
| `PermitRootLogin` | `no`               | Deny root to login via SSH                    |
|                   | `yes`              | Allow root to login via SSH                   |
|                   | `without-password` | Allow only with private/public key auth       |
| `AllowUsers`      | `user1 user2`      | Allow only user1 and user2                    |
| `DenyUsers`       | `user1 user2`      | Allow all users but user1 and user2           |
| `AllowGroups`     | `group1 group2`    | Allow only users from specified groups        |
| `DenyGroups`      | `group1 group2`    | Allow all users but those in specified groups |

## Cronjobs

**[`Crontab`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/091-the-crontab-command.md)**

Cronjobs are configured in crontab files. Do not edit these files directly. Use `crontab -e` instead. This runs all required actions to activate a cronjob after saving the edited crontab. The locations are as follows:

- `/var/spool/cron/username` user specific
- `/etc/crontab` system wide crontab

The format of the files is (user specific crontabs **do not** have the column _user-name_):

```
Example of job definition:
.---------------- minute (0 - 59 | */5 [every 5 minutes])
|  .------------- hour (0 - 23)
|  |  .---------- day of month (1 - 31)
|  |  |  .------- month (1 - 12) OR jan,feb,mar,apr ...
|  |  |  |  .---- day of week (0 - 6) (Sunday=0 or 7) OR sun,mon,tue,wed,thu,fri,sat
|  |  |  |  |
*  *  *  *  * user-name  command to be executed
```

| Command                          | Description                   |
| -------------------------------- | ----------------------------- |
| `rpm -q cronie`                  | Check if package is installed |
| `systemctl status crond.service` | Check if service is running   |
| `crontab -l`                     | List current users crontab    |
| `crontab -e`                     | Edit current users crontab    |
| `crontab -e -u username`         | Edit specific users crontab   |
| `crontab -r`                     | Remove current users crontab  |

**Script folders**

Scripts in one of the following directories will be executed at the interval specified by the directory's name:

- `/etc/cron.hourly`
- `/etc/cron.daily`
- `/etc/cron.weekly`
- `/etc/cron.monthly`

**Allow / Deny usage**

Add user names one per line to the following files:

- `/etc/cron.allow` Whitelist
- `/etc/cron.deny` Blacklist

If none of the files exists, all users are allowed.

**Logs and Results**

Execution of cronjobs is logged in `/var/log/cron`.
Results are sent to the users mail `/var/spool/mail/username`.

## Package Management

### RPM

[`RPM`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/075-the-rpm-command.md)

| Command                  | Description                               |
| ------------------------ | ----------------------------------------- |
| `rpm -i rpmfile\|rpmurl` | Install package                           |
| `rpm -e packagename`     | Uninstall package                         |
| `rpm -q packagename`     | Check if package is installed             |
| `rpm -ql packagename`    | List files in a package                   |
| `rpm -qa`                | List all installed packages               |
| `rpm -qf /path/to/file`  | Get package that installed the file       |
| `rpm -qf $(which <exe>)` | Get package that installed the executable |
| `rpm -V packagename`     | Validate installed package                |

### YUM

[`YUM`](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/053-the-yum-command.md) is configured in `/etc/yum.conf`

Repos are configured in `/etc/yum.repos.d/`

Log is in `/var/log/yum.log`

| Command                               | Description                               |
| ------------------------------------- | ----------------------------------------- |
| `yum install packagename [-y]`        | Install package (`-y` no confirm message) |
| `yum remove packagename`              | Uninstall package                         |
| `yum update`                          | Update all installed packages             |
| `yum update packagename`              | Update specific package                   |
| `yum update pattern*`                 | Update packages using wildcard            |
| `yum info packagename`                | Get detailed info about package           |
| `yum list packagename`                | List installed and available packages     |
| `yum search searchstring`             | search for a package (name & summary)     |
| `yum search all searchstring`         | search for a package (all infos)          |
| `yum deplist packagename`             | List dependencies of a package            |
| `yum reinstall packagename`           | Reinstall (corrupted) package             |
| `yumdownloader --resolve packagename` | Download rpm package with dependencies    |

---
