# The `passwd` command

The `passwd` command changes the password of a user account.

## What it does

Run `passwd` with no arguments to change your own password. It asks for your current password first, then for the new password two times. Nothing appears on the screen while you type a password, not even stars. This is normal.

The root user (or any user with `sudo`) can change the password of any account without knowing the old one. Administrators also use `passwd` to lock accounts, to force a user to choose a new password, and to set how long a password stays valid.

Passwords are not stored in plain text. They are stored in encrypted form in the file `/etc/shadow`, which only root can read.

## Syntax

```bash
passwd [OPTIONS] [USERNAME]
```

- `OPTIONS` select what to do. Most options need `sudo`.
- `USERNAME` is the account to change. If you leave it out, `passwd` changes your own password.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-S` | `--status` | Shows the password status of the account |
| `-l` | `--lock` | Locks the password so the user cannot log in with it |
| `-u` | `--unlock` | Unlocks a locked password |
| `-e` | `--expire` | Expires the password now, so the user must choose a new one at the next login |
| `-d` | `--delete` | Deletes the password, so the account has no password |
| `-x` | `--maxdays DAYS` | Sets how many days a password stays valid |
| `-n` | `--mindays DAYS` | Sets how many days the user must wait before changing the password again |
| `-w` | `--warndays DAYS` | Sets how many days before expiry the user gets a warning |
| `-i` | `--inactive DAYS` | Disables the account this many days after the password expires |
| `-a` | `--all` | Use with `-S` to show the status of all accounts |

## Examples

### 1. Change your own password

```bash
passwd
```

Example output:

```text
Changing password for alex.
Current password:
New password:
Retype new password:
passwd: password updated successfully
```

### 2. Set the password of another user

```bash
sudo passwd maria
```

Example output:

```text
New password:
Retype new password:
passwd: password updated successfully
```

You do this after you create a new account with `useradd`.

### 3. Check the status of an account

```bash
sudo passwd -S alex
```

Example output:

```text
alex P 2026-12-05 0 99999 7 -1
```

The fields are: the user name, the status, the date of the last password change, the minimum days, the maximum days, the warning days and the inactive days (`-1` means not set). The status is `P` for a usable password, `L` for a locked password and `NP` for no password.

### 4. Lock and unlock an account

```bash
sudo passwd -l alex
sudo passwd -u alex
```

While the password is locked, the user cannot log in with a password. Unlocking gives back the old password.

### 5. Force a user to choose a new password

```bash
sudo passwd -e maria
```

The next time `maria` logs in, she must change her password before she can continue. This is useful after you give someone a temporary password.

### 6. Make passwords expire after 90 days

```bash
sudo passwd -x 90 -w 7 alex
```

`alex` must change the password every 90 days and gets a warning 7 days before it expires.

## Tips and common mistakes

- If the screen shows nothing while you type, keep typing and press Enter. The password is still being read.
- A normal user can only change their own password. If you run `passwd maria` without `sudo`, you see an error.
- The system checks the new password. If it is too short or too simple, `passwd` shows a message and asks again. On Ubuntu the message is, for example, `You must choose a longer password`. On Fedora it starts with `BAD PASSWORD:`.
- `passwd -l` locks only the password. The user can still log in with an SSH key. To block the whole account, use `sudo usermod -e 1 USERNAME` or set the shell to `/usr/sbin/nologin`.
- On Ubuntu, the root account has no password by default. Use `sudo` instead of logging in as root.

## Try it yourself

1. Run `sudo passwd -S $USER` to see the status of your own account.
2. Change your own password with `passwd`. Choose a long password with letters, numbers and symbols.
3. Run `sudo chage -l $USER` to see the password dates in a format that is easier to read.

## Going further

- `chage` shows and changes the same password aging settings as `-x`, `-n`, `-w` and `-i`, with clearer output.
- To set passwords for many users in a script, use `chpasswd`, which reads lines like `alex:NewPassword123` from standard input.
- The default aging rules for new accounts are in `/etc/login.defs`.

## Related commands

- `useradd`: creates a new user account.
- `usermod`: changes a user account, and can also lock or unlock it.
- `chage`: shows and changes password expiry settings.
- `chpasswd`: changes the passwords of many users at once.
- `su`: switches to another user, using that user's password.
