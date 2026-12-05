# The `usermod` command

The `usermod` command changes the settings of an existing user account, such as its groups, shell, home directory or login name.

## What it does

After you create a user with `useradd`, you often need to change the account later. For example, you add the user to a group, give them another shell, or lock the account while the person is away. `usermod` makes these changes in the system files (`/etc/passwd`, `/etc/shadow` and `/etc/group`) for you.

You need root rights, so you run it with `sudo`. `usermod` changes only the settings you give as options. Everything else stays the same.

Most changes apply the next time the user logs in. If the user is logged in now, they need to log out and log in again to get new groups.

## Syntax

```bash
sudo usermod [OPTIONS] USERNAME
```

- `OPTIONS` say what to change. You can give several options in one command.
- `USERNAME` is the login name of the account to change.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-G` | `--groups GROUPS` | Sets the list of extra groups. Without `-a`, the user is removed from all other extra groups |
| `-a` | `--append` | Use with `-G`. Adds the groups and keeps the groups the user already has |
| `-g` | `--gid GROUP` | Changes the main (primary) group of the user |
| `-s` | `--shell SHELL` | Changes the login shell, for example to `/bin/bash` |
| `-c` | `--comment COMMENT` | Changes the description, usually the person's full name |
| `-d` | `--home HOME_DIR` | Sets a new home directory |
| `-m` | `--move-home` | Moves the files to the new home directory. Use it together with `-d` |
| `-l` | `--login NEW_NAME` | Changes the login name |
| `-L` | `--lock` | Locks the account so the user cannot log in with a password |
| `-U` | `--unlock` | Unlocks a locked account |
| `-e` | `--expiredate DATE` | Disables the account on this date (format `YYYY-MM-DD`) |

## Examples

### 1. Add a user to a group

This is the most common use of `usermod`. Use `-a` (append) together with `-G`:

```bash
sudo usermod -aG developers alex
groups alex
```

Example output:

```text
alex : alex developers
```

To add the user to several groups, separate them with commas and no spaces: `sudo usermod -aG developers,docker alex`.

### 2. See what happens without `-a`

`-G` on its own replaces the list of extra groups. Here `alex` is in the groups `sudo` and `developers`:

```bash
sudo usermod -G docker alex
groups alex
```

Example output:

```text
alex : alex docker
```

`alex` is now only in `docker` and has lost `sudo` and `developers`. If this happens to your own account, you can lose administrator rights. Always write `-aG` when you want to add a group.

### 3. Give a user administrator rights

On Debian and Ubuntu, members of the group `sudo` can use the `sudo` command. On Fedora and Red Hat Enterprise Linux, the group is called `wheel`.

```bash
sudo usermod -aG sudo alex
```

On Fedora, use `sudo usermod -aG wheel alex` instead.

### 4. Change the login shell

```bash
sudo usermod -s /bin/bash alex
```

The available shells are listed in `/etc/shells`. A user can also change their own shell with `chsh`.

### 5. Add the full name of the user

```bash
sudo usermod -c "Alex Smith" alex
grep alex /etc/passwd
```

Example output:

```text
alex:x:1001:1001:Alex Smith:/home/alex:/bin/bash
```

### 6. Lock and unlock an account

```bash
sudo usermod -L alex
sudo passwd -S alex
```

Example output:

```text
alex L 2026-12-05 0 99999 7 -1
```

The `L` means the password is locked. Unlock the account with `sudo usermod -U alex`.

### 7. Rename a user and move the home directory

The user must be logged out. Change the login name, then the home directory:

```bash
sudo usermod -l asmith alex
sudo usermod -d /home/asmith -m asmith
```

`-l` changes only the login name. The group `alex` keeps its old name. Rename it with `sudo groupmod -n asmith alex` if you want them to match.

## Tips and common mistakes

- `-G` without `-a` replaces all extra groups. This is the most common mistake with `usermod`. Check the groups first with `groups USERNAME`, and use `-aG` to add.
- New groups do not apply to programs that are already running. Log out and log in again, or run `newgrp GROUPNAME` to start a shell with the new group.
- `usermod` fails if the user has running programs and you change the login name, the user ID or the home directory. Ask the user to log out first.
- `-L` locks only the password. The user can still log in with an SSH key. To block every login, also expire the account with `sudo usermod -e 1 alex`, or set the shell to `/usr/sbin/nologin`.
- Do not use `-p` to set a password. It expects an encrypted password. Use `passwd` instead.

## Try it yourself

1. Run `groups` to see your current groups.
2. Create a test user and a test group: `sudo useradd -m testuser` and `sudo groupadd testgroup`. Add the user to the group with `sudo usermod -aG testgroup testuser` and check with `groups testuser`.
3. Clean up with `sudo userdel -r testuser` and `sudo groupdel testgroup`.

## Going further

- `-r` together with `-G` removes the user from only the groups you list, for example `sudo usermod -rG docker alex`. This option is available in newer versions of `usermod`. On older systems, use `sudo gpasswd -d alex docker`.
- `-u UID` (`--uid`) changes the user ID number. Files in the home directory get the new ID, but files in other places keep the old one, so you must fix them with `chown`.
- `-f DAYS` (`--inactive`) disables the account this many days after the password expires.

## Related commands

- `useradd`: creates a new user account.
- `userdel`: deletes a user account.
- `passwd`: sets or changes a password.
- `groups`: shows which groups a user belongs to.
- `gpasswd`: adds users to or removes users from a group.
- `chsh`: changes the login shell of a user.
