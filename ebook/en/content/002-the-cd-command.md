# The `cd` command

The `cd` command moves you to another directory in the terminal.

## What it does

The name `cd` stands for "change directory". When you work in a terminal, you are always inside one directory, called the current working directory. Use `cd` to move to another one. Commands such as `ls` then work on the new directory.

If you run `cd` with no arguments, it takes you to your home directory (your personal folder, such as `/home/alex`). When the move works, `cd` prints nothing. Run `pwd` to see where you are.

`cd` is built into the shell (the program that reads your commands, usually Bash). The shell runs it itself, because only the shell can change its own current directory.

## Syntax

```bash
cd [OPTIONS] [DIRECTORY]
```

- `OPTIONS` control how `cd` handles symbolic links (shortcuts to other directories). Most of the time you do not need them.
- `DIRECTORY` is where you want to go. It can be an absolute path, which starts with `/` (for example `/var/log`), or a relative path, which starts from the current directory (for example `Documents/Projects`). If you leave it out, `cd` goes to your home directory.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-L` | | Follows symbolic links. This is the default |
| `-P` | | Uses the real directory path instead of the symbolic link |

These special directory names are more useful than the options:

- `~` is your home directory.
- `.` is the current directory.
- `..` is the parent directory (one level up).
- `-` is the directory you were in before.

## Examples

### 1. Move to a directory with an absolute path

```bash
cd /var/log
```

An absolute path starts with `/` and works from any location.

### 2. Move to a directory with a relative path

```bash
cd Documents/Projects
pwd
```

Example output:

```text
/home/alex/Documents/Projects
```

A relative path starts from where you are now. Here, `Documents` must be inside the current directory.

### 3. Go up one level

```bash
cd ..
```

To go up more than one level, join the `..` parts with `/`. For example, `cd ../..` goes up two levels.

### 4. Go back to your home directory

```bash
cd
```

`cd ~` does the same thing. You can also use `~` at the start of a longer path, for example `cd ~/Downloads`.

### 5. Switch between two directories

`cd -` takes you back to the previous directory and prints its path.

```bash
cd /var/log
cd /etc
cd -
```

Example output:

```text
/var/log
```

Run `cd -` again to return to `/etc`.

### 6. Move to a directory with spaces in its name

```bash
cd "My Documents"
```

Without the quotes, the shell sees two separate words. You can also put a backslash before the space: `cd My\ Documents`.

### 7. Go to the root directory

```bash
cd /
```

The root directory `/` is the top of the file system. Every other directory is inside it.

## Tips and common mistakes

- Press the `Tab` key while you type a directory name. The shell completes the name for you. Press `Tab` twice to see all possible matches.
- Names are case sensitive. `cd documents` and `cd Documents` are different.
- `cd: /etc/passwd: Not a directory` means you gave the name of a file. `cd` only works with directories.
- `cd: /nope: No such file or directory` means the path does not exist. Check the spelling with `ls`.
- `Permission denied` means your user is not allowed to enter the directory. `sudo cd` does not work, because `cd` is a shell built-in. Use `sudo -i` to open a root shell if you really need to enter it, or use `sudo ls /root` to look inside without moving there.

## Try it yourself

1. Run `cd /tmp`, then `pwd` to check where you are.
2. Run `cd` with no arguments, then `pwd`. You are back in your home directory.
3. Run `cd /etc`, then `cd /var`, then `cd -` twice. Watch the path that `cd -` prints.

## Going further

- `-L` and `-P` matter only when a directory is a symbolic link. If `/tmp/logs` is a link to `/var/log`, then after `cd /tmp/logs` the command `pwd` prints `/tmp/logs`. After `cd -P /tmp/logs`, it prints `/var/log`.
- The shell keeps the current directory in the variable `$PWD` and the previous one in `$OLDPWD`.
- The `CDPATH` variable lists directories that `cd` searches when you give a relative name. For example, `CDPATH=.:~/projects` lets you type `cd website` from anywhere to reach `~/projects/website`.
- `pushd` and `popd` keep a stack of directories, so you can jump back through several locations.

## Related commands

- `pwd`: shows which directory you are in.
- `ls`: lists the files in a directory.
- `mkdir`: creates a new directory.
- `tree`: shows directories and files as a tree.
