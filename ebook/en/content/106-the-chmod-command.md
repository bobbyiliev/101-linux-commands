# The `chmod` command

The `chmod` command changes the permissions of files and directories, which decide who can read, change or run them.

## What it does

Every file and directory in Linux has permissions. The name `chmod` is short for "change mode", and the mode is the set of permissions. Permissions are set for three kinds of users:

- `u`: the user who owns the file (the owner).
- `g`: the members of the file's group.
- `o`: all other users on the system.

Each of them can have three permissions: read (`r`), write (`w`) and execute (`x`). For a file, execute means you can run it as a program or script. For a directory, read means you can list its contents, write means you can create and delete files in it, and execute means you can enter it with `cd`.

Run `ls -l` to see the permissions. In `-rwxr-xr--`, the first character is the file type (`-` for a file, `d` for a directory). The next nine characters are three groups of three: owner (`rwx`), group (`r-x`) and others (`r--`). A `-` means the permission is missing.

## Syntax

```bash
chmod [OPTIONS] MODE FILE...
```

- `OPTIONS` change how `chmod` works, for example `-R` to include everything inside a directory.
- `MODE` is the new permissions. You can write it in symbolic form or in number form, as explained below.
- `FILE` is one or more files or directories to change.

**Symbolic form** uses letters. You write who, then an operator, then the permissions:

- Who: `u` (owner), `g` (group), `o` (others) or `a` (all three).
- Operator: `+` adds a permission, `-` removes it, and `=` sets exactly these permissions and removes the rest.
- Permissions: `r`, `w` and `x`.

So `u+x` means "give the owner execute permission", and `go-w` means "take write permission away from the group and others". You can join several changes with commas, for example `u=rwx,g=rx,o=r`. Symbolic form is good when you want to change one permission and keep the others.

**Number form** uses three digits. The first digit is for the owner, the second for the group and the third for others. Each digit is the sum of these numbers:

| Number | Permission |
|:---|:---|
| 4 | read (`r`) |
| 2 | write (`w`) |
| 1 | execute (`x`) |
| 0 | no permission |

Add the numbers for the permissions you want. 7 is 4 + 2 + 1 (`rwx`), 6 is 4 + 2 (`rw-`), 5 is 4 + 1 (`r-x`) and 4 is read only (`r--`). So `755` means the owner can read, write and execute, and the group and others can read and execute. Number form always sets all permissions at once.

Common values:

- `644` (`rw-r--r--`): normal files, such as documents and configuration files.
- `755` (`rwxr-xr-x`): scripts, programs and directories.
- `600` (`rw-------`): private files that only you can read and change, such as SSH keys.
- `700` (`rwx------`): private directories.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-R` | `--recursive` | Changes the directory and everything inside it |
| `-v` | `--verbose` | Prints a line for every file it processes |
| `-c` | `--changes` | Prints a line only when a permission really changes |
| `-f` | `--silent` | Hides most error messages |
| | `--reference=RFILE` | Copies the permissions of the file `RFILE` |

## Examples

### 1. Make a script executable

A new file has no execute permission, for example `rw-r--r--`, so you cannot run it. Add execute permission for the owner:

```bash
chmod u+x script.sh
ls -l script.sh
```

Example output:

```text
-rwxr--r-- 1 alex alex 512 Dec  5 10:32 script.sh
```

Now you can run the script with `./script.sh`.

### 2. Set permissions with numbers

```bash
chmod -v 644 notes.txt
```

Example output:

```text
mode of 'notes.txt' changed from 0600 (rw-------) to 0644 (rw-r--r--)
```

The owner can read and write the file. The group and others can only read it.

### 3. Remove a permission from the group and others

```bash
chmod go-w notes.txt
```

The group and others lose write permission. The owner's permissions and the read and execute permissions stay as they are.

### 4. Set all permissions at once with letters

```bash
chmod u=rwx,g=rx,o=r report.sh
```

This gives the same result as `chmod 754 report.sh`: the owner gets `rwx`, the group gets `r-x` and others get `r--`.

### 5. Keep a private file private

SSH refuses to use a private key that other users can read. Allow only the owner to read and write it:

```bash
chmod 600 ~/.ssh/id_ed25519
```

### 6. Change a directory and everything inside it

```bash
chmod -R g+w shared
```

The group of each file and directory inside `shared` now has write permission. Members of that group can change the files.

### 7. Copy the permissions of another file

```bash
chmod --reference=script.sh backup.sh
```

`backup.sh` now has exactly the same permissions as `script.sh`.

## Tips and common mistakes

- You can only change the permissions of files you own. For other files, use `sudo`. Otherwise you see `Operation not permitted`.
- Do not use `chmod 777` to fix a "Permission denied" error. It lets every user on the system change or replace the file. Check the owner with `ls -l` and use `chown` or a smaller mode such as `755` or `775` instead.
- `chmod -R 755 DIRECTORY` also makes every file inside executable. Use a capital `X` to add execute only to directories (and to files that are already executable): `chmod -R u=rwX,go=rX DIRECTORY`.
- To enter a directory you need `x` on it. A directory with `r` but no `x` lets you see the names but not open the files.
- A leading zero does not change the meaning: `0755` and `755` are the same.

## Try it yourself

1. Create a file with `touch test.txt`, then run `ls -l test.txt` and read its permissions.
2. Run `chmod 600 test.txt` and check the result with `ls -l`. Then run `chmod g+r test.txt` and check again.
3. Write the number form for `rwxr-x---`. Test your answer with `chmod` and `ls -l`.

## Going further

- A fourth digit in front sets special permissions: 4 is setuid, 2 is setgid and 1 is the sticky bit. For example, `chmod 1777 DIRECTORY` gives a shared directory where users can only delete their own files, like `/tmp`. `chmod 2775 DIRECTORY` makes new files inherit the directory's group.
- The `umask` value decides the permissions that new files get. Run `umask` to see it.
- [Linux permissions basics](https://www.digitalocean.com/community/tutorials/linux-permissions-basics-and-how-to-use-umask-on-a-vps#types-of-permissions) on DigitalOcean explains permissions and `umask` in more detail.

## Related commands

- `chown`: changes the owner and group of a file.
- `chgrp`: changes only the group of a file.
- `ls`: shows permissions with `ls -l`.
- `stat`: shows the permissions of a file in both letters and numbers.
- `umask`: sets the default permissions for new files.
