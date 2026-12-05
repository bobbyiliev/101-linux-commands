# The `fg` command

The `fg` command brings a background or stopped job to the foreground, so it uses your terminal again.

## What it does

A job in the foreground uses your terminal: it gets what you type, and you wait for it to finish before you get the prompt back. A job in the background, or a job you stopped with `Ctrl+Z`, does not get your keyboard input. `fg` (foreground) moves such a job back to the front. If the job was stopped, `fg` also continues it.

A common use is to pause an editor or a program with `Ctrl+Z`, run a few other commands, and then return to it with `fg`. You can also use `fg` to watch a background job, or to stop it with `Ctrl+C`.

With no argument, `fg` uses the current job (the one marked with `+` in the output of `jobs`). `fg` is built into the shell, and it works only in an interactive shell with job control, which is the normal case in a terminal.

## Syntax

```bash
fg [JOBSPEC]
```

- `JOBSPEC` is the job to bring to the foreground, such as `%1`. If you leave it out, `fg` uses the current job.

Common ways to name a job are `%1` (job number 1), `%%` (the current job), `%-` (the previous job), `%vim` (the job whose command starts with `vim`) and `%?notes` (the job whose command contains `notes`). The `jobs` chapter explains these in more detail.

## Examples

### 1. Return to a stopped editor

Open a file in `vim`, then press `Ctrl+Z` to stop the editor.

```bash
vim notes.txt
```

Example output:

```text
[1]+  Stopped                 vim notes.txt
```

Run other commands, then go back to the editor:

```bash
fg
```

Example output:

```text
vim notes.txt
```

`fg` prints the command, and `vim` opens again exactly where you left it.

### 2. Bring a background job to the foreground

```bash
sleep 300 &
fg
```

Example output:

```text
[1] 5120
sleep 300
```

`fg` prints the command it brings to the foreground. Your terminal now waits for `sleep 300` to finish. Press `Ctrl+C` to end it, or `Ctrl+Z` to stop it again.

### 3. Choose a job by number

```bash
jobs
fg %1
```

Example output:

```text
[1]-  Stopped                 vim config.yaml
[2]+  Stopped                 less /var/log/syslog
vim config.yaml
```

Without `%1`, `fg` would bring back job `2`, because it is the current job.

### 4. Choose a job by name

```bash
fg %vim
fg %?syslog
```

`%vim` picks the job whose command starts with `vim`. `%?syslog` picks the job whose command contains `syslog`.

### 5. Switch between two jobs

`%-` is the previous job. Use it to go back and forth between two stopped programs.

```bash
fg %-
```

Each time you press `Ctrl+Z` and run `fg %-`, you switch to the other job.

## Tips and common mistakes

- If there are no jobs, Bash reports `fg: current: no such job`. If the job number does not exist, it reports `fg: %3: no such job`. Run `jobs` to see the valid numbers.
- `Ctrl+Z` only stops a program. It still uses memory and keeps its files open. Bring it back with `fg` and quit it properly when you are done.
- `fg` waits until the job finishes. If you brought a long job to the front by mistake, press `Ctrl+Z` and then run `bg` to send it back.
- Job numbers belong to one shell. You cannot use `fg` to take over a job that runs in another terminal.
- In a script, there is no job control. `fg` fails with `no job control`.

## Try it yourself

1. Run `less /etc/passwd`, press `Ctrl+Z`, and run `ls` to see that you have your prompt back.
2. Run `fg` to return to `less`, then press `q` to quit it.
3. Run `sleep 60 &` and `sleep 120 &`, then use `fg %1` to bring the first one to the front. Press `Ctrl+C` to end it, and end the other one with `kill %2`.

## Going further

- `%1` on its own works as a short form of `fg %1` in Bash. `%1 &` is a short form of `bg %1`.
- Terminal multiplexers such as `tmux` and `screen` let you keep several programs open in windows and switch between them, even after you log out.

## Related commands

- `bg`: continues a stopped job in the background.
- `jobs`: lists the jobs of the current shell.
- `wait`: waits until background jobs are finished.
- `kill`: sends a signal to a job, for example to end it.
- `disown`: removes a job from the job list.
