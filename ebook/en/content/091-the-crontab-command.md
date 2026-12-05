# The `crontab` command

The `crontab` command lists, edits and removes your scheduled tasks for the cron service.

## What it does

cron is a service that runs commands on a schedule, for example a backup script every night at 2:00. Each user has a list of scheduled tasks called a crontab (cron table). The `crontab` command is how you look at and change that list.

Each line in a crontab is one job. A job has five time fields that say when to run, followed by the command to run:

```text
30 2 * * * /home/alex/backup.sh
```

This line runs `/home/alex/backup.sh` every day at 2:30.

The crontab files are stored in `/var/spool/cron/crontabs/` on Ubuntu and `/var/spool/cron/` on Fedora, but you should not edit them there. Use `crontab -e`, which checks your changes and tells cron about them.

## Syntax

```bash
crontab [-u USER] -e | -l | -r
crontab [-u USER] FILE
```

- `-e`, `-l` and `-r` edit, list or remove the crontab.
- `FILE` replaces the whole crontab with the contents of that file.
- `-u USER` works on the crontab of another user. Only root can use it.

### The time fields

The five fields, from left to right:

| Field | Allowed values | Example | Meaning of the example |
|:---|:---|:---|:---|
| Minute | 0-59 | `30` | At minute 30 |
| Hour | 0-23 | `2` | At 2 AM |
| Day of month | 1-31 | `15` | On the 15th day of the month |
| Month | 1-12 or `jan`-`dec` | `6` | In June |
| Day of week | 0-7 or `sun`-`sat` (0 and 7 are Sunday) | `1` | On Monday |

Each field can also use these special characters:

- `*` means every value, for example every minute or every day.
- `,` separates a list, for example `1,15` for the 1st and the 15th.
- `-` gives a range, for example `1-5` for Monday to Friday.
- `/` gives a step, for example `*/10` in the minute field for every 10 minutes.

### Common schedules

| Schedule | When the job runs |
|:---|:---|
| `* * * * *` | Every minute |
| `*/15 * * * *` | Every 15 minutes |
| `0 * * * *` | At the start of every hour |
| `0 2 * * *` | Every day at 2:00 |
| `30 8 * * 1-5` | Monday to Friday at 8:30 |
| `0 0 * * 0` | Every Sunday at midnight |
| `0 3 1 * *` | On the 1st of every month at 3:00 |
| `@reboot` | Once, each time the system starts |

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-e` | | Opens your crontab in a text editor and installs it when you save |
| `-l` | | Prints your crontab |
| `-r` | | Removes your whole crontab without asking |
| `-i` | | With `-r`, asks for confirmation before removing |
| `-u USER` | | Works on the crontab of USER instead of your own. Needs `sudo` |

## Examples

### 1. List your crontab

```bash
crontab -l
```

Example output:

```text
# m h  dom mon dow   command
30 2 * * * /home/alex/backup.sh
*/15 * * * * /home/alex/check-disk.sh
```

If you have no jobs yet, the output is `no crontab for alex`.

### 2. Edit your crontab

```bash
crontab -e
```

The first time you run this on Ubuntu, it asks which editor to use:

```text
no crontab for alex - using an empty one

Select an editor.  To change later, run 'select-editor'.
  1. /bin/nano        <---- easiest
  2. /usr/bin/vim.basic
  3. /usr/bin/vim.tiny
  4. /bin/ed

Choose 1-4 [1]:
```

Add your job on a new line, then save and close the editor. `crontab` checks the file and prints `crontab: installing new crontab`. If a line has an error, it tells you and lets you edit the file again.

### 3. Run a script every night and keep a log

Add this line with `crontab -e`:

```text
0 2 * * * /home/alex/backup.sh >> /home/alex/backup.log 2>&1
```

The job runs every day at 2:00. `>>` adds the output of the script to `backup.log`, and `2>&1` sends error messages to the same file. Without this, cron tries to send the output by email, and you never see it if no mail system is set up.

### 4. Run a command every 10 minutes on weekdays

```text
*/10 * * * 1-5 /usr/bin/curl -s https://example.com/health > /dev/null
```

This line runs every 10 minutes, Monday to Friday, all day.

### 5. Install a crontab from a file

```bash
crontab mycron.txt
crontab -l
```

This replaces your whole crontab with the lines in `mycron.txt`. It is useful to copy the same jobs to another server. Make a backup first with `crontab -l > crontab-backup.txt`.

### 6. Look at another user's crontab

```bash
sudo crontab -u www-data -l
```

Web applications often run as the user `www-data`. Use `sudo crontab -u www-data -e` to edit that user's jobs.

### 7. Remove your crontab safely

```bash
crontab -i -r
```

Example output:

```text
crontab: really delete alex's crontab? (y/n)
```

## Tips and common mistakes

- `crontab -r` deletes all your jobs without asking, and the `r` key is next to `e` on the keyboard. Keep a backup with `crontab -l > crontab-backup.txt`, or use `-i`.
- cron runs jobs with a very short `PATH`. Use full paths for commands and files, for example `/usr/bin/python3` and `/home/alex/script.py`. Run `which COMMAND` to find the full path.
- The `%` character has a special meaning in a crontab line. Write `\%` instead, for example `date +\%F`.
- Make your script executable with `chmod +x script.sh`, and test it by hand before you add it to cron.
- Jobs run in the time zone of the system. Check it with `timedatectl` or `date`.
- To see if a job ran, check the logs: `grep CRON /var/log/syslog` on Ubuntu, or `journalctl -u crond` on Fedora.
- The cron service is called `cron` on Ubuntu and Debian, and `crond` on Fedora.

## Try it yourself

1. Run `crontab -l` to see if you already have jobs.
2. Add the job `* * * * * date >> /tmp/cron-test.txt` with `crontab -e`. Wait two minutes and run `cat /tmp/cron-test.txt`.
3. Remove the test line with `crontab -e` again.

## Going further

- Besides `@reboot`, cron understands `@hourly`, `@daily`, `@weekly`, `@monthly` and `@yearly` in place of the five fields.
- The system-wide file `/etc/crontab` and the files in `/etc/cron.d/` have an extra field for the user name, between the time fields and the command.
- Scripts in `/etc/cron.daily/`, `/etc/cron.weekly/` and `/etc/cron.monthly/` run once per day, week or month.
- Set the `EDITOR` variable to choose the editor for `crontab -e`, for example `EDITOR=nano crontab -e`.
- systemd timers can replace cron jobs. Run `systemctl list-timers` to see them.

## Related commands

- `at`: runs a command once at a later time.
- `systemctl`: manages the cron service and systemd timers.
- `journalctl`: shows the logs of cron jobs.
- `date`: shows the current date and time of the system.
