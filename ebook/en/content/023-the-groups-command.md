# The `groups` command

The `groups` command shows the groups that a user belongs to.

## What it does

Linux uses groups to give the same rights to several users. For example, members of the group `sudo` can run commands as administrator, and members of the group `docker` can use Docker. Each user has one main group (the primary group, usually with the same name as the user) and can be in any number of extra groups (supplementary groups).

Run `groups` with no arguments to see your own groups. Give one or more user names to see the groups of those users.

The groups of your current session are set when you log in. If someone adds you to a new group, `groups` with no arguments does not show it until you log out and log in again.

## Syntax

```bash
groups [USERNAME...]
```

- `USERNAME` is the user whose groups you want to see. You can give several names. If you leave it out, `groups` shows the groups of your current session.

`groups` has no other options than `--help` and `--version`.

## Examples

### 1. Show your own groups

```bash
groups
```

Example output:

```text
alex adm cdrom sudo dip plugdev users lpadmin
```

The first group is usually your primary group. Here `alex` is in the group `sudo`, so the user can run administrator commands with `sudo`.

### 2. Show the groups of another user

```bash
groups maria
```

Example output:

```text
maria : maria developers
```

When you give a user name, the output starts with the name and a colon.

### 3. Show the groups of several users

```bash
groups alex maria root
```

Example output:

```text
alex : alex adm cdrom sudo dip plugdev users lpadmin
maria : maria developers
root : root
```

### 4. Check whether a user is in a group

```bash
groups alex | grep -w docker
```

If the output is empty, `alex` is not in the group `docker`.

### 5. See a new group after you were added to it

After `sudo usermod -aG docker alex`, compare these two commands:

```bash
groups
groups alex
```

Example output:

```text
alex adm cdrom sudo dip plugdev users lpadmin
alex : alex adm cdrom sudo dip plugdev users lpadmin docker
```

`groups alex` reads the group list from the system files and already shows `docker`. `groups` with no name shows your current session, which does not have the new group yet. Log out and log in again to get it.

## Tips and common mistakes

- "Permission denied" after you were added to a group usually means your session does not have the new group yet. Log out and log in again, or run `newgrp GROUPNAME` to start a new shell with that group.
- `groups` shows only names. Use `id` to see the group ID numbers as well.
- Run `getent group GROUPNAME` to see all members of one group.

## Try it yourself

1. Run `groups` and count how many groups you are in.
2. Run `id` and compare its output with the output of `groups`.
3. Run `getent group sudo` (or `getent group wheel` on Fedora) to see who can use `sudo` on your system.

## Related commands

- `id`: shows the user ID, the group ID and all groups with their numbers.
- `usermod`: adds a user to groups with `usermod -aG`.
- `groupadd`: creates a new group.
- `newgrp`: starts a shell with another group as the current group.
- `getent`: shows entries from the user and group databases, for example `getent group docker`.
