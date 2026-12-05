# The `which` command

The `which` command shows the full path of the program that runs when you type a command name.

## What it does

When you type a command such as `ls`, the shell looks for a program with that name in the directories listed in the `PATH` variable. `PATH` is a list of directories, separated by colons, for example `/usr/local/bin:/usr/bin:/bin`. The shell uses the first match it finds.

`which` does the same search and prints the path of that first match. This is useful when you have several versions of a program installed, for example two versions of `python3` or `node`, and you want to know which one the shell uses.

If `which` finds nothing, it prints nothing and returns a non-zero exit status (it fails).

## Syntax

```bash
which [OPTIONS] COMMAND...
```

- `OPTIONS` change what is shown.
- `COMMAND` is the name of the command to look up. You can give several names.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-a` | | Shows every match in `PATH`, not only the first one |

## Examples

### 1. Find the path of a command

```bash
which ls
```

Example output:

```text
/usr/bin/ls
```

### 2. Look up several commands

```bash
which python3 bash cat
```

Example output:

```text
/usr/bin/python3
/usr/bin/bash
/usr/bin/cat
```

`which` prints one line for each command it finds, in the same order as the names you gave.

### 3. Show every match in PATH

```bash
which -a python3
```

Example output:

```text
/usr/local/bin/python3
/usr/bin/python3
/bin/python3
```

The first line is the program that runs when you type `python3`. On Ubuntu, `/bin` is a link to `/usr/bin`, so the same program can appear twice.

### 4. Check if a program is installed

```bash
which htop
```

If `htop` is not installed, `which` prints nothing. You can check the exit status with `echo $?`:

```bash
echo $?
```

Example output:

```text
1
```

`0` means all commands were found. `1` means at least one was not found. `2` means you used an option that does not exist.

### 5. Use which in a script

```bash
if which git > /dev/null; then
    echo "git is installed"
fi
```

`> /dev/null` hides the output. The script only uses the exit status.

## Tips and common mistakes

- `which` only searches for program files. It does not know about shell built-in commands such as `cd`, or about aliases and functions. Use `type NAME` to see how the shell really understands a name.
- If `which` shows a different path than you expect, check the order of directories in `PATH` with `echo $PATH`.
- After you install a program, the shell may still remember the old location. Run `hash -r` to make the shell search `PATH` again.
- On Fedora and Red Hat Enterprise Linux, `which` is set up to also show aliases. On Ubuntu and Debian it does not show them.

## Try it yourself

1. Run `which ls cp mv` and look at the paths.
2. Run `echo $PATH`, then `which -a bash`. Compare the results with the directories in `PATH`.
3. Run `which cd`, then `type cd`, and compare the results. `type` tells you that `cd` is a shell built-in command.

## Related commands

- `type`: shows if a name is a program, an alias, a function or a built-in command.
- `whereis`: shows the program, source and manual files of a command.
- `command -v`: a shell built-in that prints the path of a command, often used in scripts.
- `echo`: prints text, for example the value of `$PATH`.
