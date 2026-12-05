# The `time` command

The `time` command runs another command and then shows how long it took.

## What it does

Put `time` in front of any command. The command runs as usual, and when it finishes, `time` prints three values:

- `real`: the time that passed on the clock from start to end (also called wall-clock time).
- `user`: the CPU time the command used for its own work.
- `sys`: the CPU time the kernel used for the command, for example to read files or use the network.

Use `time` to find out how long a script, a build or a backup takes, or to compare two ways of doing the same job.

There are two versions of `time`. In Bash and Zsh, `time` is a keyword built into the shell, and that is the one you get when you type `time`. There is also a separate program, GNU time, at `/usr/bin/time`. It can show more details, such as memory use. On some systems you need to install it first: `sudo apt install time` on Ubuntu and Debian, or `sudo dnf install time` on Fedora and RHEL.

## Syntax

```bash
time [-p] COMMAND [ARGUMENTS]
/usr/bin/time [OPTIONS] COMMAND [ARGUMENTS]
```

- `COMMAND` is the command to measure, with its own `ARGUMENTS`.
- `OPTIONS` are options of GNU time. The shell keyword only knows `-p`.

## Common options

Only `-p` works with the shell keyword. The other options work only with `/usr/bin/time`.

| Option | Long form | What it does |
|:---|:---|:---|
| `-p` | `--portability` | Prints the result in the standard POSIX format, in seconds |
| `-v` | `--verbose` | Prints many details, such as the maximum memory used (GNU time) |
| `-f` | `--format` | Sets your own output format, for example `-f "%E %M"` (GNU time) |
| `-o` | `--output` | Writes the result to a file instead of the screen (GNU time) |
| `-a` | `--append` | With `-o`, adds to the file instead of replacing it (GNU time) |
| `-q` | `--quiet` | Does not report when the command fails or is killed (GNU time) |

## Examples

### 1. Measure a command

```bash
time sleep 1
```

Example output:

```text
real	0m1.003s
user	0m0.000s
sys	0m0.000s
```

`sleep` waits without using the CPU, so `real` is 1 second but `user` and `sys` are almost zero. This is the Bash output. Zsh shows the same values on one line.

### 2. Measure a script

```bash
time ./backup.sh
```

Example output:

```text
real	0m42.318s
user	0m6.912s
sys	0m3.270s
```

Here `real` is much larger than `user` plus `sys`. The script spent most of its time waiting for the disk or the network, not using the CPU.

### 3. Use the POSIX format

```bash
time -p sleep 0.5
```

Example output:

```text
real 0.50
user 0.00
sys 0.00
```

This format shows plain seconds, which is easier to use in scripts.

### 4. Measure several commands together

Put the commands in parentheses (or braces) to measure them as one.

```bash
time (tar -czf docs.tar.gz Documents && ls -lh docs.tar.gz)
```

### 5. Show memory use and more details

```bash
/usr/bin/time -v gzip -k bigfile.log
```

Example output (shortened):

```text
	Command being timed: "gzip -k bigfile.log"
	User time (seconds): 1.84
	System time (seconds): 0.11
	Percent of CPU this job got: 98%
	Elapsed (wall clock) time (h:mm:ss or m:ss): 0:01.98
	Maximum resident set size (kbytes): 1808
	Exit status: 0
```

`Maximum resident set size` is the most memory the command used at one time.

### 6. Choose your own format

```bash
/usr/bin/time -f "Elapsed: %E  Max memory: %M KB" ls -R /usr/share > /dev/null
```

Example output:

```text
Elapsed: 0:00.41  Max memory: 3712 KB
```

Common format codes are `%E` (elapsed time), `%e` (elapsed seconds), `%U` (user time), `%S` (system time), `%M` (maximum memory in KB) and `%P` (CPU use in percent).

### 7. Save the result to a file

```bash
/usr/bin/time -o timing.log -a ./backup.sh
```

The result is added to the end of `timing.log`, so you can collect the times of many runs.

## Tips and common mistakes

- `time` prints its result to standard error, not standard output. `time ls > out.txt` saves the list in the file, but still shows the time on the screen. To save the time of the keyword version, use `{ time ls; } 2> time.txt`.
- `time -v ls` fails with `-v: command not found`, because the shell keyword does not know `-v`. Type the full path `/usr/bin/time -v` to use GNU time.
- Run a measurement several times. The first run is often slower, because the files are not yet in the memory cache.
- `user` plus `sys` can be larger than `real` when a program uses several CPU cores at the same time.
- `time` in a pipeline measures the whole pipeline: `time sort big.txt | uniq` measures both `sort` and `uniq`.

## Try it yourself

1. Run `time sleep 2` and check that `real` is about 2 seconds.
2. Run `time find /usr -name "*.conf" > /dev/null` two times and compare the `real` values. The second run is usually faster, because the file information is cached.
3. If `/usr/bin/time` is installed, run `/usr/bin/time -v ls` and find the line `Maximum resident set size`.

## Going further

- The Bash variable `TIMEFORMAT` changes the output of the keyword. For example, `TIMEFORMAT='%R seconds'` makes `time` print only the real time, such as `0.302 seconds`.
- `type -a time` shows all versions of `time` on your system, for example `time is a shell keyword` and `time is /usr/bin/time`.
- For careful benchmarks with many runs and statistics, look at the `hyperfine` tool.

## Related commands

- `date`: shows the current date and time.
- `timeout`: runs a command and stops it after a time limit.
- `sleep`: waits for a number of seconds.
- `top`: shows CPU and memory use of running processes.
- `nice`: runs a command with a lower or higher priority.
