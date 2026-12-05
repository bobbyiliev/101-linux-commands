# The `scp` command

The `scp` command copies files and directories between computers over a secure SSH connection.

## What it does

`scp` means secure copy. It works like `cp`, but the source or the destination (or both) can be on another computer. It uses SSH for the transfer, so the files and your password are encrypted on the way. You log in the same way as with `ssh`, with a password or an SSH key.

A colon (`:`) tells `scp` that a path is on a remote computer. For example, `alex@server.example.com:/home/alex/notes.txt` is the file `/home/alex/notes.txt` on `server.example.com`. A path without a colon is on your own computer.

You can copy from your computer to a server, from a server to your computer, or between two servers. To copy files, you need read permission on the source and write permission on the destination. `scp` overwrites files with the same name at the destination without asking.

## Syntax

```bash
scp [OPTIONS] SOURCE... DESTINATION
```

- `SOURCE` is the file or directory to copy. You can give more than one.
- `DESTINATION` is where the copy goes.
- A remote path has the form `[USER@]HOST:PATH`. If you leave out `PATH`, `scp` uses the home directory of the remote user.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-r` | | Copies directories and everything inside them |
| `-P PORT` | | Connects to `PORT` instead of port 22. Note the capital `P` |
| `-p` | | Keeps the modification times and permissions of the original files |
| `-i FILE` | | Uses the private key in `FILE` to log in |
| `-C` | | Compresses the data, which can help on slow connections |
| `-q` | | Hides the progress bar and other messages |
| `-l LIMIT` | | Limits the speed, in Kbit/s |
| `-J HOST` | | Connects through a jump host (a server in the middle) |
| `-3` | | Copies between two remote hosts through your computer |
| `-v` | | Shows debug messages, for troubleshooting |

## Examples

### 1. Copy a file to a server

```bash
scp backup.tar.gz alex@server.example.com:/home/alex/
```

Example output:

```text
backup.tar.gz                                 100%   48MB  11.2MB/s   00:04
```

The progress line shows the file name, how much is done, the size, the speed and the time.

### 2. Copy a file from a server to your computer

```bash
scp alex@server.example.com:/var/log/nginx/access.log .
```

The dot (`.`) means the current directory on your computer.

### 3. Copy a whole directory

```bash
scp -r ~/projects/website alex@server.example.com:/var/www/
```

Without `-r`, `scp` refuses to copy a directory.

### 4. Use another SSH port

```bash
scp -P 2222 notes.txt alex@server.example.com:~/
```

### 5. Copy several files at once

```bash
scp report.pdf notes.txt alex@server.example.com:~/documents/
```

When you copy more than one file, the destination must be a directory.

### 6. Copy between two servers

```bash
scp -3 alex@server1.example.com:/home/alex/data.csv alex@server2.example.com:/home/alex/
```

With `-3`, the data goes through your computer, so the two servers do not need to reach each other.

### 7. Copy through a jump host

```bash
scp -J alex@bastion.example.com notes.txt alex@10.0.0.5:~/
```

`scp` first connects to `bastion.example.com` and from there to `10.0.0.5`.

## Tips and common mistakes

- Do not forget the colon. `scp notes.txt server.example.com` creates a local file called `server.example.com`. Write `server.example.com:` to copy to the server.
- `scp` uses a capital `-P` for the port. `ssh` uses a small `-p`. In `scp`, `-p` keeps file times instead.
- For large transfers, or when you copy the same files again and again, use `rsync`. It can resume and sends only what changed.
- Start long transfers inside `screen` or `tmux` so they keep running if your terminal closes.

## Try it yourself

1. If the SSH server runs on your own computer, run `scp notes.txt localhost:/tmp/` and check the result with `ls -l /tmp/notes.txt`.
2. Copy a directory to `/tmp` on `localhost` with `scp -r`.
3. Copy a file back from `localhost:/tmp/notes.txt` to your current directory with a new name, such as `notes-copy.txt`.

## Going further

- Since OpenSSH 9.0, `scp` uses the SFTP protocol for the transfer. If an old server does not support it, add `-O` to use the old SCP protocol.
- Settings in `~/.ssh/config` also work for `scp`. If you have a `Host web` entry, `scp notes.txt web:` is enough.

## Related commands

- `ssh`: opens a secure terminal on a remote computer.
- `rsync`: copies and syncs files, sending only the changes.
- `sftp`: transfers files over SSH with an interactive prompt.
- `cp`: copies files on the same computer.
