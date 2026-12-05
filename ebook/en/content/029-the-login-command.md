# The `login` command

The `login` command starts a new session on the system for a user, after it checks the user name and password.

## What it does

`login` is the program behind the `login:` prompt that you see on a text console, for example on a server without a graphical desktop. It asks for your user name and password, checks them, records the login in the system logs, sets up your environment and starts your shell.

You rarely run `login` yourself. The system starts it for you on each text console. Graphical desktops and SSH use their own login programs. It is still useful to know what `login` does, because it explains what happens when you log in at a console.

If you run `login` from a normal shell, it fails, because it needs root rights. With `sudo`, it starts a new login session in the current terminal.

## Syntax

```bash
login [OPTIONS] [USERNAME]
```

- `OPTIONS` are mostly used by other system programs, not by people.
- `USERNAME` is the user to log in. If you leave it out, `login` asks for it.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-p` | | Keeps the current environment variables |
| `-f` | | Skips the password check. Only root can use it, for example for automatic login on a console |
| `-h HOST` | | Records the name of the remote host in the login records. Only root can use it |

## Examples

### 1. Log in on a text console

On a desktop system, press `Ctrl+Alt+F3` to switch to a text console. On a server, the console shows this prompt right after the start:

```text
Ubuntu 24.04.1 LTS server tty3

server login: alex
Password:
```

Type your user name and press Enter, then type your password. Nothing appears on the screen while you type the password. On most desktops, `Ctrl+Alt+F1` or `Ctrl+Alt+F2` takes you back to the graphical screen.

### 2. See what happens without root rights

```bash
login
```

Example output:

```text
login: Cannot possibly work without effective root
```

### 3. Start a new login session in a terminal

```bash
sudo login alex
```

Example output:

```text
Password:
Welcome to Ubuntu 24.04.1 LTS (GNU/Linux 6.8.0-49-generic x86_64)
...
alex@server:~$
```

You get a new login shell, with the welcome message and the settings from your profile files. Type `exit` to end it and return to the previous shell.

### 4. Hide the welcome message

When you log in, `login` shows the message of the day from `/etc/motd` and information about the last login. To hide these messages for your own account, create an empty file called `.hushlogin` in your home directory:

```bash
touch ~/.hushlogin
```

## Tips and common mistakes

- `Login incorrect` means the user name or the password was wrong. Check that Caps Lock is off. User names and passwords are case sensitive.
- After several wrong passwords, the system may make you wait before you can try again.
- To end a login session, type `exit` or `logout`, or press `Ctrl+D`.
- Every login is recorded. Use `last` to see past logins and `who` to see the current ones.

## Try it yourself

1. On a desktop system, press `Ctrl+Alt+F3`, log in with your user name and password, run `tty`, then type `exit`. Return to the desktop with `Ctrl+Alt+F1` or `Ctrl+Alt+F2`.
2. Run `last $USER` to see your own logins.

## Related commands

- `logout`: ends a login shell.
- `exit`: ends the current shell.
- `su`: switches to another user without a new login on the console.
- `last`: shows the history of logins.
- `who`: shows who is logged in now.
