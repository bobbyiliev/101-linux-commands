# The `wait` command

The `wait` command pauses the shell until background jobs finish, and returns their exit status.

## What it does

When you add `&` to the end of a command, the shell starts it in the background and goes on to the next command at once. This lets you run several tasks at the same time. `wait` is how you tell the shell to stop and wait until those tasks are done before it continues.

`wait` is most useful in shell scripts. For example, a script can start three downloads in the background, run `wait`, and then process the downloaded files once all three are complete.

With no argument, `wait` waits for all background jobs of the current shell and returns `0`. With a process ID (PID) or a job number, it waits for that job only and returns its exit status (`0` for success, another number for an error). `wait` is built into the shell, and it can only wait for jobs that this shell started.

## Syntax

```bash
wait [OPTIONS] [ID...]
```

- `OPTIONS` change how `wait` works, for example `-n` to wait for only one job.
- `ID` is a process ID, such as `4821`, or a job spec, such as `%1`. If you leave it out, `wait` waits for all background jobs.

The special variable `$!` holds the process ID of the last command you started in the background. Save it in a variable to wait for that job later.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-n` | | Waits until any one job finishes, and returns its exit status |
| `-p` | | With `-n`, stores the ID of the job that finished in a variable |
| `-f` | | Waits until the job ends, not only until it changes state (needs job control) |

## Examples

### 1. Wait for all background jobs

Create a script named `wait-all.sh`:

```bash
#!/bin/bash
echo "Starting three tasks..."
sleep 3 &
sleep 1 &
sleep 2 &
wait
echo "All tasks are done."
```

Run it:

```bash
bash wait-all.sh
```

Example output:

```text
Starting three tasks...
All tasks are done.
```

The second line appears after about 3 seconds, when the slowest task is done. The three tasks run at the same time, so the script takes 3 seconds instead of 6.

### 2. Wait for one process and check its result

```bash
#!/bin/bash
tar -czf backup.tar.gz Documents &
backup_pid=$!

echo "Backup is running with PID $backup_pid"
wait "$backup_pid"
echo "Backup finished with status $?"
```

Example output:

```text
Backup is running with PID 4821
Backup finished with status 0
```

`$?` holds the exit status of the last command, here `wait`. Because `wait` returns the status of the job, `0` means that `tar` was successful.

### 3. Wait for a job by its job number

In an interactive shell, you can use the job numbers that `jobs` shows.

```bash
sleep 10 &
wait %1
```

Example output:

```text
[1] 5120
[1]+  Done                    sleep 10
```

The prompt comes back when the job is done.

### 4. React when the first job finishes

`wait -n` returns as soon as any one job is done. With `-p`, it also tells you which one.

```bash
#!/bin/bash
sleep 3 &
sleep 1 &
wait -n -p done_pid
echo "First job finished: PID $done_pid, status $?"
wait
```

Example output:

```text
First job finished: PID 4822, status 0
```

The last `wait` makes sure the script does not exit before the other job is done.

### 5. Stop the script if any task failed

`wait` with one ID returns that job's status, so you can check each task.

```bash
#!/bin/bash
./build-frontend.sh & pid1=$!
./build-backend.sh & pid2=$!

failed=0
wait "$pid1" || failed=1
wait "$pid2" || failed=1

if [ "$failed" -ne 0 ]; then
    echo "A build failed."
    exit 1
fi
echo "Both builds succeeded."
```

## Tips and common mistakes

- `wait` with no ID always returns `0`, even if a job failed. To check for errors, wait for each process ID on its own, as in example 5.
- `wait` only works for children of the current shell. For any other process, Bash reports `wait: pid 99999 is not a child of this shell` and returns `127`.
- Save `$!` right after the `&` command. The next background command replaces its value.
- Commands in a pipeline that ends with `&` count as one job. `$!` holds the PID of the last command in that pipeline.
- Do not start too many background jobs at once, for example inside a loop over thousands of files. Each one uses memory and CPU time.
- `wait -p` needs Bash 5.1 or newer. Run `bash --version` to check your version.

## Try it yourself

1. In your terminal, run `sleep 5 &` and then `wait`. The prompt comes back after about 5 seconds.
2. Run `(sleep 2; exit 3) &` and then `wait $!; echo $?`. The output is `3`, the exit status of the background job.
3. Save example 1 as `wait-all.sh` and time it with `time bash wait-all.sh`. It takes about 3 seconds, not 6.

## Going further

- `xargs -P 4` and GNU `parallel` run many tasks with a limit on how many run at once.
- In a script, `trap 'kill $(jobs -p)' EXIT` ends all background jobs when the script exits early.

## Related commands

- `jobs`: lists the jobs of the current shell.
- `bg`: continues a stopped job in the background.
- `fg`: brings a job to the foreground.
- `kill`: sends a signal to a job or process.
- `sleep`: pauses for a number of seconds. It is useful for testing `wait`.
