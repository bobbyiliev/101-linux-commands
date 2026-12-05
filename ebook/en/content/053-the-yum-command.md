# The `yum` command

The `yum` command installs, updates and removes software packages on Red Hat Enterprise Linux (RHEL), CentOS and related distributions.

## What it does

On Linux, most software comes in packages. On RHEL-based systems, these are RPM packages. They come from repositories, which are online servers run by your distribution or by other projects. `yum` downloads packages from the repositories, installs them together with the other packages they need (their dependencies), and keeps them up to date.

`yum` stands for "Yellowdog Updater, Modified". Current versions of Fedora and RHEL (8 and later) use a newer tool called `dnf`. On these systems, `yum` is a link to `dnf`, so the commands in this chapter work the same with `dnf`. For example, `sudo yum install nginx` and `sudo dnf install nginx` do the same thing. On new systems, prefer `dnf`.

`yum` always needs a subcommand, such as `install` or `update`. Commands that change the system need `sudo`.

## Syntax

```bash
yum [OPTIONS] COMMAND [PACKAGE...]
```

- `OPTIONS` change how the command runs, for example `-y` to answer "yes" to all questions.
- `COMMAND` is what you want to do. The most common ones are:
  - `install`: installs packages.
  - `update`: updates all packages, or only the packages you name. `upgrade` does the same.
  - `check-update`: lists the packages that have updates, without installing them.
  - `remove`: removes packages.
  - `search`: searches package names and descriptions.
  - `info`: shows details about a package.
  - `list --installed`: lists the installed packages.
  - `provides`: finds the package that contains a file.
  - `repolist`: lists the enabled repositories.
  - `history list`: lists past install, update and remove actions.
  - `autoremove`: removes dependencies that no installed package needs any more.
  - `clean all`: deletes cached package data.
- `PACKAGE` is the name of one or more packages, such as `nginx` or `git`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-y` | `--assumeyes` | Answers "yes" to all questions |
| `-q` | `--quiet` | Prints less output |
| `-C` | `--cacheonly` | Uses only the local cache and does not download new package lists |
| | `--enablerepo=REPO` | Turns on the repository `REPO` for this command only |
| | `--disablerepo=REPO` | Turns off the repository `REPO` for this command only |
| | `--security` | Includes only updates that fix security problems. Use it with `update` |
| | `--skip-broken` | Skips packages with dependency problems instead of stopping |

## Examples

### 1. Check for updates

```bash
yum check-update
```

Example output:

```text
Last metadata expiration check: 0:12:41 ago on Sat 05 Dec 2026 10:15:02 AM UTC.

kernel.x86_64                  5.14.0-503.15.1.el9_5           baseos
openssl.x86_64                 1:3.2.2-6.el9_5                 baseos
```

Each line shows the package name with its architecture, the new version and the repository. The output in this chapter comes from RHEL 9. On Fedora, the layout is a little different.

### 2. Update all packages

```bash
sudo yum update
```

`yum` lists the packages it will update and asks `Is this ok [y/N]:`. Type `y` and press `Enter`.

### 3. Install a package

```bash
sudo yum install nginx
```

To install without the question, add `-y`: `sudo yum install -y nginx`. This is common in scripts.

### 4. Search for a package

```bash
yum search nginx
```

Example output:

```text
Last metadata expiration check: 0:13:05 ago on Sat 05 Dec 2026 10:15:02 AM UTC.
========================= Name Exactly Matched: nginx ==========================
nginx.x86_64 : A high performance web server and reverse proxy server
```

### 5. Find which package provides a command

```bash
yum provides /usr/bin/dig
```

Example output:

```text
bind-utils-32:9.16.23-24.el9_5.x86_64 : Utilities for querying DNS name servers
Repo        : appstream
Matched from:
Filename    : /usr/bin/dig
```

This tells you to run `sudo yum install bind-utils` to get the `dig` command.

### 6. Remove a package

```bash
sudo yum remove nginx
```

### 7. See and undo past actions

```bash
sudo yum history list
```

Example output:

```text
ID     | Command line             | Date and time    | Action(s)      | Altered
-------------------------------------------------------------------------------
     3 | install nginx            | 2026-12-05 10:20 | Install        |    4
     2 | update                   | 2026-12-01 09:02 | Upgrade        |   23
     1 |                          | 2026-11-20 14:11 | Install        |  412 EE
```

To undo an action, use its ID. For example, `sudo yum history undo 3` removes `nginx` and the dependencies that came with it.

### 8. Install only security updates

```bash
sudo yum update --security
```

This is useful on servers where you want to fix security problems without changing other packages.

## Tips and common mistakes

- On Fedora and RHEL 8 or later, `yum` and `dnf` are the same tool. Guides that use `dnf` work with `yum`, and the other way around.
- `yum` works only on RPM-based systems, such as RHEL, CentOS, Rocky Linux, AlmaLinux and Fedora. On Debian and Ubuntu, use `apt`.
- Some popular packages, such as `htop`, are not in the RHEL repositories. They are in EPEL (Extra Packages for Enterprise Linux). Install it with `sudo yum install epel-release` on Rocky Linux and AlmaLinux.
- Read the list of packages before you answer `y`, especially for `remove`. Removing a package can also remove other packages that depend on it.
- If you see errors about metadata or a mirror, run `sudo yum clean all` and try again.

## Try it yourself

1. Run `yum repolist` to see which repositories are enabled.
2. Run `yum info bash` to see the version and description of the `bash` package.
3. Run `yum provides /usr/bin/ls` to find the package that contains `ls`.

## Going further

- `sudo yum group install "Development Tools"` installs a group of packages, such as a compiler and `make`, in one step. `yum group list` shows the available groups.
- `sudo yum downgrade PACKAGE` installs an older version of a package.
- Repositories are configured in files in `/etc/yum.repos.d/`. The main configuration file is `/etc/yum.conf` (or `/etc/dnf/dnf.conf` on newer systems).
- `yum list --installed` together with `grep` shows whether a package is installed, for example `yum list --installed | grep nginx`.

## Related commands

- `dnf`: the newer package manager that replaces `yum` on Fedora and RHEL 8 and later.
- `rpm`: installs and queries single RPM files at a lower level.
- `apt`: the package manager for Debian and Ubuntu.
- `systemctl`: starts and stops services, for example after you install `nginx`.
