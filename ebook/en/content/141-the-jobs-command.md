# The `jobs` command

The `jobs` command lists the jobs that you started from the current shell, with their job numbers and states.

## What it does

A job is a command that you started from your shell (the program that reads your commands, such as Bash). A job can run in the foreground, where it uses your terminal and you wait for it to finish. It can also run in the background, where it keeps working while you type other commands. You start a job in the background by adding `&` at the end of the command.

`jobs` shows each job of the current shell with a job number in square brackets, such as `[1]`, its state (`Running`, `Stopped`, `Done` or `Terminated`) and the command. You use the job number with `fg`, `bg`, `kill` and `wait`, written with a percent sign: `%1`.

`jobs` is built into the shell. It only knows about jobs from the shell you run it in. Jobs from another terminal window do not appear. To see all processes on the system, use `ps` instead.

## Syntax

```bash
jobs [OPTIONS] [JOBSPEC...]
```

- `OPTIONS` choose which jobs are shown and how.
- `JOBSPEC` is a job to show, such as `%1`. If you leave it out, all jobs are shown.

You can refer to a job in these ways (this works the same in `fg`, `bg`, `kill` and `wait`):

- `%1`, `%2`: the job with that number.
- `%%` or `%+`: the current job, marked with `+` in the list. It is the job that `fg` and `bg` use by default.
- `%-`: the previous job, marked with `-`.
- `%sleep`: the job whose command starts with `sleep`.
- `%?log`: the job whose command contains `log`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-l` | | Also shows the process ID (PID) of each job |
| `-p` | | Shows only the process IDs |
| `-r` | | Shows only running jobs |
| `-s` | | Shows only stopped jobs |
| `-n` | | Shows only jobs whose state changed since the last report |

## Examples

### 1. Start background jobs and list them

```bash
sleep 300 &
sleep 200 &
jobs
```

Example output:

```text
[1]-  Running                 sleep 300 &
[2]+  Running                 sleep 200 &
```

Job `2` has a `+`, so it is the current job. Job `1` has a `-`, so it is the previous job.

### 2. Stop a job and see it in the list

Run a command in the foreground and press `Ctrl+Z`. This stops (pauses) the job and gives you the prompt back.

```bash
sleep 100
```

Example output:

```text
^Z
[3]+  Stopped                 sleep 100
```

Run `jobs` again, and job `3` is listed as `Stopped`. A stopped job does nothing until you continue it with `fg` or `bg`.

### 3. Show the process IDs

```bash
jobs -l
```

Example output:

```text
[1]   4821 Running                 sleep 300 &
[2]-  4822 Running                 sleep 200 &
[3]+  4830 Stopped                 sleep 100
```

The process ID is the number that commands such as `ps`, `top` and `kill` use.

### 4. Show only stopped or only running jobs

```bash
jobs -s
jobs -r
```

### 5. Show one job

```bash
jobs %1
```

Example output:

```text
[1]   Running                 sleep 300 &
```

### 6. End a job

Use `kill` with the job number.

```bash
kill %1
jobs
```

Example output:

```text
[1]   Terminated              sleep 300
[2]-  Running                 sleep 200 &
[3]+  Stopped                 sleep 100
```

The shell reports a finished job once, then removes it from the list.

## Tips and common mistakes

- Job numbers belong to one shell. `%1` in one terminal and `%1` in another terminal are different jobs.
- `Ctrl+Z` only pauses a job. A stopped job still exists and keeps its memory. To end it, use `fg` and then `Ctrl+C`, or run `kill %N`.
- If you try to close the shell while jobs are stopped, Bash prints `There are stopped jobs.` and stays open. Type `exit` a second time to close it anyway, which ends those jobs.
- Background jobs still print their output to your terminal. Redirect it to a file to keep the terminal clean, for example `./backup.sh > backup.log 2>&1 &`.
- When you close the terminal, the shell usually ends its jobs. To keep a job running after you log out, start it with `nohup`, or remove it from the job list with `disown`.

## Try it yourself

1. Start `sleep 120 &` and `sleep 60 &`, then run `jobs`. Find the current job (marked with `+`).
2. Run `sleep 90`, press `Ctrl+Z`, and run `jobs -l` to see the stopped job and its process ID.
3. Use `kill %1 %2 %3` to end all three jobs, then run `jobs` until the list is empty.

## Going further

- `kill $(jobs -p)` ends all jobs of the current shell.
- `disown %1` removes job 1 from the job list, so the shell does not end it when you log out.
- `jobs -x COMMAND` runs a command after replacing job specs such as `%1` with process IDs, for example `jobs -x echo %1`.
- In a script, job control is off by default. `jobs` still lists background jobs, but you cannot use `fg` or `bg` there. Use `wait` instead.

## Related commands

- `fg`: brings a job to the foreground.
- `bg`: continues a stopped job in the background.
- `wait`: waits until background jobs are finished.
- `kill`: sends a signal to a job or process, for example to end it.
- `ps`: lists all processes, not only the jobs of your shell.
- `nohup`: runs a command that keeps running after you log out.
