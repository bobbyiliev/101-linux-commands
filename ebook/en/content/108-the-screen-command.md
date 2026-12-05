# The `screen` command

The `screen` command runs terminal sessions that keep running after you disconnect, so you can attach to them again later.

## What it does

When you work on a server over SSH and the connection drops, the programs you started usually stop. `screen` prevents this. It starts a session that runs on the server, independent of your connection. You can detach from the session (leave it running in the background), log out, log in again later and reattach to it. Everything is still there, including the output on the screen.

A session can hold several windows. Each window is a separate shell, like a tab in a terminal program. You can also split the screen into regions to see two windows at the same time.

You control `screen` with key combinations that start with `Ctrl+a`. Press `Ctrl` and `a` together, release them, and then press the next key. For example, `Ctrl+a d` means: press `Ctrl+a`, then press `d`.

These are the keys you use most often:

| Keys | What it does |
|:---|:---|
| `Ctrl+a d` | Detaches from the session. It keeps running |
| `Ctrl+a c` | Creates a new window with a shell |
| `Ctrl+a n` / `Ctrl+a p` | Goes to the next / previous window |
| `Ctrl+a 0` to `Ctrl+a 9` | Goes to the window with this number |
| `Ctrl+a "` | Shows a list of all windows |
| `Ctrl+a A` | Renames the current window |
| `Ctrl+a k` | Closes the current window |
| `Ctrl+a S` | Splits the screen into a top and a bottom region |
| `Ctrl+a Tab` | Moves to the next region |
| `Ctrl+a X` | Closes the current region |
| `Ctrl+a Q` | Closes all regions except the current one |
| `Ctrl+a ?` | Shows the help screen with all keys |

To split the screen into a left and a right region, press `Ctrl+a` and then the pipe key (`|`).

`screen` is not always installed. Install it with:

```bash
sudo apt install screen      # Ubuntu and Debian
sudo dnf install screen      # Fedora
```

## Syntax

```bash
screen [OPTIONS] [COMMAND [ARGUMENTS...]]
```

- `OPTIONS` choose what to do, for example start a named session or reattach to one.
- `COMMAND` is a program to run in the new session. If you leave it out, `screen` starts your shell.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-S NAME` | | Starts a new session with the name `NAME` |
| `-ls` | | Lists your sessions. `-list` does the same |
| `-r [SESSION]` | | Reattaches to a detached session |
| `-d [SESSION]` | | Detaches a session that is attached somewhere else |
| `-d -r [SESSION]` | | Detaches the session if needed and then reattaches it here |
| `-x [SESSION]` | | Attaches to a session that is already attached somewhere else, so you share it |
| `-R` | | Reattaches to a session if there is one, or starts a new one |
| `-dm` | | Starts a new session that is detached from the start |
| `-X COMMAND` | | Sends a command to a running session, for example `quit` |

## Examples

### 1. Start a named session

```bash
screen -S backup
```

A new shell opens inside `screen`. Give each session a name, so you can find it later.

### 2. Detach and leave it running

Start a long job in the session, for example:

```bash
./backup.sh
```

Then press `Ctrl+a d`. You are back in your normal shell and see:

```text
[detached from 18787.backup]
```

You can now log out. The backup keeps running.

### 3. List your sessions

```bash
screen -ls
```

Example output:

```text
There are screens on:
	18787.backup	(12/05/2026 10:15:22 AM)	(Detached)
	15454.logs	(12/05/2026 09:02:10 AM)	(Detached)
2 Sockets in /run/screen/S-alex.
```

Each session has an ID made of the PID and the name, for example `18787.backup`.

### 4. Reattach to a session

```bash
screen -r backup
```

You can also use the PID (`screen -r 18787`) or the full ID. If you have only one detached session, `screen -r` is enough.

### 5. Take over a session that is still attached

If your connection dropped, the session may still show as `(Attached)`. Detach it from the old connection and attach it here:

```bash
screen -d -r backup
```

### 6. Start a command in a detached session

```bash
screen -dmS download wget https://example.com/big-file.iso
```

The download runs in a new session called `download`. You do not see it, but you can attach to it with `screen -r download`. The session closes when the command ends.

### 7. Close a session

Inside the session, type `exit` in every window. The session ends when its last window closes. From outside, you can end a session with:

```bash
screen -S backup -X quit
```

## Tips and common mistakes

- `Ctrl+a` is taken by `screen`. To send `Ctrl+a` to the program inside (for example to move to the start of the line in bash), press `Ctrl+a a`.
- `There is no screen to be resumed` means there is no detached session with that name. Run `screen -ls` to see the names.
- Closing the terminal window does not end a `screen` session. It stays detached until you reattach or quit it.
- To scroll back in `screen`, press `Ctrl+a Esc` to enter copy mode. Use the arrow keys or `Page Up`, and press `Esc` to leave.
- `tmux` does the same job and is newer. Some systems have only one of them installed.

## Try it yourself

1. Start a session with `screen -S test` and run `top` in it.
2. Press `Ctrl+a d` to detach, then run `screen -ls`.
3. Reattach with `screen -r test`, quit `top` with `q`, and type `exit` to end the session.

## Going further

- `screen -L` writes everything that appears in the window to a log file called `screenlog.0`.
- You can set default options, such as a status line at the bottom, in the file `~/.screenrc`.
- `screen /dev/ttyUSB0 115200` connects to a serial device, for example a router console, at 115200 baud.

## Related commands

- `tmux`: another terminal multiplexer with similar features.
- `nohup`: keeps one command running after logout.
- `ssh`: connects to a remote server, where `screen` is often used.
- `jobs`, `bg` and `fg`: manage background jobs in the shell.
