# The `exit` command

The `exit` command closes the current shell, or ends a script, with an optional exit status.

## What it does

Type `exit` to leave the shell you are in. What happens next depends on where that shell runs:

- In a terminal window, the window or tab closes.
- In an SSH session, the connection to the remote computer ends.
- After `su` or `sudo -i`, you go back to your own user in the previous shell.

In a script, `exit` stops the script at once. You can give a number, called the exit status. `0` means success, and any other number from 1 to 255 means an error. Other programs and scripts check this number to see whether a command worked. If you do not give a number, `exit` uses the status of the last command that ran.

`exit` is built into the shell, so it has no separate program file.

## Syntax

```bash
exit [N]
```

- `N` is the exit status, a number from 0 to 255. If you leave it out, the status of the last command is used.

## Examples

### 1. Close the shell

```bash
exit
```

You can also press `Ctrl+D` at an empty prompt. It does the same thing.

### 2. Leave a root shell

Type these commands one at a time:

```bash
sudo -i
whoami
exit
whoami
```

Example output:

```text
root
alex
```

The first `whoami` runs as root. After `exit`, you are back to your own user.

### 3. End a script with an error status

```bash
#!/bin/bash
if [ ! -f /etc/myapp.conf ]; then
    echo "Config file not found."
    exit 1
fi
echo "Starting myapp..."
```

If the file is missing, the script prints a message and stops with the status `1`. The last `echo` does not run.

### 4. Check the exit status

The variable `$?` holds the exit status of the last command:

```bash
bash -c "exit 3"
echo $?
```

Example output:

```text
3
```

## Tips and common mistakes

- Do not run `exit` in a script that you load with `source` or `.`. The script runs in your current shell, so `exit` closes your terminal. Use `return` in that case.
- `logout` also ends a shell, but only a login shell. In other shells, Bash prints an error that tells you to use `exit`.
- If a shell has stopped background jobs, the first `exit` shows the warning `There are stopped jobs.` and does not close the shell. Run `jobs` to see them, or type `exit` again to close anyway.

## Try it yourself

1. Run `bash` to start a new shell inside your shell, then type `exit` to leave it.
2. Run `ls /nothing`, then `echo $?`. The status is not `0`, because the command failed.
3. Run `bash -c "exit 42"; echo $?` and check that it prints `42`.

## Related commands

- `logout`: ends a login shell.
- `return`: leaves a shell function or a sourced script.
- `su`: starts a shell as another user. `exit` takes you back.
- `clear`: clears the terminal screen without closing it.
