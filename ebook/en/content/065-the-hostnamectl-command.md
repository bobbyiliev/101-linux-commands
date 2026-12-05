# The `hostnamectl` command

The `hostnamectl` command shows system information and permanently changes the host name on Linux systems that use systemd.

## What it does

The host name is the name of the computer on the network, for example `web01`. With the older `hostname` command, a new name only lasts until the next reboot. `hostnamectl` changes the name and saves it in `/etc/hostname` in one step, so the change is permanent.

Run `hostnamectl` with no command to see the host name together with other facts about the system: the operating system, the kernel version, the CPU architecture and whether it runs in a virtual machine.

systemd knows three kinds of host names:

- **Static**: the normal host name, stored in `/etc/hostname` and used at boot.
- **Transient**: the name the kernel uses right now. It is usually the same as the static name, but the network (for example DHCP) can change it if no static name is set.
- **Pretty**: an optional free-form name for people to read, such as `Alex's Laptop`. It can contain spaces and capital letters.

## Syntax

```bash
hostnamectl [OPTIONS] [COMMAND]
```

- `OPTIONS` choose which kind of host name to change, or the output format.
- `COMMAND` is what to do. The most used commands are:
  - `status`: shows the current settings. This is the default.
  - `set-hostname NAME`: sets a new host name. Newer versions also accept `hostname NAME`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| | `--static` | Changes or shows only the static host name |
| | `--transient` | Changes or shows only the transient host name |
| | `--pretty` | Changes or shows only the pretty host name |
| | `--json=FORMAT` | Shows the status as JSON, with `pretty` or `short` as FORMAT |
| `-H` | `--host=HOST` | Runs the command on a remote machine over SSH |
| `-h` | `--help` | Shows the list of commands and options |

## Examples

### 1. Show the host name and system information

```bash
hostnamectl
```

Example output:

```text
 Static hostname: web01
       Icon name: computer-vm
      Machine ID: 3f6c2a9b8d1e4f7a9c0b1d2e3f4a5b6c
         Boot ID: 8e7d6c5b4a39481706f5e4d3c2b1a098
  Virtualization: kvm
Operating System: Ubuntu 24.04.1 LTS
          Kernel: Linux 6.8.0-49-generic
    Architecture: x86-64
```

`hostnamectl status` prints the same. This is a quick way to see which distribution and kernel a server runs.

### 2. Change the host name permanently

```bash
sudo hostnamectl set-hostname web02
hostnamectl
```

Example output:

```text
 Static hostname: web02
       Icon name: computer-vm
...
```

The new name is saved in `/etc/hostname` and stays after a reboot. Open a new terminal to see it in your shell prompt.

### 3. Set a pretty host name

```bash
sudo hostnamectl set-hostname "Web Server 2" --pretty
hostnamectl
```

Example output:

```text
 Static hostname: web02
 Pretty hostname: Web Server 2
       Icon name: computer-vm
...
```

The pretty name only changes what people see, for example in desktop settings. The static name stays the same.

### 4. Show only one kind of host name

```bash
hostnamectl --static
```

Example output:

```text
web02
```

This prints only the name, which is useful in scripts.

### 5. Show the status as JSON

```bash
hostnamectl --json=pretty
```

Example output (shortened):

```text
{
	"Hostname" : "web02",
	"StaticHostname" : "web02",
	"PrettyHostname" : null,
	"IconName" : "computer-vm",
	"KernelName" : "Linux",
	"OperatingSystemPrettyName" : "Ubuntu 24.04.1 LTS",
	...
}
```

Use this format when another program or script needs to read the output.

## Tips and common mistakes

- Use `sudo` to change the host name. Without it, you may be asked for a password or see an `Access denied` error.
- A static host name can contain letters, numbers and hyphens (`-`), up to 64 characters. Do not use spaces or underscores.
- After you change the name, update the old name in `/etc/hosts`. On Ubuntu, there is a line like `127.0.1.1 web01`. If you forget it, `sudo` prints `unable to resolve host web02`.
- On some cloud servers, a tool called cloud-init sets the host name at every boot. If your change is lost after a reboot, look for `preserve_hostname` in `/etc/cloud/cloud.cfg`.
- `hostnamectl` needs systemd, so it does not work inside most Docker containers.

## Try it yourself

1. Run `hostnamectl` and find your operating system and kernel version.
2. Compare the output of `hostnamectl --static` with `cat /etc/hostname`.
3. Set a pretty name with `sudo hostnamectl set-hostname "My Test Machine" --pretty`, check it with `hostnamectl`, then remove it with `sudo hostnamectl set-hostname "" --pretty`.

## Related commands

- `hostname`: shows the host name, or changes it until the next reboot.
- `uname`: shows the kernel name and version.
- `timedatectl`: shows and changes the time zone and clock, another systemd tool.
- `systemctl`: manages systemd services.
