# The `stat` command

The `stat` command shows detailed information about a file, such as its size, owner, permissions and timestamps.

## What it does

`ls -l` shows a short summary of a file. `stat` shows everything the file system knows about it: the exact size, the number of disk blocks it uses, the inode number (the ID the file system uses for the file), the permissions in two forms, the owner and group, and four timestamps.

The four timestamps are:

- **Access**: the last time the file was read.
- **Modify**: the last time the contents of the file changed.
- **Change**: the last time the file's information changed, for example its permissions or owner.
- **Birth**: when the file was created. Some file systems do not record it, and then `stat` shows `-`.

With the `-c` option, you choose which pieces of information to print. This makes `stat` useful in scripts.

These are the most useful format sequences for `-c`:

| Sequence | Meaning |
|:---|:---|
| `%n` | File name |
| `%s` | Size in bytes |
| `%U` | User name of the owner |
| `%G` | Group name of the owner |
| `%a` | Permissions in octal, for example `644` |
| `%A` | Permissions in readable form, for example `-rw-r--r--` |
| `%F` | File type, for example `regular file` or `directory` |
| `%i` | Inode number |
| `%h` | Number of hard links |
| `%x` | Time of last access |
| `%y` | Time of last modification |
| `%z` | Time of last status change |
| `%w` | Time of birth, or `-` if unknown |

## Syntax

```bash
stat [OPTIONS] FILE...
```

- `OPTIONS` change what is shown and in which format.
- `FILE` is one or more files or directories to describe.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-c FORMAT` | `--format=FORMAT` | Prints only the information in `FORMAT`, followed by a new line |
| | `--printf=FORMAT` | Like `-c`, but understands `\n` and `\t`, and does not add a new line at the end |
| `-L` | `--dereference` | Shows information about the file a symbolic link points to, not the link itself |
| `-f` | `--file-system` | Shows information about the file system that holds the file |
| `-t` | `--terse` | Prints all information on one line, for scripts |

## Examples

### 1. Show all information about a file

```bash
stat notes.txt
```

Example output:

```text
  File: notes.txt
  Size: 35        	Blocks: 8          IO Block: 4096   regular file
Device: 8,1	Inode: 6708882     Links: 1
Access: (0644/-rw-r--r--)  Uid: ( 1001/    alex)   Gid: ( 1001/    alex)
Access: 2025-03-03 10:32:03.821095691 +0000
Modify: 2025-03-03 10:32:03.821135691 +0000
Change: 2025-03-03 10:32:03.821428067 +0000
 Birth: 2025-03-03 10:32:03.821095691 +0000
```

The file is 35 bytes, belongs to the user `alex`, and has the permissions `0644` (`-rw-r--r--`).

### 2. Print only the size of a file

```bash
stat -c %s notes.txt
```

Example output:

```text
35
```

### 3. Print several values on one line

```bash
stat -c '%n %U %a %s' notes.txt
```

Example output:

```text
notes.txt alex 644 35
```

Put the format in quotes when it contains spaces.

### 4. Print values with labels

```bash
stat --printf 'Owner: %U\nSize: %s bytes\n' notes.txt
```

Example output:

```text
Owner: alex
Size: 35 bytes
```

### 5. Show when a file was last changed

```bash
stat -c '%y' notes.txt
```

Example output:

```text
2025-03-03 10:32:03.821135691 +0000
```

### 6. Look at a symbolic link and its target

```bash
stat link.txt
stat -L link.txt
```

Example output:

```text
  File: link.txt -> notes.txt
  Size: 9         	Blocks: 0          IO Block: 4096   symbolic link
...
  File: link.txt
  Size: 35        	Blocks: 8          IO Block: 4096   regular file
...
```

Without `-L`, `stat` describes the link itself. With `-L`, it describes the file the link points to.

### 7. Show information about the file system

```bash
stat -f /
```

Example output:

```text
  File: "/"
    ID: 8dff083d2379ba86 Namelen: 255     Type: ext2/ext3
Block size: 4096       Fundamental block size: 4096
Blocks: Total: 36700160   Free: 24124660   Available: 22248437
Inodes: Total: 9338880    Free: 8812301
```

The `Type: ext2/ext3` line also covers `ext4` file systems.

## Tips and common mistakes

- "Modify" and "Change" are different. Editing the text of a file updates both. Running `chmod` on it updates only "Change".
- Many systems do not update the access time every time a file is read, to save disk writes. Do not rely on "Access" to know exactly when a file was last opened.
- The format letters are case sensitive. `%u` prints the user ID (a number such as `1001`), and `%U` prints the user name.
- On macOS and BSD systems, `stat` has different options. The examples here are for GNU/Linux.

## Try it yourself

1. Run `stat /etc/hostname` and find its owner and size.
2. Create a file with `touch test.txt`, run `stat test.txt`, then run `chmod 600 test.txt` and `stat test.txt` again. Only the "Change" time and the permissions are different.
3. Run `stat -c '%A %U %n' /etc/passwd /etc/shadow` to compare the permissions of two files.

## Going further

- Uppercase time sequences print the time as seconds since 1 January 1970 (the Unix epoch). For example, `%Y` is the modification time in seconds. This is easy to compare in scripts.
- `stat -c '%F' FILE` tells you the file type, which helps when a script must treat files and directories differently.
- `stat -c '%C' FILE` prints the SELinux security context on Fedora and Red Hat Enterprise Linux.

## Related commands

- `ls`: lists files, and `ls -l` shows a short summary of each one.
- `touch`: changes the timestamps of a file.
- `file`: guesses what kind of data a file contains.
- `du`: shows how much disk space files and directories use.
- `df`: shows free space on each file system.
