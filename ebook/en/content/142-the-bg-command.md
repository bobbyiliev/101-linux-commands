# The `bg` command

The `bg` command continues a stopped job in the background, so it keeps running while you use the terminal.

## What it does

When a command runs in the foreground, your terminal is busy until it finishes. If you press `Ctrl+Z`, the shell stops (pauses) the command and gives you the prompt back. The command is now a stopped job. `bg` tells it to continue, but in the background, as if you had started it with `&` at the end.

Use `bg` when you start a long command and then notice that you want your terminal back, for example a large copy or a backup script. You do not have to cancel it and start again.

With no argument, `bg` continues the current job (the one marked with `+` in the output of `jobs`). `bg` is built into the shell, and it works only in an interactive shell with job control, which is the normal case in a terminal.

## Syntax

```bash
bg [JOBSPEC...]
```

- `JOBSPEC` is the job to continue, such as `%1`. If you leave it out, `bg` uses the current job. You can give several jobs at once.

Common ways to name a job are `%1` (job number 1), `%%` (the current job), `%-` (the previous job) and `%cp` (the job whose command starts with `cp`). The `jobs` chapter explains these in more detail.

## Examples

### 1. Move a stopped command to the background

Start a long command, then press `Ctrl+Z`.

```bash
sleep 300
```

Example output:

```text
^Z
[1]+  Stopped                 sleep 300
```

Now continue it in the background:

```bash
bg
```

Example output:

```text
[1]+ sleep 300 &
```

`bg` prints the command with `&` at the end to show that it runs in the background now.

### 2. Check the state with jobs

```bash
jobs
```

Example output:

```text
[1]+  Running                 sleep 300 &
```

The job is `Running` again, and your prompt is free for other commands.

### 3. Continue a specific job

If you have several stopped jobs, give the job number.

```bash
jobs
bg %2
```

Example output:

```text
[1]-  Stopped                 sleep 300
[2]+  Stopped                 sleep 200
[2]+ sleep 200 &
```

### 4. Continue several jobs at once

```bash
bg %1 %2
```

### 5. Continue a job by its command name

```bash
bg %sleep
```

If more than one job starts with `sleep`, Bash reports `ambiguous job spec`. Use the job number instead.

### 6. Keep a long copy running and save its output

A background job still writes to your terminal. When you know a command will take long, redirect its output from the start, then stop it and continue it in the background if you need the terminal.

```bash
cp -r ~/Videos /mnt/backup/ > copy.log 2>&1
```

Press `Ctrl+Z`, then run `bg`. When the copy is done, the shell prints a line such as `[1]+  Done` before your next prompt.

## Tips and common mistakes

- `bg` works only on stopped jobs. If the job already runs in the background, Bash reports `job 1 already in background`.
- A background job cannot read from the keyboard. If it tries, the shell stops it again and `jobs` shows it as `Stopped (tty input)`. Bring it back with `fg` to answer it.
- Programs that use the full screen, such as `vim`, `nano` or `top`, do not work in the background. Use `fg` to return to them.
- Background jobs usually end when you close the terminal. To keep a job running after you log out, run `disown %1` after `bg`, or start the command with `nohup` next time.
- If you start a command with `&`, you do not need `bg`. `bg` is for commands that you started in the foreground and then stopped.
- In a script, there is no job control. `bg` fails with `no job control`.

## Try it yourself

1. Run `sleep 200`, press `Ctrl+Z`, then run `jobs` to see that it is `Stopped`.
2. Run `bg` and then `jobs` again. The job is now `Running`.
3. Start `sleep 100`, stop it with `Ctrl+Z`, and continue it with `bg %2`. End both jobs with `kill %1 %2`.

## Going further

- `kill -CONT %1` also continues a stopped job, but it does not update the shell's idea of where the job runs. `bg` is the clearer choice.
- Terminal multiplexers such as `tmux` and `screen` let you leave whole terminal sessions running and come back to them later, even after you log out.

## Related commands

- `fg`: brings a job to the foreground.
- `jobs`: lists the jobs of the current shell.
- `wait`: waits until background jobs are finished.
- `kill`: sends a signal to a job, for example to end it.
- `disown`: removes a job from the job list, so it keeps running after you log out.
- `nohup`: starts a command that keeps running after you log out.
