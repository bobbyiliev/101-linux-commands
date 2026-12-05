# The `whoami` command

The `whoami` command prints the name of the user you are working as right now.

## What it does

`whoami` prints one word: your current user name. It answers the question "which user am I?" in a terminal.

This is useful when you switch between users with `su` or `sudo`, when you work on several servers, or in a script that must run as a certain user. `whoami` shows the effective user, which is the user whose rights your commands have at this moment. It gives the same result as `id -un`.

## Syntax

```bash
whoami [OPTION]
```

- `OPTION` can only be `--help` or `--version`. In daily use, you run `whoami` with no options.

## Examples

### 1. Show your user name

```bash
whoami
```

Example output:

```text
alex
```

### 2. Check the user after `sudo`

```bash
sudo whoami
```

Example output:

```text
root
```

The command runs as root, so `whoami` prints `root`.

### 3. Check the user after switching

Type these commands one at a time:

```bash
sudo -i
whoami
exit
```

Example output:

```text
root
```

After `exit` you are back to your own user. Run `whoami` again to check.

### 4. Use the user name in a command

```bash
echo "Hello, $(whoami)"
```

Example output:

```text
Hello, alex
```

### 5. Stop a script that is run as root

```bash
if [ "$(whoami)" = "root" ]; then
    echo "Do not run this script as root."
    exit 1
fi
```

Put these lines at the start of a script that must run as a normal user.

## Tips and common mistakes

- `whoami` and `who am i` are different. `whoami` prints the user you are acting as now. `who am i` prints the user who logged in on this terminal. After `sudo -i`, `whoami` prints `root`, but `who am i` still shows your own user name.
- Use `id` to see your user ID and your groups as well.
- The variable `$USER` usually holds your user name too. But any program can change a variable, so `whoami` is the more reliable check in scripts.

## Try it yourself

1. Run `whoami`, then `sudo whoami`, and compare the results.
2. Run `whoami` and `who am i` after `sudo -i`. Type `exit` when you are done.
3. Run `id` and find your user name in its output.

## Related commands

- `id`: shows your user ID, group ID and groups.
- `who`: shows all logged-in users.
- `su`: switches to another user.
- `sudo`: runs a command as another user, usually root.
- `logname`: prints the name you used to log in.
