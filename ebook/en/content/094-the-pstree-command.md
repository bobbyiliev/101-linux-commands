# The `pstree` command

The `pstree` command shows the running processes as a tree, so you can see which process started which.

## What it does

Every process on Linux is started by another process, its parent. The first process, usually `systemd` (PID 1), is the root of the tree. `pstree` draws this family tree in your terminal.

`ps` shows a flat list, while `pstree` shows the parent and child links. This is useful when you want to know which service started a program, or what runs inside your SSH session.

By default, `pstree` starts at PID 1 and shows the whole tree. It merges identical branches into one line. For example, `4*[agetty]` means four `agetty` processes with the same parent. Names in curly brackets, such as `{gmain}`, are threads.

`pstree` is part of the `psmisc` package. It is installed on most desktop and server systems. If it is missing, install it with `sudo apt install psmisc` on Ubuntu and Debian, or `sudo dnf install psmisc` on Fedora and Red Hat.

## Syntax

```bash
pstree [OPTIONS] [PID | USER]
```

- `OPTIONS` change what is shown, for example PIDs or command arguments.
- `PID` starts the tree at this process instead of PID 1.
- `USER` shows only the trees that start at processes of this user.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-p` | `--show-pids` | Shows the PID after each process name |
| `-a` | `--arguments` | Shows the command line arguments of each process |
| `-s` | `--show-parents` | Shows the parents of the selected process |
| `-u` | `--uid-changes` | Shows the user name when a child runs as a different user than its parent |
| `-n` | `--numeric-sort` | Sorts processes by PID instead of by name |
| `-c` | `--compact-not` | Shows identical branches one by one instead of merging them |
| `-T` | `--hide-threads` | Hides threads and shows only processes |
| `-h` | `--highlight-all` | Highlights the current process and its parents |
| `-A` | `--ascii` | Draws the tree with plain ASCII characters |
| `-l` | `--long` | Does not cut long lines |

## Examples

### 1. Show the whole process tree

```bash
pstree
```

Example output:

```text
systemd─┬─ModemManager───2*[{ModemManager}]
        ├─cron
        ├─dbus-daemon
        ├─4*[agetty]
        ├─nginx───2*[nginx]
        ├─sshd───sshd───sshd───bash───pstree
        ├─systemd-journal
        └─systemd-logind
```

You can see that `pstree` runs inside `bash`, which runs inside an SSH session started by `sshd`.

### 2. Show the PIDs

```bash
pstree -p
```

Example output:

```text
systemd(1)─┬─cron(645)
           ├─nginx(1021)─┬─nginx(1022)
           │             └─nginx(1023)
           ├─sshd(812)───sshd(4580)───sshd(4586)───bash(4587)───pstree(4790)
           └─systemd-journal(312)
```

With `-p`, identical branches are no longer merged, because each process has a different PID.

### 3. Start the tree at one process

```bash
pstree -p 1021
```

Example output:

```text
nginx(1021)─┬─nginx(1022)
            └─nginx(1023)
```

### 4. Show the parents of a process

Use `-s` to see the path from PID 1 down to the process.

```bash
pstree -s -p 4587
```

Example output:

```text
systemd(1)───sshd(812)───sshd(4580)───sshd(4586)───bash(4587)───pstree(4795)
```

### 5. Show the command line arguments

```bash
pstree -a -p 4587
```

Example output:

```text
bash,4587
  └─pstree,4801 -a -p 4587
```

With `-a`, each process is on its own line and is followed by its arguments.

### 6. Show the processes of one user

```bash
pstree alex
```

Example output:

```text
sshd───bash───pstree

systemd─┬─(sd-pam)
        └─dbus-daemon
```

### 7. Read a long tree page by page

```bash
pstree -p | less
```

Press the space bar to go to the next page and `q` to quit.

## Tips and common mistakes

- If the lines look strange (for example `qqq` or `mqq`), your terminal does not support the line drawing characters. Use `pstree -A` to draw the tree with ASCII characters.
- `pstree` does not take a process name. To start the tree at a program, find its PID first, for example `pstree -p $(pidof -s nginx)`.
- Long lines are cut at the edge of the terminal. Add `-l` to see them in full.

## Try it yourself

1. Run `pstree` and find `systemd` at the top of the tree.
2. Run `pstree -s -p $$`. The `$$` is the PID of your current shell, so you see the path from PID 1 to your shell.
3. Start `sleep 60 &` and run `pstree -p $$` to see `sleep` as a child of your shell.

## Going further

- `pstree -u` shows when a process changes user, for example `sshd───sshd(alex)`. This helps you see where a program switches from `root` to a normal user.
- `pstree -g` shows the process group ID of each process.
- On systems with SELinux, `pstree -Z` shows the security context of each process.

## Related commands

- `ps`: lists processes. `ps -ef --forest` also shows a tree.
- `top` and `htop`: show processes in real time. In `htop`, press `F5` to see a tree.
- `pidof`: shows the PID of a running program.
- `kill`: sends a signal to a process.
