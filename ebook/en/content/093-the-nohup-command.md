# The `nohup` command

The `nohup` command runs a command that keeps running after you log out or close the terminal.

## What it does

When you close a terminal or log out of an SSH session, the system sends the `SIGHUP` ("hang up") signal to the programs you started there. Most programs stop when they get this signal. A long job, such as a backup or a large download, would stop in the middle.

`nohup` (short for "no hang up") starts a command that ignores `SIGHUP`. The command keeps running when the terminal closes.

`nohup` also takes care of input and output:

- If the output goes to the terminal, `nohup` writes it to a file called `nohup.out` in the current directory instead. If it cannot write there, it uses `$HOME/nohup.out`.
- If error messages go to the terminal, they go to the same file.
- The command cannot read from the keyboard.

`nohup` does not put the command in the background. Add `&` at the end so you can keep using the terminal.

## Syntax

```bash
nohup COMMAND [ARGUMENTS...] [&]
```

- `COMMAND` is the program to run, with its `ARGUMENTS`.
- `&` tells the shell to run the command in the background.

`nohup` has no other options than `--help` and `--version`.

## Examples

### 1. Run a long command that survives logout

```bash
nohup ./backup.sh &
```

Example output:

```text
[1] 5120
nohup: ignoring input and appending output to 'nohup.out'
```

The shell shows the job number and the PID. The output of `backup.sh` goes to `nohup.out`. You can now log out, and the script keeps running.

### 2. Read the output

```bash
tail -f nohup.out
```

`tail -f` shows new lines as they are written. Press `Ctrl+C` to stop watching. The script keeps running.

### 3. Write the output to your own file

```bash
nohup ./backup.sh > backup.log 2>&1 &
```

`> backup.log` sends the output to `backup.log`, and `2>&1` sends the error messages to the same file. This is easier to manage than one shared `nohup.out` file.

### 4. Throw the output away

```bash
nohup ./server.sh > /dev/null 2>&1 &
```

`/dev/null` is a special file that discards everything written to it.

### 5. Run a system update over SSH

```bash
nohup sudo apt-get -y upgrade > upgrade.log 2>&1 &
```

If your SSH connection drops, the upgrade continues. On Fedora, use `sudo dnf -y upgrade`. If `sudo` asks for a password, run `sudo -v` first, so the background command does not need to ask.

### 6. Check that the command is still running

After you log in again, find the process:

```bash
pgrep -a backup.sh
```

Example output:

```text
5120 /bin/bash ./backup.sh
```

## Tips and common mistakes

- Without `&`, the command runs in the foreground and your terminal is busy until it ends.
- `nohup` appends to `nohup.out`, so the file grows each time you use it. Delete it from time to time, or use your own log file.
- `nohup` protects against `SIGHUP` only. You can still stop the command with `kill PID`.
- You cannot come back to a `nohup` command and type into it. If you need to see and use the program again later, use `screen` or `tmux`.

## Try it yourself

1. Run `nohup sleep 120 &` and look at the PID that the shell prints.
2. Close the terminal, open a new one, and run `pgrep -a sleep`. The `sleep` process is still there.
3. Run `nohup echo hello` and then `cat nohup.out`.

## Going further

- If you already started a command without `nohup`, press `Ctrl+Z` to pause it, run `bg` to continue it in the background, and then `disown -h %1` so the shell does not send it `SIGHUP`.
- For services that must always run, create a systemd service instead. systemd starts the program at boot and restarts it if it fails.

## Related commands

- `screen` and `tmux`: keep whole terminal sessions running, and you can attach to them again.
- `jobs`, `bg` and `fg`: manage background jobs in the shell.
- `disown`: removes a job from the shell's job list.
- `kill`: sends a signal to a process.
- `tail`: shows the end of a file, for example `nohup.out`.
