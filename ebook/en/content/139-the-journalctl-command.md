# The `journalctl` command

The `journalctl` command shows the system logs that systemd collects in its journal.

## What it does

On systems that use systemd, a service called `systemd-journald` collects log messages from the kernel, from services and from other programs. It stores them in one place, called the journal. `journalctl` reads the journal and shows the messages.

With no options, `journalctl` shows all messages, oldest first, in a pager (press `q` to quit, and the arrow keys or `Space` to move). Most of the time you add a filter, for example to see the logs of one service, the logs since the last boot, or only errors.

Normal users see only their own messages. To see all system logs, use `sudo`, or be a member of the `adm` or `systemd-journal` group. On Ubuntu, the first user created during installation is in the `adm` group.

## Syntax

```bash
journalctl [OPTIONS] [MATCHES...]
```

- `OPTIONS` filter and format the messages.
- `MATCHES` are optional filters in the form `FIELD=VALUE`, for example `_PID=1234`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-u` | `--unit=UNIT` | Shows messages from one service, for example `-u nginx` |
| `-f` | `--follow` | Shows new messages as they arrive, like `tail -f` |
| `-n` | `--lines=NUMBER` | Shows only the last NUMBER messages |
| `-r` | `--reverse` | Shows the newest messages first |
| `-b` | `--boot[=ID]` | Shows messages from the current boot, or from an earlier boot such as `-b -1` |
| `-k` | `--dmesg` | Shows only kernel messages from the current boot |
| `-p` | `--priority=LEVEL` | Shows messages with this priority or a more serious one, for example `-p err` |
| `-S` | `--since=TIME` | Shows messages from this time on |
| `-U` | `--until=TIME` | Shows messages up to this time |
| `-g` | `--grep=PATTERN` | Shows messages whose text matches the pattern |
| `-o` | `--output=FORMAT` | Changes the output format, for example `short-iso`, `json-pretty` or `cat` |
| `-x` | `--catalog` | Adds explanations to some messages |

## Examples

### 1. Show the logs of one service

```bash
sudo journalctl -u ssh
```

Example output:

```text
Dec 05 10:02:41 web01 sshd[2231]: Accepted publickey for alex from 203.0.113.25 port 51234 ssh2: ED25519 SHA256:k3Q1oV9xYbL2...
Dec 05 10:02:41 web01 sshd[2231]: pam_unix(sshd:session): session opened for user alex(uid=1000) by (uid=0)
Dec 05 10:15:07 web01 sshd[2410]: Invalid user admin from 198.51.100.7 port 40022
```

Each line shows the date and time, the host name, the program with its process ID in brackets, and the message. The service is called `ssh` on Ubuntu and `sshd` on Fedora.

### 2. Show only the most recent messages

```bash
sudo journalctl -u nginx -n 20
```

This shows the last 20 messages from `nginx`. Use `-r` instead if you want to scroll from the newest message back in time.

### 3. Follow the log as it grows

```bash
sudo journalctl -u nginx -f
```

The command keeps running and prints each new message. This is useful while you restart a service or test a change. Press `Ctrl+C` to stop.

### 4. Show messages from a time period

```bash
sudo journalctl --since "1 hour ago"
sudo journalctl --since "2026-12-05 08:00" --until "2026-12-05 09:00"
sudo journalctl --since yesterday --until today
```

`--since` and `--until` accept a full date and time, words like `yesterday`, `today` and `now`, and relative times like `"30 min ago"`. Put values with spaces in quotes.

### 5. Show only errors

```bash
sudo journalctl -p err -b
```

This shows messages with the priority `err` or more serious, from the current boot. The priority levels from most to least serious are:

| Number | Name | Meaning |
|:---|:---|:---|
| 0 | `emerg` | The system is not usable |
| 1 | `alert` | Action is needed right away |
| 2 | `crit` | Critical problem |
| 3 | `err` | Error |
| 4 | `warning` | Warning |
| 5 | `notice` | Normal, but important |
| 6 | `info` | Information |
| 7 | `debug` | Debug messages |

### 6. Look at a previous boot

```bash
sudo journalctl --list-boots
sudo journalctl -b -1
```

Example output of `--list-boots`:

```text
IDX BOOT ID                          FIRST ENTRY                 LAST ENTRY
 -2 4c1d8e0f3b2a4b7e9f6a1c2d3e4f5a6b Mon 2026-11-30 08:01:12 UTC Thu 2026-12-03 18:44:09 UTC
 -1 9a8b7c6d5e4f40312a1b2c3d4e5f6a7b Thu 2026-12-03 18:45:30 UTC Sat 2026-12-05 09:12:51 UTC
  0 2f3e4d5c6b7a48190a1b2c3d4e5f6a7b Sat 2026-12-05 09:13:40 UTC Sat 2026-12-05 11:20:04 UTC
```

`-b -1` shows the boot before the current one. This helps when you need to know why the machine crashed or restarted.

### 7. Search the log text

```bash
sudo journalctl -u ssh -g "Failed password"
```

`-g` shows only messages that match the pattern. It is not case sensitive when the pattern is all lowercase.

### 8. Check and limit the disk space the journal uses

```bash
journalctl --disk-usage
sudo journalctl --vacuum-time=2weeks
```

Example output:

```text
Archived and active journals take up 184.0M in the file system.
Vacuuming done, freed 96.0M of archived journals from /var/log/journal/3f6c2a9b8d1e4f7a9c0b1d2e3f4a5b6c.
```

`--vacuum-time` deletes archived journal files older than the given time. `--vacuum-size=500M` deletes old files until the journal is smaller than 500 MB.

## Tips and common mistakes

- If you see no messages, or a note that you can only see your own messages, run the command again with `sudo`.
- Add `--no-pager` when you want to pipe the output into another command, such as `grep` or `wc -l`.
- On most distributions, including Ubuntu and Fedora, the journal is saved in `/var/log/journal/` and kept after a reboot. If that directory does not exist, the journal lives in `/run/log/journal/` and is lost at every reboot, so `-b -1` shows nothing.
- Time values use the local time zone of the machine. Add `--utc` to show times in UTC.
- `systemctl status SERVICE` also shows the last few log lines of a service. Use `journalctl -u SERVICE` when you need more.

## Try it yourself

1. Run `sudo journalctl -b -n 30` to see the last 30 messages since the system started.
2. Run `sudo journalctl -u cron --since today` (use `crond` on Fedora) to see what cron did today.
3. Open a second terminal and run `sudo journalctl -f`. In the first terminal, run `logger "hello from alex"`, and watch the message appear.

## Going further

- `journalctl -o json-pretty -n 1` shows all fields of a message. You can filter on any field, for example `journalctl _UID=1000` or `journalctl _PID=1234`.
- `journalctl -t sshd` filters by the syslog identifier (the program name in each line).
- The size limits of the journal are set in `/etc/systemd/journald.conf`, for example `SystemMaxUse=500M`.
- `journalctl --user` shows the logs of your own user services.

## Related commands

- `systemctl`: starts and stops services and shows a short status with recent logs.
- `dmesg`: shows the kernel messages, which `journalctl -k` also shows.
- `logger`: writes a message to the system log.
- `tail`: follows plain log files, such as `/var/log/syslog` on Ubuntu.
- `grep`: searches text, for example the output of `journalctl --no-pager`.
