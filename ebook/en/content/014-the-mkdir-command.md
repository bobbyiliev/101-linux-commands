# The `mkdir` command

The `mkdir` command creates new directories.

## What it does

The name `mkdir` stands for "make directory". A directory is the Linux name for a folder. Give `mkdir` one or more names, and it creates a directory with each name.

By default, `mkdir` creates the directory inside the current directory, unless you give a full path. It prints nothing when it works. It shows an error if the directory already exists, or if the parent directory (the directory that should contain the new one) does not exist.

With the `-p` option, `mkdir` creates all missing parent directories in one step, and it does not complain if the directory is already there.

## Syntax

```bash
mkdir [OPTIONS] DIRECTORY...
```

- `OPTIONS` change how the directories are created.
- `DIRECTORY` is the name or path of each directory to create. You can give several names separated by spaces.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-p` | `--parents` | Creates missing parent directories too, and gives no error if the directory already exists |
| `-v` | `--verbose` | Prints a message for each directory it creates |
| `-m MODE` | `--mode=MODE` | Sets the permissions of the new directory, for example `700` or `u=rwx,g=rx,o=` |
| `-Z` | | Sets the default SELinux security context on the new directory |

## Examples

### 1. Create a directory

```bash
mkdir projects
```

`projects` is created inside the current directory. Run `ls` to see it.

### 2. Create several directories at once

```bash
mkdir music photos videos
```

### 3. Create a directory and its parents

Without `-p`, `mkdir` fails when a parent directory is missing.

```bash
mkdir photos/2024/summer
```

Example output:

```text
mkdir: cannot create directory ‘photos/2024/summer’: No such file or directory
```

With `-p`, `mkdir` creates every missing directory in the path.

```bash
mkdir -pv photos/2024/summer
```

Example output:

```text
mkdir: created directory 'photos'
mkdir: created directory 'photos/2024'
mkdir: created directory 'photos/2024/summer'
```

### 4. Create a project structure in one command

Bash expands the part in curly braces `{}` into several names before `mkdir` runs.

```bash
mkdir -p website/{css,js,images}
ls website
```

Example output:

```text
css  images  js
```

### 5. Create a private directory

```bash
mkdir -m 700 private
ls -ld private
```

Example output:

```text
drwx------ 2 alex alex 4096 Mar  3 10:32 private
```

Only the owner can open, read or change files in `private`.

### 6. Create a directory with a space in its name

```bash
mkdir "My Files"
```

Without the quotes, `mkdir` creates two directories, `My` and `Files`.

### 7. Create a directory in a system location

```bash
sudo mkdir -p /opt/myapp/logs
```

Directories such as `/opt`, `/etc` and `/var` belong to root, so you need `sudo`.

### 8. Create a directory and move into it

```bash
mkdir -p ~/projects/blog && cd ~/projects/blog
```

`&&` runs `cd` only if `mkdir` worked.

## Tips and common mistakes

- `mkdir: cannot create directory ‘docs’: File exists` means a file or directory with that name is already there. Use `mkdir -p` if this is not a problem for you.
- Names are case sensitive. `Projects` and `projects` are two different directories.
- Avoid spaces and special characters such as `*`, `?` and `'` in directory names. They work, but you must quote them every time. Use `-` or `_` instead, for example `my-project`.
- A directory needs the execute (`x`) permission to be opened. `mkdir -m 644 dir` creates a directory you cannot enter. Use `755` or `700` for directories.
- Without `-m`, new directories get default permissions from your umask (usually `755` on Ubuntu, Debian and Fedora).

## Try it yourself

1. Run `mkdir test-dir`, then `ls -ld test-dir` to see its permissions.
2. Run `mkdir -pv practice/{docs,src,tests}` and check the result with `ls practice` or `tree practice`.
3. Run `mkdir test-dir` again and read the error message. Then try `mkdir -p test-dir`.

## Going further

- `mkdir -p` sets the `-m` permissions only on the last directory. The parent directories it creates get the default permissions.
- Brace expansion can be nested and can use ranges. For example, `mkdir -p archive/2024/{01..12}` creates twelve month directories.
- On systems with SELinux, such as Fedora and Red Hat Enterprise Linux, `mkdir -Z` gives the new directory the default security context for its location.

## Related commands

- `rmdir`: removes empty directories.
- `rm`: removes files, and with `-r` removes directories and their contents.
- `cd`: moves into a directory.
- `ls`: lists the contents of a directory.
- `tree`: shows directories and files as a tree.
- `touch`: creates empty files.
