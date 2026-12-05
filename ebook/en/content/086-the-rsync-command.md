# The `rsync` command

The `rsync` command copies and syncs files and directories, on the same computer or between computers over SSH, and sends only the parts that changed.

## What it does

`rsync` compares the source and the destination and transfers only the files that are new or different. The first copy takes as long as a normal copy, but later runs are much faster because unchanged files are skipped. If a transfer stops, you can run the same command again and `rsync` continues with what is missing.

This makes `rsync` a good choice for backups, for moving a website from one server to another, and for keeping two directories the same. To copy to or from another computer, `rsync` uses SSH, so the data is encrypted and you log in the same way as with `ssh`.

`rsync` must be installed on both computers. Install it with `sudo apt install rsync` on Ubuntu and Debian, or `sudo dnf install rsync` on Fedora and RHEL.

If you want to follow along on your own DigitalOcean servers, you can sign up with this referral link:

**[Sign up for DigitalOcean](https://m.do.co/c/2a9bba940f39)**

## Syntax

```bash
rsync [OPTIONS] SOURCE... DESTINATION
```

- `SOURCE` is the file or directory to copy.
- `DESTINATION` is where the copy goes.
- A remote path has the form `[USER@]HOST:PATH`, like with `scp`.

A slash at the end of the source changes the result:

- `rsync -a project/ backup/` copies the contents of `project` into `backup`.
- `rsync -a project backup/` copies the directory itself, so you get `backup/project`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-a` | `--archive` | Copies directories and keeps permissions, times and links (and owners, when run as root). Use it in almost every case |
| `-v` | `--verbose` | Lists the files as they are copied |
| `-z` | `--compress` | Compresses the data during the transfer, which helps on slow networks |
| `-h` | `--human-readable` | Shows sizes as `K`, `M` and `G` |
| `-n` | `--dry-run` | Shows what would happen without changing anything |
| `-P` | | Shows progress and keeps partly copied files, so a stopped transfer can continue |
| `-e COMMAND` | `--rsh=COMMAND` | Sets the remote shell, for example `-e 'ssh -p 2222'` for another SSH port |
| | `--delete` | Deletes files in the destination that are not in the source |
| | `--exclude=PATTERN` | Skips files that match `PATTERN`, for example `--exclude='*.log'` |
| | `--ignore-existing` | Skips files that already exist in the destination |
| `-u` | `--update` | Skips files that are newer in the destination |
| | `--stats` | Prints a summary of the transfer at the end |

## Examples

### 1. Copy a directory on the same computer

```bash
rsync -av project/ backup/
```

Example output:

```text
sending incremental file list
created directory backup
./
index.html
notes.log
src/
src/app.js

sent 297 bytes  received 117 bytes  828.00 bytes/sec
total size is 6  speedup is 0.01
```

Run the same command again, and `rsync` lists no files, because nothing changed.

### 2. Copy files to a server

```bash
rsync -avz /var/www/html/ alex@server.example.com:/var/www/html/
```

This copies the contents of `/var/www/html` on your computer to the same directory on the server.

### 3. Copy files from a server to your computer

```bash
rsync -avz alex@server.example.com:/home/alex/backups/ ~/backups/
```

### 4. Use another SSH port

```bash
rsync -avz -e 'ssh -p 2222' /var/www/html/ alex@server.example.com:/var/www/html/
```

### 5. Test first with a dry run

```bash
rsync -avn --delete project/ backup/
```

Example output:

```text
sending incremental file list
deleting old.txt
index.html

sent 158 bytes  received 20 bytes  356.00 bytes/sec
total size is 10  speedup is 0.06 (DRY RUN)
```

`(DRY RUN)` at the end means nothing was changed. Check the list, then run the command again without `-n`.

### 6. Make an exact copy with --delete

```bash
rsync -av --delete project/ backup/
```

Files that you deleted from `project` are also deleted from `backup`. The two directories are now the same.

### 7. Skip some files

```bash
rsync -av --exclude='*.log' --exclude='node_modules/' project/ backup/
```

### 8. Copy only the missing files

```bash
rsync -avz --ignore-existing /var/www/html/ alex@server.example.com:/var/www/html/
```

This is useful as a final check after a server move, to make sure no file is missing.

## Tips and common mistakes

- Check the slash at the end of the source path. `project/` copies the contents, and `project` copies the directory itself.
- `--delete` removes files without asking. Always run the command with `-n` first, and check that the source and destination are in the right order.
- Start long transfers inside `screen` or `tmux` so they keep running if your SSH connection closes. If a transfer stops, run the same command again.
- If you see `rsync: command not found` on the remote side, install `rsync` on the server too.

## Try it yourself

1. Create a test directory with `mkdir -p ~/rsync-test/src && touch ~/rsync-test/src/a.txt ~/rsync-test/src/b.txt`.
2. Run `rsync -av ~/rsync-test/src/ ~/rsync-test/dst/`, then run it again and see that no files are copied the second time.
3. Delete `a.txt` from `src`, then run `rsync -avn --delete ~/rsync-test/src/ ~/rsync-test/dst/` and read what would be deleted.

## Going further

- `rsync -aP` shows the progress of each file and keeps partly copied files, which helps with very large files.
- `rsync -a --backup --backup-dir=old/ SOURCE DEST` keeps the old version of each changed file in a separate directory.
- [explainshell](https://explainshell.com/explain?cmd=rsync+-avz) explains each part of an `rsync` command.
- [How to Transfer Files from One Linux Server to Another Using rsync](https://devdojo.com/bobbyiliev/how-to-transfer-files-from-one-linux-server-to-another-using-rsync) is the original DevDojo tutorial for this chapter.
- [Top 15 Linux Networking tools that you should know](https://devdojo.com/serverenthusiast/top-15-linux-networking-tools-that-you-should-know) on DevDojo covers more networking tools.

## Related commands

- `scp`: copies files over SSH, without the sync features.
- `ssh`: opens a secure terminal on a remote computer.
- `cp`: copies files on the same computer.
- `tar`: packs files into one archive, often used for backups.
