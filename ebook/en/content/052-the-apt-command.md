# The `apt` command

The `apt` command installs, updates and removes software packages on Debian, Ubuntu and other Debian-based Linux distributions.

## What it does

On Linux, most software comes in packages. A package is an archive with a program, its files and information about the other packages it needs (its dependencies). Packages come from repositories, which are online servers run by your distribution.

`apt` (Advanced Package Tool) downloads packages from the repositories, installs them together with their dependencies, and keeps them up to date. It uses `dpkg`, the low-level Debian package tool, to do the actual installation.

`apt` always needs a subcommand, such as `install` or `update`. Commands that change the system, such as installing or removing packages, need `sudo`. Commands that only read information, such as `search` and `show`, do not.

## Syntax

```bash
apt [OPTIONS] COMMAND [PACKAGE...]
```

- `OPTIONS` change how the command runs, for example `-y` to answer "yes" to all questions.
- `COMMAND` is what you want to do. The most common ones are:
  - `update`: downloads the latest list of available packages.
  - `upgrade`: installs newer versions of the packages you have.
  - `full-upgrade`: like `upgrade`, but can also remove packages when that is needed to finish the upgrade.
  - `install`: installs packages.
  - `remove`: removes packages, but keeps their configuration files.
  - `purge`: removes packages and their configuration files.
  - `autoremove`: removes dependencies that no installed package needs any more.
  - `search`: searches the package names and descriptions.
  - `show`: shows details about a package.
  - `list`: lists packages, for example `--installed` or `--upgradable` ones.
- `PACKAGE` is the name of one or more packages, such as `htop` or `git`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-y` | `--yes` | Answers "yes" to all questions, so the command runs without stopping |
| `-s` | `--simulate` | Shows what would happen, without changing anything |
| `-q` | `--quiet` | Prints less output |
| | `--no-install-recommends` | Installs only the required dependencies, not the recommended extras |
| | `--reinstall` | Installs a package again, even if it is already installed. Use it with `install` |
| | `--purge` | Also removes configuration files. Use it with `remove` or `autoremove` |
| `-f` | `--fix-broken` | Tries to fix broken dependencies |
| | `--installed` | Lists only installed packages. Use it with `list` |
| | `--upgradable` | Lists only packages that have a newer version. Use it with `list` |

## Examples

### 1. Update the package list

```bash
sudo apt update
```

Example output:

```text
Hit:1 http://archive.ubuntu.com/ubuntu noble InRelease
Get:2 http://security.ubuntu.com/ubuntu noble-security InRelease [126 kB]
Get:3 http://archive.ubuntu.com/ubuntu noble-updates InRelease [126 kB]
Fetched 252 kB in 1s (312 kB/s)
Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
12 packages can be upgraded. Run 'apt list --upgradable' to see them.
```

This only downloads the list of available packages. It does not install or upgrade anything. Run it before you install or upgrade software.

### 2. Upgrade all installed packages

```bash
sudo apt upgrade
```

`apt` shows which packages it will upgrade and asks for confirmation. Type `y` and press `Enter` to continue.

### 3. Install a package

```bash
sudo apt install htop
```

Example output:

```text
Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
The following NEW packages will be installed:
  htop
0 upgraded, 1 newly installed, 0 to remove and 12 not upgraded.
Need to get 171 kB of archives.
After this operation, 434 kB of additional disk space will be used.
```

You can install several packages at once: `sudo apt install git curl htop`.

### 4. Search for a package

```bash
apt search htop
```

Example output:

```text
Sorting... Done
Full Text Search... Done
htop/noble,now 3.3.0-4build1 amd64 [installed]
  interactive processes viewer
```

Each result shows the package name, the repository, the version and the architecture, followed by a short description. `[installed]` means the package is already on your system.

### 5. Show details about a package

```bash
apt show htop
```

Example output:

```text
Package: htop
Version: 3.3.0-4build1
Priority: optional
Section: utils
Installed-Size: 434 kB
Depends: libc6 (>= 2.38), libncursesw6 (>= 6), libnl-3-200 (>= 3.2.7), libnl-genl-3-200 (>= 3.2.7), libtinfo6 (>= 6)
Description: interactive processes viewer
```

### 6. Remove a package

```bash
sudo apt remove htop
```

This removes the program but keeps its configuration files. To remove the configuration files too, use `sudo apt purge htop`.

### 7. Remove packages that are no longer needed

```bash
sudo apt autoremove
```

When you install a package, `apt` also installs its dependencies. When you remove the package later, the dependencies stay. `autoremove` removes the ones that nothing uses any more.

### 8. See which packages can be upgraded

```bash
apt list --upgradable
```

Example output:

```text
Listing... Done
openssl/noble-updates,noble-security 3.0.13-0ubuntu3.4 amd64 [upgradable from: 3.0.13-0ubuntu3.1]
```

## Tips and common mistakes

- Always run `sudo apt update` before `sudo apt install` or `sudo apt upgrade`. Otherwise `apt` may try to download old versions that are no longer on the server.
- The error `Could not get lock /var/lib/dpkg/lock-frontend` means another package tool is running, often the automatic updates. Wait a few minutes and try again. Do not delete the lock file.
- `apt` is made for people at the terminal. In scripts, use `apt-get`, which has the same main commands but an output format that does not change between versions.
- `apt` works only on Debian-based systems. On Fedora and RHEL, use `dnf`. On Arch Linux, use `pacman`.
- Read the list of packages that `apt` wants to remove before you answer `y`. A wrong `remove` command can uninstall important parts of the system.

## Try it yourself

1. Run `sudo apt update`, then `apt list --upgradable` to see which updates are waiting.
2. Run `apt search cowsay`, install it with `sudo apt install cowsay`, and run `cowsay Hello`.
3. Remove it again with `sudo apt remove cowsay`, then run `sudo apt autoremove`.

## Going further

- `sudo apt install ./package.deb` installs a downloaded `.deb` file and its dependencies. The `./` tells `apt` that it is a file and not a package name.
- `apt policy PACKAGE` shows the installed version, the candidate version and the repositories that offer the package.
- The repositories are configured in `/etc/apt/sources.list` and in files in `/etc/apt/sources.list.d/`.
- `sudo apt clean` deletes downloaded package files from `/var/cache/apt/archives` to free disk space.

## Related commands

- `apt-get`: the older package tool with a stable output for scripts.
- `dpkg`: installs and inspects `.deb` files at a lower level.
- `snap`: installs Snap packages on Ubuntu.
- `dnf`: the package manager for Fedora and RHEL.
- `yum`: the older package manager for RHEL and CentOS.
