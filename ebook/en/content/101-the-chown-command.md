# The `chown` command

The `chown` command changes the owner and the group of files and directories.

## What it does

Every file and directory in Linux belongs to one user (the owner) and one group. The owner and group, together with the permissions, decide who can read and change the file. Run `ls -l` to see them: the third column is the owner and the fourth column is the group.

The name `chown` is short for "change owner". You use it when a file belongs to the wrong user, for example after you copy files as root, or when a web server needs to own the files of a website.

Only the root user can give a file to another user, so you usually run `chown` with `sudo`. A normal user can change the group of a file they own, but only to a group they are a member of.

## Syntax

```bash
chown [OPTIONS] [OWNER][:[GROUP]] FILE...
```

- `OPTIONS` change how `chown` works, for example `-R` to include everything inside a directory.
- `OWNER` is the new owner, as a user name or a user ID.
- `GROUP` is the new group, written after a colon.
- `FILE` is one or more files or directories to change.

The owner and group part can have these forms:

- `alex`: changes the owner to `alex`. The group stays the same.
- `alex:developers`: changes the owner to `alex` and the group to `developers`.
- `:developers`: changes only the group.
- `alex:`: changes the owner to `alex` and the group to the main group of `alex`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-R` | `--recursive` | Changes the directory and everything inside it |
| `-v` | `--verbose` | Prints a line for every file it processes |
| `-c` | `--changes` | Prints a line only when the owner or group really changes |
| `-f` | `--silent` | Hides most error messages |
| `-h` | `--no-dereference` | Changes a symbolic link itself instead of the file it points to |
| | `--reference=RFILE` | Copies the owner and group of the file `RFILE` |
| | `--from=OWNER:GROUP` | Changes only files that have this owner and group now |

## Examples

### 1. Change the owner of a file

```bash
sudo chown alex report.txt
ls -l report.txt
```

Example output:

```text
-rw-r--r-- 1 alex root 1024 Dec  5 10:34 report.txt
```

The owner is now `alex`. The group is still `root`.

### 2. Change the owner and the group

```bash
sudo chown alex:developers report.txt
```

### 3. Change only the group

Put nothing before the colon:

```bash
sudo chown :developers report.txt
```

This does the same as `sudo chgrp developers report.txt`.

### 4. See what changed

The `-v` option prints the old and the new owner.

```bash
sudo chown -v alex:developers report.txt
```

Example output:

```text
changed ownership of 'report.txt' from root:root to alex:developers
```

### 5. Change a directory and everything inside it

Web servers on Debian and Ubuntu run as the user `www-data`. Give it all the files of a website:

```bash
sudo chown -R www-data:www-data /var/www/mysite
```

On Fedora and Red Hat Enterprise Linux, the Apache web server uses the user `apache` instead.

### 6. Copy the owner and group from another file

```bash
sudo chown --reference=index.html about.html
```

`about.html` now has the same owner and group as `index.html`.

## Tips and common mistakes

- Without `sudo`, you usually get `Operation not permitted`. Only root can change the owner of a file.
- The user and group must exist. If they do not, you see `chown: invalid user: 'bob'`. Check with `id bob` or `getent group developers`.
- Be careful with `-R`. Check the path before you press Enter. Running `sudo chown -R` on a system directory such as `/usr` or `/etc` can break your system.
- `chown` changes only the owner and group, not the permissions. Use `chmod` to change who can read, write or run the file.
- You can use numbers instead of names, for example `sudo chown 1001:1001 file.txt`. This is useful for files that belong to users on another system or in a container.

## Try it yourself

1. Run `ls -l ~` and look at the owner and group of your files.
2. Create a file with `sudo touch /tmp/test.txt`. It belongs to root. Then make it yours with `sudo chown $USER: /tmp/test.txt` and check the result with `ls -l /tmp/test.txt`.
3. Run `groups` to see your groups, then change the group of a file you own to one of them with `chown :GROUP FILE` (no `sudo` needed).

## Going further

- `chown --from=sam alex -R /srv/shared` changes the owner to `alex` only for files that `sam` owns now. The other files stay as they are.
- With `-R`, the options `-H`, `-L` and `-P` control whether `chown` follows symbolic links to directories. `-P` (do not follow) is the default.

## Related commands

- `chmod`: changes the permissions of a file.
- `chgrp`: changes only the group of a file.
- `ls`: shows the owner and group with `ls -l`.
- `id`: shows the user ID and groups of a user.
- `groups`: shows which groups a user belongs to.
