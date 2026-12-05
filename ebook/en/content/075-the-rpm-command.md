# The `rpm` command

The `rpm` command installs, removes and queries RPM software packages on Fedora, Red Hat Enterprise Linux (RHEL) and related distributions.

## What it does

`rpm` stands for "RPM Package Manager". An RPM package is a file that ends in `.rpm`. It contains the files of a program and information about it, such as its version and the other packages it needs (its dependencies).

`rpm` is the low-level tool. It installs single `.rpm` files and keeps a database of every installed package. It does not download packages and does not install missing dependencies. For everyday installs and updates, use `dnf` (or `yum` on older systems), which finds and downloads dependencies for you and then uses `rpm` in the background.

Where `rpm` is most useful is in queries: which packages are installed, which version you have, which files a package contains, and which package a file belongs to. Queries do not need root. Installing and removing packages needs `sudo`.

## Syntax

```bash
rpm MODE [OPTIONS] [PACKAGE...]
```

- `MODE` is the main action, for example `-q` (query), `-i` (install), `-U` (upgrade), `-e` (erase) or `-V` (verify).
- `OPTIONS` change what the mode does, for example `-l` to list files in query mode.
- `PACKAGE` is the name of an installed package, such as `bash`, or the path to an `.rpm` file, depending on the mode.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-q` | `--query` | Queries installed packages |
| `-a` | `--all` | With `-q`, queries all installed packages |
| `-i` | `--info` | With `-q`, shows details about a package |
| `-l` | `--list` | With `-q`, lists the files in a package |
| `-f FILE` | `--file FILE` | With `-q`, shows the package that owns `FILE` |
| `-p FILE` | `--package FILE` | With `-q`, queries an `.rpm` file instead of an installed package |
| `-c` | `--configfiles` | With `-q`, lists only the configuration files |
| `-U` | `--upgrade` | Upgrades a package, or installs it if it is not installed |
| `-e` | `--erase` | Removes (erases) an installed package |
| `-V` | `--verify` | Checks whether the installed files of a package were changed |
| `-h` | `--hash` | Prints `#` signs as a progress bar. Use it with `-v` |

`-i` has two meanings. After `-q` it means info (`rpm -qi bash`). As the first option it means install (`rpm -i FILE.rpm`, long form `--install`). Most people use `-U` to install, because it also works for upgrades.

## Examples

### 1. Check whether a package is installed

```bash
rpm -q bash
```

Example output:

```text
bash-5.3.15-2.fc45.x86_64
```

The output is the full package name: name, version, release and architecture. If the package is not installed, you see `package nano is not installed`.

### 2. List all installed packages

```bash
rpm -qa
```

Example output:

```text
libgcc-16.2.1-3.fc45.x86_64
setup-2.15.1-2.fc45.noarch
bash-5.3.15-2.fc45.x86_64
```

The list is not sorted. Use `rpm -qa | sort` for alphabetical order, or `rpm -qa | grep ssh` to find packages with `ssh` in the name.

### 3. Show details about a package

```bash
rpm -qi bash
```

Example output:

```text
Name         : bash
Version      : 5.3.15
Release      : 2.fc45
Architecture : x86_64
Install Date : Sun Nov  1 06:47:33 2026
Size         : 8822835
License      : GPL-3.0-or-later
Summary      : The GNU Bourne Again shell
Description  :
The GNU Bourne Again shell (Bash) is a shell or command language
interpreter that is compatible with the Bourne shell (sh).
```

### 4. Find which package a file belongs to

```bash
rpm -qf /usr/bin/ls
```

Example output:

```text
coreutils-9.11-6.fc45.x86_64
```

This is useful when you want to know where a command or configuration file comes from.

### 5. List the files in a package

```bash
rpm -ql bash | head -n 5
```

Example output:

```text
/etc/skel/.bash_logout
/etc/skel/.bash_profile
/etc/skel/.bashrc
/usr/bin/alias
/usr/bin/bash
```

Use `rpm -qc PACKAGE` to see only the configuration files, and `rpm -qd PACKAGE` to see only the documentation.

### 6. Install or upgrade an .rpm file

```bash
sudo rpm -Uvh htop-3.4.1-1.fc45.x86_64.rpm
```

`-U` upgrades the package, or installs it if it is not installed yet. `-v` and `-h` show the progress. If the package needs other packages that are missing, `rpm` stops with `Failed dependencies`. In that case use `sudo dnf install ./FILE.rpm`, which installs the dependencies too.

### 7. Remove a package

```bash
sudo rpm -e nano
```

Use the package name, not the file name. If other packages depend on it, `rpm` refuses and lists them. Add `--test` to see what would happen without removing anything.

### 8. Check if package files were changed

```bash
rpm -V setup
```

Example output:

```text
S.5....T.  c /etc/bashrc
```

No output means that nothing changed. Each letter shows one kind of change: `S` means the size is different, `5` means the content (checksum) is different, and `T` means the modification time is different. The `c` marks a configuration file, which is often changed on purpose.

## Tips and common mistakes

- Prefer `dnf install` or `yum install` over `rpm -i`. They resolve dependencies and download packages from the repositories.
- Do not use `--nodeps` or `--force` to get around errors unless you know exactly why. They can leave the system with broken packages.
- `rpm -e` needs the package name (`nano`), while `rpm -i` and `rpm -U` need the file name (`nano-8.3-1.fc45.x86_64.rpm`).
- `rpm` works on RPM-based systems only. On Debian and Ubuntu, the low-level tool is `dpkg`.

## Try it yourself

1. Run `rpm -qa | wc -l` to count the installed packages.
2. Run `rpm -qf /etc/hosts` to find the package that owns this file.
3. Run `rpm -qi coreutils` and find the version and the install date.

## Going further

- `rpm -qa --last` lists packages with the newest installs first. This helps when you want to know what changed recently.
- `rpm -qR PACKAGE` lists what a package needs, and `rpm -q --whatrequires PACKAGE` lists what needs it.
- `rpm -qlp FILE.rpm` lists the files in an `.rpm` file before you install it.
- `rpm -K FILE.rpm` (`--checksig`) checks the digital signature of a downloaded `.rpm` file.
- `rpm -qa --queryformat '%{NAME} %{VERSION}\n'` prints only the fields you choose.

## Related commands

- `dnf`: the package manager for Fedora and RHEL. It downloads packages and resolves dependencies.
- `yum`: the older package manager for RHEL and CentOS.
- `dpkg`: the low-level package tool for Debian and Ubuntu.
- `apt`: the package manager for Debian and Ubuntu.
