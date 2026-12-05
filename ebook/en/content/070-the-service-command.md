# The `service` command

The `service` command starts, stops and checks system services using a short, distribution-neutral syntax.

## What it does

A service is a program that runs in the background, such as a web server, the SSH server or the cron scheduler. The `service` command comes from older Linux systems that used System V init scripts, which are shell scripts in `/etc/init.d/` that start and stop each service.

Today most distributions use systemd. On these systems, `service` still works: when a systemd unit exists for the service, `service` passes your request to `systemctl`. So `sudo service nginx restart` does the same as `sudo systemctl restart nginx`. Many people still use `service` out of habit, and you see it in older guides.

`service` runs the script in a clean environment, with most environment variables removed and the working directory set to `/`. This makes services behave the same way no matter who starts them.

## Syntax

```bash
service SERVICE COMMAND
service --status-all
```

- `SERVICE` is the name of the service, for example `nginx`, `ssh` or `cron`.
- `COMMAND` is the action. Every service supports `start` and `stop`. Most also support `restart` and `status`, and some support `reload`.
- `--status-all` checks every init script in `/etc/init.d/`.

Note the order: the service name comes first and the action second. With `systemctl`, the order is the other way around.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| | `--status-all` | Runs the `status` action of every init script, in alphabetical order |
| | `--full-restart` | Stops the service and then starts it again, used in place of `COMMAND` |
| `-h` | `--help` | Shows a short usage message |

## Examples

### 1. Check the status of a service

```bash
service ssh status
```

Example output:

```text
● ssh.service - OpenBSD Secure Shell server
     Loaded: loaded (/usr/lib/systemd/system/ssh.service; enabled; preset: enabled)
     Active: active (running) since Sat 2026-12-05 09:14:20 UTC; 2h 3min ago
       Docs: man:sshd(8)
             man:sshd_config(5)
   Main PID: 1032 (sshd)
```

On a systemd system, the output is the same as `systemctl status ssh`.

### 2. Start and stop a service

```bash
sudo service nginx start
sudo service nginx stop
```

On systemd systems these commands print nothing when they work. Check the result with `service nginx status`.

### 3. Restart a service

```bash
sudo service nginx restart
```

Use this after you change a configuration file, so the service reads the new settings.

### 4. Reload the configuration without stopping the service

```bash
sudo service nginx reload
```

If a service does not support `reload`, use `restart`.

### 5. List the status of all init scripts

```bash
service --status-all
```

Example output:

```text
 [ + ]  apparmor
 [ + ]  cron
 [ - ]  cryptdisks
 [ + ]  dbus
 [ ? ]  hwclock.sh
 [ + ]  nginx
 [ + ]  ssh
 [ + ]  ufw
```

- `[ + ]` means the service is running.
- `[ - ]` means it is stopped.
- `[ ? ]` means the script cannot report a status.

This list only covers services that still have a script in `/etc/init.d/`. Use `systemctl list-units --type=service` to see all systemd services.

## Tips and common mistakes

- Put the service name before the action: `service nginx restart`, not `service restart nginx`.
- `service` does not make a service start at boot. Use `sudo systemctl enable SERVICE` for that.
- Service names differ between distributions. The SSH server is `ssh` on Ubuntu and `sshd` on Fedora. The Apache web server is `apache2` on Ubuntu and `httpd` on Fedora.
- Fedora and Red Hat Enterprise Linux may not install the `service` command by default. Use `systemctl` there.
- Inside a Docker container there is usually no systemd. In that case `service` runs the old init script directly, if the package provides one.

## Try it yourself

1. Run `service --status-all` and count how many services are running.
2. Check the cron service with `service cron status` (on Fedora, `systemctl status crond`).
3. Compare the output of `service ssh status` with `systemctl status ssh`.

## Related commands

- `systemctl`: the main tool to manage services on systemd systems.
- `journalctl`: shows the logs of a service.
- `ps`: lists running processes.
