# The `lsb_release` command

The `lsb_release` command shows the name, version and code name of the Linux distribution you are using.

## What it does

A Linux distribution is a complete operating system built around the Linux kernel, such as Ubuntu, Debian or Fedora. Each distribution has its own release numbers and often a code name, such as `noble` for Ubuntu 24.04.

You need this information when you follow installation instructions, add a software repository, or ask for help online. `lsb_release` prints it in the same format on every distribution. LSB means Linux Standard Base, an old standard that the command comes from.

With no options, `lsb_release` prints nothing, or only a line about LSB modules on older versions. Use `-a` to see all information.

`lsb_release` is installed on Ubuntu and most Debian systems. On Debian minimal installs, add it with `sudo apt install lsb-release`. On Fedora, it is often not installed. Add it with `sudo dnf install lsb_release`. On RHEL, the package name changes between releases. The file `/etc/os-release` gives the same information on all modern distributions.

## Syntax

```bash
lsb_release [OPTIONS]
```

- `OPTIONS` choose which fields to print. You can combine them, for example `lsb_release -rc`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-a` | `--all` | Shows all fields |
| `-i` | `--id` | Shows the distributor ID, such as `Ubuntu` |
| `-d` | `--description` | Shows the full name and version |
| `-r` | `--release` | Shows the release number, such as `24.04` |
| `-c` | `--codename` | Shows the code name, such as `noble` |
| `-s` | `--short` | Shows only the values, without the field names |
| `-h` | `--help` | Shows the help message |

## Examples

### 1. Show all information

```bash
lsb_release -a
```

Example output:

```text
Distributor ID:	Ubuntu
Description:	Ubuntu 24.04.5 LTS
Release:	24.04
Codename:	noble
```

`LTS` means Long Term Support. These releases get updates for at least five years.

### 2. Show only the description

```bash
lsb_release -d
```

Example output:

```text
Description:	Ubuntu 24.04.5 LTS
```

### 3. Show only the values

```bash
lsb_release -a -s
```

Example output:

```text
Ubuntu
Ubuntu 24.04.5 LTS
24.04
noble
```

The `-s` option removes the field names. This is useful in scripts.

### 4. Get the code name for a repository line

```bash
lsb_release -cs
```

Example output:

```text
noble
```

Many installation guides use `$(lsb_release -cs)` inside a repository address. The shell replaces it with the code name of your release, so the same instructions work on different Ubuntu versions.

### 5. Use the release number in a script

```bash
echo "This system runs release $(lsb_release -rs)"
```

Example output:

```text
This system runs release 24.04
```

### 6. Read /etc/os-release instead

```bash
cat /etc/os-release
```

Example output:

```text
PRETTY_NAME="Ubuntu 24.04.5 LTS"
NAME="Ubuntu"
VERSION_ID="24.04"
VERSION="24.04.5 LTS (Noble Numbat)"
VERSION_CODENAME=noble
ID=ubuntu
ID_LIKE=debian
```

This file exists on almost every modern distribution, including Fedora, RHEL, Debian and Arch Linux, even when `lsb_release` is not installed. `ID_LIKE` shows the family of the distribution. Here, Ubuntu is based on Debian.

## Tips and common mistakes

- If you see `lsb_release: command not found`, install the package or use `cat /etc/os-release`.
- Older versions print the line `No LSB modules are available.` before the other output. This message is normal and you can ignore it.
- `lsb_release` shows the distribution, not the kernel. Use `uname -r` to see the kernel version.
- Some distributions have no code name. Then `-c` prints `n/a`.

## Try it yourself

1. Run `lsb_release -a` and write down the name and version of your distribution.
2. Run `lsb_release -cs` and compare the result with the `VERSION_CODENAME` line in `/etc/os-release`.
3. Run `grep PRETTY_NAME /etc/os-release`.

## Going further

- In a shell script, you can load all fields of `/etc/os-release` as variables with `. /etc/os-release`. After that, `echo "$ID $VERSION_ID"` prints, for example, `ubuntu 24.04`.
- `hostnamectl` shows the operating system together with the host name, the kernel and the architecture on systems with systemd.
- Distribution-specific files also exist, such as `/etc/debian_version` on Debian and Ubuntu, and `/etc/redhat-release` on Fedora and RHEL.

## Related commands

- `uname`: shows the kernel name, version and architecture.
- `hostnamectl`: shows the host name and operating system details.
- `cat`: prints the content of a file, such as `/etc/os-release`.
