# The `pidof` command

The `pidof` command shows the process IDs (PIDs) of a running program.

## What it does

Every running process has a process ID, or PID. You need the PID for commands such as `kill`, `renice` or `pstree`. `pidof` takes the name of a program and prints the PIDs of all processes that run it, on one line, separated by spaces.

If no process matches, `pidof` prints nothing and returns exit code `1`. If at least one process matches, it returns `0`. This makes `pidof` useful in shell scripts to check if a program is running.

The name must match the program name exactly. `pidof ssh` does not find `sshd`.

## Syntax

```bash
pidof [OPTIONS] PROGRAM...
```

- `OPTIONS` change which PIDs are shown and how.
- `PROGRAM` is the name of the program, such as `sshd`, or its full path, such as `/usr/sbin/sshd`. You can give several names.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-s` | | Shows only one PID |
| `-o PID` | | Leaves out this PID. You can give several, separated by commas |
| `-x` | | Also finds shells that run a script with this name |
| `-q` | | Prints nothing. Only the exit code shows if the program runs |
| `-d SEP` | | Uses `SEP` between the PIDs instead of a space |
| `-c` | | Shows only processes with the same root directory as `pidof`. Needs root |

## Examples

### 1. Find the PIDs of a program

```bash
pidof sshd
```

Example output:

```text
4586 4580 812
```

There are three `sshd` processes: the main server and two for an open SSH session.

### 2. Show only one PID

```bash
pidof -s sshd
```

Example output:

```text
4586
```

### 3. Check if a program is running in a script

```bash
if pidof -q nginx; then
    echo "nginx is running"
else
    echo "nginx is not running"
fi
```

Example output:

```text
nginx is running
```

### 4. Use the PID with another command

The shell replaces `$(pidof -s nginx)` with the output of `pidof`.

```bash
pstree -p $(pidof -s nginx)
```

### 5. Leave out a PID

```bash
pidof -o 812 sshd
```

Example output:

```text
4586 4580
```

In a script, `-o %PPID` leaves out the shell or script that runs `pidof`.

### 6. Find a shell script by name

A script runs inside a shell, so the process name is `bash`. Use `-x` to find it by the script name.

```bash
pidof -x backup.sh
```

Example output:

```text
5120
```

### 7. Use a different separator

```bash
pidof -d , sleep
```

Example output:

```text
4892,4891
```

## Tips and common mistakes

- `pidof` prints nothing when no process matches. Check the exit code with `echo $?` if you are not sure.
- The name must be exact. Use `ps -e` or `pgrep -l PART` to find the real name.
- If two different programs have the same name in different directories, give the full path, for example `pidof /usr/local/bin/myapp`.
- On Ubuntu and Debian, `pidof` comes from the `sysvinit-utils` package. On Fedora and Red Hat it comes from `procps-ng`. Both are installed by default.

## Try it yourself

1. Run `pidof bash` to see the PIDs of all your shells.
2. Start `sleep 300 &` and run `pidof sleep`.
3. Run `pidof nosuchprogram` and then `echo $?`. The exit code is `1`.

## Related commands

- `pgrep`: finds processes by part of a name, user or other details.
- `ps`: lists processes with more information.
- `kill`: sends a signal to a process by PID.
- `killall`: sends a signal to processes by name.
- `pstree`: shows processes as a tree.
