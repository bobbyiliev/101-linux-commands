# The `sudo` command

The `sudo` command runs a command as another user, usually as the administrator (root).

## What it does

Many tasks on Linux need administrator rights, for example installing software, editing files in `/etc` or managing users. The administrator account is called root. Instead of logging in as root, you put `sudo` in front of a command. `sudo` runs that one command as root and then returns you to your normal user. It is similar to "Run as administrator" on Windows.

The first time you use `sudo`, it asks for your own password (not the root password). It then remembers it for a few minutes (15 on Ubuntu, 5 on many other systems), so you do not have to type it again for every command.

Only users who are allowed in the sudo configuration can use `sudo`. On Debian and Ubuntu, these are the members of the group `sudo`. On Fedora and Red Hat Enterprise Linux, they are the members of the group `wheel`. Every use of `sudo` is logged, so administrators can see who ran which command.

Be careful: as root you can delete or break anything on the system. Read a command twice before you run it with `sudo`.

## Syntax

```bash
sudo [OPTIONS] COMMAND [ARGUMENTS]
```

- `OPTIONS` change how `sudo` runs, for example as which user.
- `COMMAND` is the command to run with higher rights, followed by its own `ARGUMENTS`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-u USER` | `--user=USER` | Runs the command as `USER` instead of root |
| `-i` | `--login` | Starts an interactive login shell as another user (root by default), with that user's environment and home directory |
| `-s` | `--shell` | Starts a shell as root, but stays in the current directory |
| `-l` | `--list` | Lists the commands you are allowed to run with `sudo` |
| `-v` | `--validate` | Asks for your password and extends the time `sudo` remembers it, without running a command |
| `-k` | `--reset-timestamp` | Makes `sudo` forget your password, so the next `sudo` asks again |
| `-e` | `--edit` | Edits a file as root, using your own editor (same as `sudoedit`) |
| `-E` | `--preserve-env` | Keeps your environment variables when running the command |
| `-n` | `--non-interactive` | Never asks for a password. Fails if a password is needed. Useful in scripts |
| `-g GROUP` | `--group=GROUP` | Runs the command with `GROUP` as the main group |

## Examples

### 1. Run a command as root

```bash
sudo apt update
```

Example output:

```text
[sudo] password for alex:
Hit:1 http://archive.ubuntu.com/ubuntu noble InRelease
Get:2 http://security.ubuntu.com/ubuntu noble-security InRelease [126 kB]
...
```

Type your own password and press Enter. Nothing appears on the screen while you type. On Fedora, use `sudo dnf upgrade` instead.

### 2. Run the last command again with `sudo`

If you forgot `sudo`, you see an error such as `Permission denied`. In Bash, `!!` stands for the last command:

```bash
sudo !!
```

### 3. Run a command as another user

```bash
sudo -u www-data whoami
```

Example output:

```text
www-data
```

This is useful to test whether a service user can read a file, for example `sudo -u www-data cat /var/www/mysite/config.php`.

### 4. Open a root shell

When you need to run many commands as root, start a login shell:

```bash
sudo -i
```

Your prompt changes, for example from `alex@server:~$` to `root@server:~#`. The `#` shows that you are root. Type `exit` to go back to your own user.

### 5. See what you are allowed to do

```bash
sudo -l
```

Example output:

```text
Matching Defaults entries for alex on server:
    env_reset, mail_badpass, secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin\:/snap/bin, use_pty

User alex may run the following commands on server:
    (ALL : ALL) ALL
```

`(ALL : ALL) ALL` means `alex` can run any command as any user and group.

### 6. Write to a file that only root can change

The redirect `>` is done by your own shell, not by `sudo`, so `sudo echo "text" > /etc/file` fails. Use `tee` instead:

```bash
echo "deb http://nginx.org/packages/debian bookworm nginx" | sudo tee /etc/apt/sources.list.d/nginx.list
```

`tee` runs as root and writes the text to the file. Use `sudo tee -a FILE` to add text to the end of a file instead of replacing it.

### 7. Edit a system file safely

```bash
sudoedit /etc/hosts
```

`sudoedit` (or `sudo -e`) copies the file, opens the copy in your editor as your normal user, and saves it back as root when you close the editor.

## Tips and common mistakes

- If you see `alex is not in the sudoers file`, your user is not allowed to use `sudo`. An administrator must add you to the group `sudo` (Debian, Ubuntu) or `wheel` (Fedora, RHEL), for example with `usermod -aG sudo alex`. Then log out and log in again.
- `sudo` asks for your own password, while `su` asks for the password of the target user.
- Never edit `/etc/sudoers` directly with a normal editor. A mistake can lock you out of `sudo`. Use `sudo visudo`, which checks the file before it saves it. Even better, put your own rules in a new file in `/etc/sudoers.d/`.
- Do not use `sudo` for commands that do not need it, such as editing files in your home directory. Files created with `sudo` belong to root, and you may not be able to change them later.

## Try it yourself

1. Run `sudo whoami`. It prints `root`.
2. Run `sudo -l` to see which commands you may run.
3. Run `sudo -i`, then `pwd` and `whoami`. Type `exit` to go back.

## Going further

- `sudo -u USER -i` starts a login shell as `USER`, for example `sudo -u postgres -i` to work as the PostgreSQL user.
- Rules in `/etc/sudoers` can allow a user to run only some commands, or to run them without a password. For example, the line `alex ALL=(ALL) NOPASSWD: /usr/bin/systemctl restart nginx` lets `alex` restart Nginx without a password.
- `sudo` writes a log entry for every command. On Debian and Ubuntu, read them with `sudo grep sudo /var/log/auth.log`. On systems without that file, use `sudo journalctl _COMM=sudo`.

## Related commands

- `su`: switches to another user with that user's password.
- `visudo`: edits the sudo configuration safely.
- `sudoedit`: edits a file as root using your own editor.
- `whoami`: shows which user you are.
- `usermod`: adds a user to the `sudo` or `wheel` group.
