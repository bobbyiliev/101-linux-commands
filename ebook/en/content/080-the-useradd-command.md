# The `useradd` command

The `useradd` command creates a new user account on a Linux system.

## What it does

Each person or service that uses a Linux system has a user account. `useradd` creates a new account. It adds a line for the user to `/etc/passwd` (the list of users), adds an entry to `/etc/shadow` (where passwords are stored) and usually creates a group with the same name as the user.

You need root rights, so you run it with `sudo`. The new account has no password, so the user cannot log in until you set one with `passwd`.

The default settings depend on the distribution. On Debian and Ubuntu, `useradd` does not create a home directory (the user's personal folder, such as `/home/alex`) unless you add `-m`, and the default shell is `/bin/sh`. On Fedora and Red Hat Enterprise Linux, it creates the home directory by default. To be safe, always add `-m` and `-s /bin/bash` when you create an account for a person.

## Syntax

```bash
sudo useradd [OPTIONS] USERNAME
```

- `OPTIONS` set details of the new account, such as the home directory, the shell or the groups.
- `USERNAME` is the login name of the new user. Use lowercase letters, numbers, `-` and `_`, and start with a letter.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-m` | `--create-home` | Creates the home directory and copies the default files from `/etc/skel` into it |
| `-M` | `--no-create-home` | Does not create a home directory |
| `-d` | `--home-dir HOME_DIR` | Uses `HOME_DIR` as the home directory instead of `/home/USERNAME` |
| `-s` | `--shell SHELL` | Sets the login shell, for example `/bin/bash` |
| `-c` | `--comment COMMENT` | Adds a description, usually the full name of the person |
| `-u` | `--uid UID` | Gives the user a specific user ID number |
| `-g` | `--gid GROUP` | Sets the main (primary) group of the user |
| `-G` | `--groups GROUPS` | Adds the user to extra groups, separated by commas |
| `-e` | `--expiredate DATE` | Disables the account on this date (format `YYYY-MM-DD`) |
| `-r` | `--system` | Creates a system account for a service, without a home directory |
| `-D` | `--defaults` | Shows or changes the default settings |

## Examples

### 1. Create a user with a home directory

```bash
sudo useradd -m -s /bin/bash alex
```

This creates the user `alex` with the home directory `/home/alex` and the Bash shell. Set a password next, so the user can log in:

```bash
sudo passwd alex
```

### 2. Check the new account

```bash
id alex
grep alex /etc/passwd
```

Example output:

```text
uid=1001(alex) gid=1001(alex) groups=1001(alex)
alex:x:1001:1001::/home/alex:/bin/bash
```

The line in `/etc/passwd` shows, separated by colons: the user name, `x` (the password is in `/etc/shadow`), the user ID, the group ID, the comment, the home directory and the shell.

### 3. Add the full name of the person

```bash
sudo useradd -m -s /bin/bash -c "Maria Lopez" maria
```

### 4. Add the user to extra groups

```bash
sudo useradd -m -s /bin/bash -G developers,docker maria
id maria
```

Example output:

```text
uid=1003(maria) gid=1003(maria) groups=1003(maria),1002(developers),999(docker)
```

The groups must already exist. Create a missing group first with `sudo groupadd developers`.

### 5. Give the user a specific user ID

```bash
sudo useradd -m -u 1500 sam
```

This is useful when the same user must have the same ID on several servers, for example to share files over the network.

### 6. Create an account that expires

```bash
sudo useradd -m -e 2027-06-30 intern
```

The account stops working after 30 June 2027. Check it with `sudo chage -l intern`.

### 7. Create a system account for a service

```bash
sudo useradd -r -s /usr/sbin/nologin myapp
```

A system account runs a program, not a person. The shell `/usr/sbin/nologin` stops anyone from logging in with it.

## Tips and common mistakes

- If the user already exists, you see `useradd: user 'alex' already exists`.
- On Debian and Ubuntu, there is also the `adduser` command. It asks you for the password and the full name and creates the home directory. Many people find it easier for creating accounts by hand. `useradd` is the better choice in scripts, because it exists on every distribution and does not ask questions.
- Do not use `-p` to set a password. It expects a password that is already encrypted, and the password can show up in your shell history. Use `passwd` after you create the user.
- If you forget `-m`, you can create the home directory later: `sudo mkdir /home/alex`, then `sudo cp -r /etc/skel/. /home/alex` and `sudo chown -R alex:alex /home/alex`.

## Try it yourself

1. Run `useradd -D` to see the default settings on your system.
2. Create a test user with `sudo useradd -m -s /bin/bash testuser` and check it with `id testuser` and `ls -la /home/testuser`.
3. Remove the test user again with `sudo userdel -r testuser`.

## Going further

- The defaults for new accounts are stored in `/etc/default/useradd` and `/etc/login.defs`. The files in `/etc/skel` are copied into every new home directory created with `-m`.
- `-k DIRECTORY` uses another directory instead of `/etc/skel`.
- `-N` does not create a group with the same name as the user. The user gets the default group instead.

## Related commands

- `passwd`: sets or changes the password of a user.
- `usermod`: changes an existing user account.
- `userdel`: deletes a user account.
- `groupadd`: creates a new group.
- `id`: shows the user ID and the groups of a user.
- `adduser`: an interactive tool for creating users on Debian and Ubuntu.
