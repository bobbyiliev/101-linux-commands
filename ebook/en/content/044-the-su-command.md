# The `su` command

The `su` command switches to another user account in the current terminal, or runs one command as that user.

## What it does

The name `su` is short for "substitute user" or "switch user". It starts a new shell as another user, so you can work as that user without logging out. When you finish, type `exit` to go back to your own user.

If you do not give a user name, `su` switches to root (the administrator). `su` asks for the password of the user you switch to, not your own password. Only root can switch to another user without a password.

You usually run `su -` with a dash. The dash starts a login shell: you get the other user's environment and move to their home directory, as if that user had logged in. Without the dash, you stay in the same directory and keep most of your own environment variables, which can cause confusing errors.

## Syntax

```bash
su [OPTIONS] [-] [USERNAME [ARGUMENTS]]
```

- `OPTIONS` change how the new shell starts.
- `-` starts a login shell. It is the same as `-l` or `--login`.
- `USERNAME` is the user to switch to. If you leave it out, `su` uses root.
- `ARGUMENTS` are passed to the shell, for example `-c "COMMAND"`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-` or `-l` | `--login` | Starts a login shell with the target user's environment and home directory |
| `-c COMMAND` | `--command=COMMAND` | Runs one command as the user and then returns |
| `-s SHELL` | `--shell=SHELL` | Uses `SHELL` instead of the user's default shell, if `/etc/shells` allows it |
| `-m` or `-p` | `--preserve-environment` | Keeps your current environment variables |
| `-w LIST` | `--whitelist-environment=LIST` | Keeps only these environment variables, separated by commas, with a login shell |
| `-g GROUP` | `--group=GROUP` | Sets the main group (root only) |
| `-G GROUP` | `--supp-group=GROUP` | Adds an extra group (root only) |
| `-P` | `--pty` | Creates a new pseudo-terminal for the session |

## Examples

### 1. Switch to another user

```bash
su - maria
```

Example output:

```text
Password:
maria@server:~$
```

Type the password of `maria`. The prompt changes to show the new user. Type `exit` to return to your own user.

### 2. Switch to root

```bash
su -
```

This asks for the root password. On Ubuntu, the root account has no password by default, so this fails with `su: Authentication failure`. Use `sudo -i` there instead.

### 3. Run one command as another user

```bash
su - maria -c "whoami; pwd"
```

Example output:

```text
Password:
maria
/home/maria
```

`su` runs the command and returns to your own shell right away.

### 4. See the difference between `su` and `su -`

Start in the directory `/tmp`:

```bash
su maria -c pwd
su - maria -c pwd
```

Example output:

```text
Password:
/tmp
Password:
/home/maria
```

Without the dash, `maria` works in your current directory. With the dash, `su` moves to her home directory and loads her settings, such as `PATH`.

### 5. Switch user without a password, using sudo

If you can use `sudo`, you can become another user with your own password:

```bash
sudo su - maria
```

`sudo -u maria -i` does the same thing.

### 6. Use another shell for a service account

Service accounts such as `www-data` often have the shell `/usr/sbin/nologin`, so `su` cannot start a shell for them. Give a shell with `-s`:

```bash
sudo su -s /bin/bash www-data
```

## Tips and common mistakes

- `su: Authentication failure` means the password was wrong, or the account (often root) has no password set.
- `su` asks for the target user's password. `sudo` asks for your own password. On most modern systems, `sudo` is the safer choice, because each command is logged and you do not need to share the root password.
- Use `su -` with the dash for administrator work. Without it, you keep your own `PATH` variable. On Debian, for example, it then does not include `/usr/sbin`, and commands such as `useradd` are not found.
- Each `su` starts a new shell inside your current shell. Type `exit` (or press `Ctrl+D`) to leave it. Run `whoami` if you are not sure which user you are.

## Try it yourself

1. Run `whoami`, then `sudo su -`, then `whoami` again. Type `exit` to go back.
2. Create a test user with `sudo useradd -m testuser` and `sudo passwd testuser`. Switch to it with `su - testuser`, run `pwd`, then `exit`.
3. Compare `su testuser -c env` and `su - testuser -c env` to see how the environment changes.

## Going further

- On some systems, only members of the group `wheel` may use `su`. This is set in the file `/etc/pam.d/su`.
- Each use of `su` is logged. On systems with systemd, see the entries with `sudo journalctl _COMM=su`.
- `--session-command=COMMAND` works like `-c`, but does not create a new session. Use it only if a program needs it.

## Related commands

- `sudo`: runs one command as root or another user, with your own password.
- `whoami`: shows which user you are now.
- `exit`: leaves the shell that `su` started.
- `login`: starts a new login session.
- `passwd`: sets the password that `su` asks for.
