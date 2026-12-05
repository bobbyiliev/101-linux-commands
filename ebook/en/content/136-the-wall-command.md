# The `wall` command

The `wall` command sends a message to the terminals of all users who are logged in.

## What it does

The name `wall` is short for "write all". Administrators use it to warn everyone on a server at once, for example before a restart or planned maintenance. The message appears in every open terminal session, together with a banner that shows who sent it and when.

You can give the message on the command line, read it from a file, or type it after you run `wall`. When you type it, press `Ctrl+D` on an empty line to send it.

Users can block messages in their terminal with `mesg n`. Messages from root still reach them, so administrators usually run `wall` with `sudo`. Messages do not appear in graphical programs, only in terminals.

## Syntax

```bash
wall [OPTIONS] [MESSAGE | FILE]
```

- `OPTIONS` change how the message is sent.
- `MESSAGE` is the text to send. Put it in quotes.
- `FILE` is a file that contains the message. If you give neither a message nor a file, `wall` reads the message from standard input (what you type, or the output of another command).

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-n` | `--nobanner` | Sends the message without the banner line. Works only for root |
| `-g GROUP` | `--group GROUP` | Sends the message only to members of this group |
| `-t SECONDS` | `--timeout SECONDS` | Stops trying to write to a terminal after this many seconds |

## Examples

### 1. Send a message to everyone

```bash
sudo wall "The server restarts at 22:00. Please save your work."
```

Every logged-in user sees this in their terminal:

```text
Broadcast message from root@server (pts/0) (Sat Dec  5 10:33:27 2026)

The server restarts at 22:00. Please save your work.
```

The banner shows the sender, the host name, the terminal of the sender, and the time.

### 2. Type a message with several lines

```bash
sudo wall
```

Then type the message and press `Ctrl+D` on a new line to send it:

```text
The server is back online.
All services are running normally.
```

### 3. Send the contents of a file

Write the message in a file first, for example `message.txt`:

```text
System maintenance starts at 22:00.
Connections may drop for about 10 minutes.
```

Then send it:

```bash
sudo wall < message.txt
```

### 4. Send a message to one group only

```bash
sudo wall -g developers "The test database is down until 15:00."
```

Only users in the group `developers` get the message.

### 5. Send the output of another command

```bash
df -h / | sudo wall
```

All users see the disk usage of the root file system.

## Tips and common mistakes

- If some users do not get your message, they may have turned messages off with `mesg n`. Run `wall` with `sudo` to reach them anyway.
- To check whether your own terminal accepts messages, run `mesg`. It prints `is y` or `is n`.
- To send a message to one user only, use `write USERNAME`.
- Commands such as `shutdown` send their own warning to all users, so you do not need `wall` before a planned shutdown with a delay, for example `sudo shutdown -r +10`.

## Try it yourself

1. Open two terminal windows. In the first one, run `wall "Hello from the first terminal"`. Look at the second window.
2. In the second window, run `mesg n`, then send another message without `sudo`. Check whether it arrives.
3. Run `mesg y` to allow messages again.

## Related commands

- `write`: sends a message to one user.
- `mesg`: allows or blocks messages to your terminal.
- `who`: shows who is logged in and would get the message.
- `shutdown`: shuts down or restarts the system and warns users.
