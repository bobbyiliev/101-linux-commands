# The `reboot` command

The `reboot` command restarts the computer right away.

## What it does

`reboot` stops all programs in a safe order, writes pending data to the disks, and starts the machine again. You often need a reboot after you install a new kernel or other important system updates.

`reboot` acts at once and does not ask for confirmation. Everyone who is logged in loses their session, and you lose your SSH connection if you work on a remote server. To restart at a later time, or to warn users first, use `shutdown -r` instead.

Only the root user can restart the system, so run it with [sudo](https://github.com/bobbyiliev/101-linux-commands/blob/main/ebook/en/content/051-the-sudo-command.md). On systemd systems, `reboot` is a short way to call `systemctl reboot`.

## Syntax

```bash
reboot [OPTIONS]
```

- `OPTIONS` change what happens. With no options, the machine restarts.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-p` | `--poweroff` | Powers off the machine instead of restarting it |
| | `--halt` | Stops the system but does not power off the hardware |
| `-f` | `--force` | Restarts at once without stopping services in order. Use only in an emergency |
| `-w` | `--wtmp-only` | Only writes a reboot record to the login history, and does not restart |
| `-d` | `--no-wtmp` | Restarts without writing a record to the login history |
| | `--no-wall` | Does not send a message to logged-in users |

## Examples

### 1. Restart the system

```bash
sudo reboot
```

Your terminal closes. If you are connected with SSH, wait a minute or two and then connect again.

### 2. Restart with the shutdown command

```bash
sudo shutdown -r now
```

This has the same effect as `sudo reboot`.

### 3. Schedule a restart for later

```bash
sudo shutdown -r +15 "Restarting in 15 minutes to install updates"
```

Example output:

```text
Reboot scheduled for Sat 2026-12-05 11:05:00 UTC, use 'shutdown -c' to cancel.
```

`reboot` itself cannot wait, so use `shutdown -r` with a time. Cancel it with `sudo shutdown -c`.

### 4. Check if Ubuntu needs a restart after updates

```bash
cat /var/run/reboot-required
```

Example output:

```text
*** System restart required ***
```

On Ubuntu and Debian, this file exists when an installed update needs a restart. If the file does not exist, `cat` prints an error and no restart is needed. On Fedora, run `dnf needs-restarting` instead.

### 5. See when the system was restarted

```bash
last reboot
```

Example output:

```text
reboot   system boot  6.8.0-49-generic Sat Dec  5 09:13   still running
reboot   system boot  6.8.0-49-generic Mon Nov 30 08:01 - 18:44 (3+10:43)
reboot   system boot  6.8.0-48-generic Fri Nov 20 07:58 - 08:00 (10+00:02)

wtmp begins Sun Nov  1 07:57:46 2026
```

Each line shows one boot, the kernel version, and how long the system ran.

## Tips and common mistakes

- Save your work and tell other users before you reboot a shared machine.
- On a remote server, make sure the services you need (such as SSH) are enabled to start at boot. Check with `systemctl is-enabled ssh` (or `sshd` on Fedora).
- `reboot -f` skips the normal clean stop of services. Use it only when a normal reboot hangs.
- `uptime` shows how long the system has been running since the last reboot.

## Try it yourself

1. Run `uptime` to see how long your system has been running.
2. Run `last reboot` to see your recent restarts.
3. On Ubuntu, check if `/var/run/reboot-required` exists with `ls /var/run/reboot-required`.

## Going further

- `systemctl reboot` does the same as `reboot`.
- `journalctl --list-boots` lists past boots from the system journal, and `journalctl -b -1` shows the logs from the boot before the current one. This helps you find out why a machine restarted.

## Related commands

- `shutdown`: powers off or restarts the system, now or at a set time.
- `poweroff` and `halt`: power off or stop the system right away.
- `systemctl`: manages services and can reboot the system.
- `last`: shows the login and reboot history.
- `uptime`: shows how long the system has been running.
