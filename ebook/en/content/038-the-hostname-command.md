# The `hostname` command

The `hostname` command shows or temporarily changes the name of the computer on the network.

## What it does

Every Linux machine has a host name, such as `web01` or `alex-laptop`. You see it in your shell prompt (for example `alex@web01:~$`), in log files, and other machines on the network can use it to find yours.

Run `hostname` with no options to print the current host name. Options let you see the domain name, the full name, or the IP addresses of the machine.

You can also change the host name with `sudo hostname NEWNAME`, but this change is lost at the next reboot. To change the name permanently, use `hostnamectl` on systemd systems, or edit `/etc/hostname`.

## Syntax

```bash
hostname [OPTIONS]
hostname NEWNAME
```

- `OPTIONS` choose which name or address to show.
- `NEWNAME` sets a new host name until the next reboot. This needs `sudo`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-s` | `--short` | Shows the short name, which is the part before the first dot |
| `-f` | `--fqdn` | Shows the fully qualified domain name (FQDN), such as `web01.example.com` |
| `-d` | `--domain` | Shows only the DNS domain part, such as `example.com` |
| `-i` | `--ip-address` | Shows the IP addresses that the host name resolves to |
| `-I` | `--all-ip-addresses` | Shows all IP addresses of all network interfaces |
| `-A` | `--all-fqdns` | Shows all full domain names of the machine |
| `-F` | `--file` | Reads the new host name from a file |
| `-V` | `--version` | Shows version information |

## Examples

### 1. Show the host name

```bash
hostname
```

Example output:

```text
web01
```

### 2. Show the full domain name

```bash
hostname -f
```

Example output:

```text
web01.example.com
```

The fully qualified domain name (FQDN) is the host name plus the domain. If no domain is set, `hostname -f` prints the same as `hostname`.

### 3. Show the short name

```bash
hostname -s
```

Example output:

```text
web01
```

This is useful in scripts when the host name contains dots and you only want the first part.

### 4. Show the IP addresses of the machine

```bash
hostname -I
```

Example output:

```text
192.168.1.20 10.8.0.1
```

`-I` lists the addresses of all network interfaces, except the loopback address `127.0.0.1`. This is a fast way to find your own IP address.

### 5. Change the host name until the next reboot

```bash
sudo hostname test-server
hostname
```

Example output:

```text
test-server
```

Your shell prompt still shows the old name until you open a new terminal or log in again.

## Tips and common mistakes

- `hostname -i` (lowercase) and `hostname -I` (uppercase) are different. `-i` looks up the host name in `/etc/hosts` and DNS, so on Ubuntu it often prints `127.0.1.1`. Use `-I` to see the real addresses of your network interfaces.
- A change made with `sudo hostname NEWNAME` does not survive a reboot. Use `sudo hostnamectl set-hostname NEWNAME` to make it permanent.
- Host names can contain letters, numbers and hyphens (`-`). Do not use spaces or underscores.
- After you change the host name, update the line with the old name in `/etc/hosts`. Otherwise `sudo` may print `unable to resolve host`.

## Try it yourself

1. Run `hostname` and compare the result with your shell prompt.
2. Run `hostname -I` to find your IP addresses.
3. Run `cat /etc/hostname` to see where the permanent name is stored.

## Related commands

- `hostnamectl`: shows and permanently changes the host name on systemd systems.
- `uname`: shows system information; `uname -n` also prints the host name.
- `ip`: shows network interfaces and IP addresses in detail.
- `ping`: checks if another host can be reached by its name or address.
