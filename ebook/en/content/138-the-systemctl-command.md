# The `systemctl` command

The `systemctl` command starts, stops and checks services on Linux systems that use systemd.

## What it does

Most modern Linux distributions, including Ubuntu, Debian, Fedora and Red Hat Enterprise Linux, use systemd to start the system and manage background programs. A background program, such as a web server or the SSH server, is called a service. systemd calls every object it manages a unit, and a service is one type of unit. Service units have names that end in `.service`, for example `nginx.service`. You can usually leave out the `.service` part.

You use `systemctl` to start and stop services, to make them start at boot, and to see if they are running. It can also reboot or power off the machine.

When you run `systemctl` with no command, it lists the units that systemd has loaded, the same as `systemctl list-units`. Commands that change the system, such as `start`, `stop`, `enable` and `reboot`, need root rights, so run them with `sudo`.

## Syntax

```bash
systemctl [OPTIONS] COMMAND [UNIT...]
```

- `OPTIONS` change the output, for example `--no-pager` or `--type=service`.
- `COMMAND` is what you want to do, such as `status`, `start` or `enable`.
- `UNIT` is the name of one or more units, for example `nginx` or `ssh.service`.

The most used commands are:

- `status`: shows if a service is running, plus its most recent log lines.
- `start` and `stop`: start or stop a service now.
- `restart`: stops a service and starts it again.
- `reload`: tells a service to read its configuration again without stopping it. Not every service supports this.
- `enable` and `disable`: turn on or off the automatic start at boot.
- `is-active` and `is-enabled`: print a one-word answer, useful in scripts.
- `list-units`, `list-unit-files`: list units.
- `daemon-reload`: makes systemd read unit files again after you change them.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-t` | `--type=TYPE` | Lists only units of one type, for example `service` or `timer` |
| `-a` | `--all` | Shows all loaded units, including inactive ones |
| | `--failed` | Shows only units that failed |
| | `--state=STATE` | Shows only units in a state, for example `running` or `inactive` |
| | `--now` | With `enable` or `disable`, also starts or stops the unit right away |
| `-l` | `--full` | Does not shorten long unit names in the output |
| | `--no-pager` | Prints everything to the terminal instead of opening a pager |
| `-q` | `--quiet` | Prints less output |
| `-n` | `--lines=NUMBER` | With `status`, sets how many log lines to show |
| | `--user` | Manages your own user services instead of system services |

## Examples

### 1. Check the status of a service

```bash
systemctl status nginx
```

Example output:

```text
● nginx.service - A high performance web server and a reverse proxy server
     Loaded: loaded (/usr/lib/systemd/system/nginx.service; enabled; preset: enabled)
     Active: active (running) since Sat 2026-12-05 09:14:22 UTC; 1h 18min ago
       Docs: man:nginx(8)
   Main PID: 851 (nginx)
      Tasks: 3 (limit: 4558)
     Memory: 4.6M (peak: 5.1M)
        CPU: 41ms
     CGroup: /system.slice/nginx.service
             ├─851 "nginx: master process /usr/sbin/nginx -g daemon on; master_process on;"
             ├─852 "nginx: worker process"
             └─853 "nginx: worker process"

Dec 05 09:14:22 web01 systemd[1]: Starting nginx.service - A high performance web server and a reverse proxy server...
Dec 05 09:14:22 web01 systemd[1]: Started nginx.service - A high performance web server and a reverse proxy server.
```

The `Loaded` line shows the unit file and if the service starts at boot (`enabled`). The `Active` line shows the current state:

- `active (running)`: the service is running.
- `active (exited)`: the service ran once and finished without errors.
- `inactive (dead)`: the service is not running.
- `failed`: the service stopped with an error. Read the log lines at the bottom to find out why.

Press `q` to leave the pager if the output does not fit on the screen.

### 2. Start, stop and restart a service

```bash
sudo systemctl start nginx
sudo systemctl stop nginx
sudo systemctl restart nginx
```

These commands print nothing when they work. Run `systemctl status nginx` afterwards to check the result.

### 3. Reload the configuration after a change

```bash
sudo systemctl reload nginx
```

A reload keeps the service running and current connections open. Use `restart` instead if the service does not support `reload`.

### 4. Start a service at boot

```bash
sudo systemctl enable --now nginx
```

Example output:

```text
Created symlink /etc/systemd/system/multi-user.target.wants/nginx.service → /usr/lib/systemd/system/nginx.service.
```

`enable` makes the service start at every boot. `--now` also starts it right away. To undo both, run `sudo systemctl disable --now nginx`.

### 5. Ask a quick yes or no question

```bash
systemctl is-active nginx
systemctl is-enabled nginx
```

Example output:

```text
active
enabled
```

These commands also set the exit status (`0` for yes), so you can use them in shell scripts.

### 6. List running services

```bash
systemctl list-units --type=service --state=running
```

Example output:

```text
  UNIT                     LOAD   ACTIVE SUB     DESCRIPTION
  cron.service             loaded active running Regular background program processing daemon
  dbus.service             loaded active running D-Bus System Message Bus
  nginx.service            loaded active running A high performance web server and a reverse proxy server
  ssh.service              loaded active running OpenBSD Secure Shell server
  systemd-journald.service loaded active running Journal Service

5 loaded units listed.
```

### 7. Find services that failed

```bash
systemctl --failed
```

Example output:

```text
  UNIT          LOAD   ACTIVE SUB    DESCRIPTION
● mysql.service loaded failed failed MySQL Community Server

1 loaded units listed.
```

Then run `systemctl status mysql` or `journalctl -u mysql` to see the error messages.

### 8. Reload systemd after you edit a unit file

```bash
sudo systemctl daemon-reload
sudo systemctl restart myapp
```

systemd reads unit files only at certain times. After you create or change a file in `/etc/systemd/system/`, run `daemon-reload` so systemd sees the change.

## Tips and common mistakes

- `start` runs a service now, but it does not start again after a reboot. `enable` sets up the start at boot, but does not start it now. Use `enable --now` to do both.
- Service names differ between distributions. For example, the SSH server is `ssh` on Ubuntu and Debian, and `sshd` on Fedora and Red Hat Enterprise Linux. The Apache web server is `apache2` on Ubuntu and `httpd` on Fedora.
- If a command fails with `Unit nginx.service not found`, check the name with `systemctl list-unit-files | grep nginx`.
- Your own unit files and changes go in `/etc/systemd/system/`. Files from packages are in `/usr/lib/systemd/system/`. Do not edit those, because a package update can replace them.
- `systemctl` does not work inside most Docker containers, because systemd does not run there.

## Try it yourself

1. Run `systemctl status cron` (or `systemctl status crond` on Fedora) and find the line that says if it is enabled.
2. List all services that are installed with `systemctl list-unit-files --type=service`.
3. Run `systemctl --failed` to check if any service on your system has failed.

## Going further

- `sudo systemctl mask SERVICE` stops a service from being started at all, even by other services. `unmask` undoes it.
- `systemctl cat nginx` shows the unit file and any changes made to it.
- `sudo systemctl edit nginx` creates an override file, so you can change settings without editing the original unit file.
- `systemctl list-timers` shows systemd timers, which can replace cron jobs.
- `systemctl reboot` and `systemctl poweroff` restart or turn off the machine.

## Related commands

- `journalctl`: shows the logs that systemd collects, including service logs.
- `service`: an older command to start and stop services. On systemd systems it calls `systemctl`.
- `hostnamectl`: shows and changes the host name, another systemd tool.
- `shutdown` and `reboot`: turn off or restart the machine.
- `ps`: lists running processes.
