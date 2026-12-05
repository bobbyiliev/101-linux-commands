# The `lsof` command

The `lsof` command lists open files and the processes that use them, including network connections.

## What it does

The name `lsof` means "list open files". On Linux, many things count as files: regular files, directories, devices, libraries, pipes and network sockets (network connections). `lsof` shows which process has each of them open.

You use `lsof` to answer questions such as "which program is using this file", "which program listens on port 8080" or "why can I not unmount this USB drive".

With no arguments, `lsof` lists every open file of every process. This list is very long, so you usually filter it by file, directory, user, process or port. Without `sudo`, you only see full details for your own processes.

`lsof` is not always installed. Install it with `sudo apt install lsof` on Ubuntu and Debian, or `sudo dnf install lsof` on Fedora and RHEL.

## Syntax

```bash
lsof [OPTIONS] [FILE...]
```

- `OPTIONS` choose which open files to show, for example by user (`-u`) or port (`-i`).
- `FILE` is a file or directory. `lsof` shows only the processes that have this file open.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-i [ADDRESS]` | | Shows network connections. Add `:PORT`, `tcp` or `udp` to filter, for example `-i :80` |
| `-u USER` | | Shows files opened by `USER`. Use `^USER` to exclude a user |
| `-p PID` | | Shows files opened by the process with this process ID |
| `-c NAME` | | Shows files opened by processes whose name starts with `NAME` |
| `+D DIRECTORY` | | Shows open files in `DIRECTORY` and all its subdirectories |
| `+d DIRECTORY` | | Shows open files in `DIRECTORY`, without subdirectories |
| `-t` | | Prints only the process IDs. Useful with `kill` |
| `-n` | | Shows IP addresses instead of host names |
| `-P` | | Shows port numbers instead of service names (`8080` instead of `http-alt`) |
| `-a` | | Combines filters with AND. By default, `lsof` shows files that match any filter |

## Examples

### 1. Find which process uses a file

```bash
lsof /tmp/notes.txt
```

Example output:

```text
COMMAND  PID USER   FD   TYPE DEVICE SIZE/OFF    NODE NAME
tail    2741 alex    3r   REG    8,1        3 6726723 /tmp/notes.txt
```

The columns mean:

- `COMMAND` and `PID`: the program name and its process ID.
- `USER`: the owner of the process.
- `FD`: the file descriptor. A number with `r` means open for reading, `w` for writing and `u` for both. `cwd` means the file is the current directory of the process.
- `TYPE`: `REG` is a regular file, `DIR` a directory, `IPv4` or `IPv6` a network socket.
- `NAME`: the file name or the network address.

### 2. Find which program uses a port

```bash
sudo lsof -i :8080 -P -n
```

Example output:

```text
COMMAND  PID USER   FD   TYPE DEVICE SIZE/OFF NODE NAME
node    3120 alex   21u  IPv6  41230      0t0  TCP *:8080 (LISTEN)
```

This is useful when a program fails to start with an error such as "address already in use".

### 3. Show all network connections

```bash
sudo lsof -i -P -n
```

Add `tcp` or `udp` to see only one protocol, for example `lsof -i tcp`.

### 4. Show the files opened by one user

```bash
sudo lsof -u alex
```

### 5. Show the files opened by one process

```bash
lsof -p 2741
```

You can find the process ID with `pgrep NAME` or `ps aux`.

### 6. Find what keeps a drive busy

```bash
sudo lsof +D /mnt/usb
```

If `umount` fails with `target is busy`, this shows which processes still use files on the drive. Close those programs, then try again.

### 7. Show only network connections of one user

```bash
sudo lsof -a -u alex -i
```

Without `-a`, `lsof` would show all files of `alex` and all network connections of every user.

## Tips and common mistakes

- Run `lsof` with `sudo` to see the files of all users. Without it, some processes are missing or show `Permission denied` warnings.
- `lsof` with no filters prints a very long list. Always add a filter, or pipe the output into `less` or `grep`.
- `+D` searches all subdirectories and can be slow on large directories.
- `kill $(lsof -t -i :8080)` stops the process on port 8080. Check what the process is before you stop it.

## Try it yourself

1. Run `lsof -p $$`. `$$` is the process ID of your current shell, so you see the files your shell has open.
2. Run `tail -f ~/.bashrc` in one terminal. In a second terminal, run `lsof ~/.bashrc` to find the `tail` process.
3. Run `sudo lsof -i -P -n | grep LISTEN` to list the ports open on your computer.

## Related commands

- `ss`: shows network connections and listening ports.
- `fuser`: shows the processes that use a file or port, in a shorter form.
- `ps`: lists running processes.
- `kill`: stops a process by its process ID.
