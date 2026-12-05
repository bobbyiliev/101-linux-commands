# The `finger` command

The `finger` command shows information about the users of a system, such as their full name, home directory, shell and login times.

## What it does

`finger` reads user information from the system files `/etc/passwd`, `/var/run/utmp` and `/var/log/wtmp`. For each user, it can show the login name, the full name, the home directory, the login shell, when and where the user is logged in, how long they have been idle, and whether they have new mail.

Run `finger` with no arguments to see a short list of the users who are logged in now. Give a user name to see a longer report about that user.

`finger` also prints the contents of the files `~/.plan` and `~/.project` from the user's home directory, if they exist. Users used to write their current work or contact details in these files.

`finger` is often not installed by default. On Debian and Ubuntu, install it with `sudo apt install finger`. Some distributions no longer include it. The `pinky` command from GNU coreutils shows similar information and is installed on most systems.

## Syntax

```bash
finger [OPTIONS] [USERNAME...]
```

- `OPTIONS` choose the output format.
- `USERNAME` is the user to show. `finger` also matches first and last names, so `finger smith` finds the user whose full name is "Alex Smith". If you leave it out, `finger` lists the logged-in users.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-s` | | Shows the short format, one line per session |
| `-l` | | Shows the long format, with home directory, shell and plan |
| `-m` | | Matches only login names, not real names |
| `-p` | | Does not show the `.plan` and `.project` files in the long format |

## Examples

### 1. Show details about a user

```bash
finger alex
```

Example output:

```text
Login: alex                             Name: Alex Smith
Directory: /home/alex                   Shell: /bin/bash
On since Sat Dec  5 09:30 (UTC) on pts/0 from 192.168.1.20
   2 minutes 10 seconds idle
No mail.
No Plan.
```

The report shows the full name, the home directory and the shell. The `On since` line shows when the user logged in, on which terminal, and from which computer.

### 2. Show the users who are logged in

```bash
finger
```

Example output:

```text
Login     Name         Tty      Idle  Login Time   Office     Office Phone
alex      Alex Smith  *pts/0          Dec  5 10:33
```

If nobody is logged in, `finger` prints `No one logged on.` instead. A `*` before the terminal means the user does not accept messages from `write` or `wall`.

### 3. Use the short format for one user

```bash
finger -s alex
```

The output has the same columns as example 2, but only for `alex`.

### 4. Search by real name

```bash
finger smith
```

`finger` shows every user whose first or last name is `Smith`. To match only login names, add `-m`:

```bash
finger -m smith
```

Example output:

```text
finger: smith: no such user.
```

### 5. Show a plan file

Write a short note in the file `.plan` in your home directory:

```bash
echo "Working on the backup scripts this week." > ~/.plan
finger alex
```

Example output:

```text
Login: alex                             Name: Alex Smith
Directory: /home/alex                   Shell: /bin/bash
Never logged in.
No mail.
Plan:
Working on the backup scripts this week.
```

Other users can read the file only if they have permission to read your home directory and the file.

## Tips and common mistakes

- If you see `command not found`, install the `finger` package or use `pinky` instead.
- `finger` shows login times, home directories and idle times to every user on the system. On shared servers, some administrators remove it for privacy.
- Remote queries such as `finger alex@example.com` need a finger server on the other computer. Finger servers are disabled or not installed on almost all modern systems, because they show user information to anyone on the network.
- The full name, office and phone number come from the comment field in `/etc/passwd`. Change them with `chfn` or `sudo usermod -c`.

## Try it yourself

1. Run `finger $USER` (or `pinky -l $USER` if `finger` is not installed) to see your own details.
2. Create a `~/.plan` file and run `finger $USER` again.
3. Change your full name with `chfn` and check the result with `finger $USER`.

## Related commands

- `pinky`: a smaller version of `finger` from GNU coreutils.
- `who`: shows who is logged in.
- `w`: shows who is logged in and what they are running.
- `id`: shows the user ID and groups of a user.
- `chfn`: changes your full name and other contact details.
