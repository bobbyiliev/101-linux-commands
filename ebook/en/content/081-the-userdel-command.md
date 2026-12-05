# The `userdel` command

The `userdel` command deletes a user account from a Linux system.

## What it does

`userdel` removes a user from the system files, such as `/etc/passwd`, `/etc/shadow` and `/etc/group`. After that, nobody can log in with this account. If the user had a group with the same name and no other members, `userdel` removes that group too.

By default, `userdel` keeps the user's home directory (the personal folder, such as `/home/alex`) and all files in it. Add `-r` to delete the home directory and the user's mail as well.

You need root rights, so you run it with `sudo`.

## Syntax

```bash
sudo userdel [OPTIONS] USERNAME
```

- `OPTIONS` change what is deleted, for example `-r` to also delete the home directory.
- `USERNAME` is the login name of the account to delete.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-r` | `--remove` | Also deletes the home directory and the mail spool (the file that stores the user's local mail) |
| `-f` | `--force` | Deletes the account even if the user is still logged in. With `-r`, also deletes the home directory even if another user uses it |
| `-Z` | `--selinux-user` | Removes the SELinux user mapping of the account |

## Examples

### 1. Delete a user and keep the files

```bash
sudo userdel sam
```

The account is gone, but `/home/sam` is still there. The files in it now show a number instead of a user name in `ls -l`, because the user ID no longer has a name.

### 2. Delete a user and the home directory

```bash
sudo userdel -r sam
```

Example output:

```text
userdel: sam mail spool (/var/mail/sam) not found
```

This message only means that the user had no local mail. The account and the home directory are deleted.

### 3. Check that the user is gone

```bash
id sam
```

Example output:

```text
id: 'sam': no such user
```

### 4. Delete a user who is still logged in

If the user is logged in or has programs running, `userdel` usually stops with a message such as `userdel: user sam is currently used by process 2817`. First check what the user is running:

```bash
ps -u sam
```

Stop the user's programs, then delete the account. If you are sure, you can force it:

```bash
sudo userdel -f sam
```

### 5. Back up the home directory before you delete it

```bash
sudo tar -czf /root/sam-home.tar.gz /home/sam
sudo userdel -r sam
```

The archive keeps a copy of the files in case you need them later.

## Tips and common mistakes

- `userdel -r` cannot be undone. Make a backup first if the files might still be needed.
- `-r` deletes only the home directory and the mail spool. Files the user owns in other places, such as `/tmp` or `/srv`, stay on the system. Find them with `sudo find / -user sam` before you delete the account.
- If you want to stop a user from logging in for a while, lock the account instead: `sudo usermod -L sam`. You can unlock it later with `sudo usermod -U sam`.
- Do not delete system accounts such as `www-data` or `mysql`. Programs need them to run.
- On Debian and Ubuntu, `deluser` is a friendlier tool that does the same job. `deluser --remove-home sam` is the same as `userdel -r sam`.

## Try it yourself

1. Create a test user with `sudo useradd -m testuser`.
2. Delete it with `sudo userdel -r testuser`.
3. Run `id testuser` and `ls /home` to check that the account and its home directory are gone.

## Related commands

- `useradd`: creates a new user account.
- `usermod`: changes a user account, for example to lock it.
- `groupdel`: deletes a group.
- `passwd`: sets or locks the password of a user.
- `deluser`: deletes users on Debian and Ubuntu, with simpler options.
