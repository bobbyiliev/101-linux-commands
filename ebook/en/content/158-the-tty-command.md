# The `tty` command

The `tty` command prints the file name of the terminal that is connected to standard input.

## What it does

In Linux, every terminal is a device file in the `/dev` directory. When you open a terminal window or connect with SSH, the system gives your session a pseudo-terminal (a terminal that a program creates, not a physical one), such as `/dev/pts/0`. The text consoles that you reach with `Ctrl+Alt+F3` have names such as `/dev/tty3`. `tty` prints the name of the terminal your shell is using.

`tty` looks at standard input (where a command reads its input from, usually the keyboard). If standard input is not a terminal, for example because it comes from a pipe or a file, `tty` prints `not a tty` and returns a non-zero exit status. Scripts use this to check whether a person is there to answer questions.

The name comes from "teletypewriter", the machines that were used as terminals on early computers.

## Syntax

```bash
tty [OPTION]
```

- `OPTION` can be `-s` to print nothing and only set the exit status. In daily use, you run `tty` with no options.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-s` | `--silent` | Prints nothing. Only the exit status shows whether standard input is a terminal |

## Examples

### 1. Show your terminal

```bash
tty
```

Example output:

```text
/dev/pts/0
```

Open a second terminal window and run `tty` again. It shows another number, such as `/dev/pts/1`.

### 2. Run it on a text console

Press `Ctrl+Alt+F3`, log in, and run:

```bash
tty
```

Example output:

```text
/dev/tty3
```

### 3. See what happens without a terminal

When the input comes from a pipe, there is no terminal:

```bash
echo hello | tty
```

Example output:

```text
not a tty
```

### 4. Check for a terminal in a script

```bash
if tty -s; then
    read -p "Delete old backups? (y/n) " answer
else
    echo "No terminal. Skipping the question."
fi
```

The script asks the question only when a person runs it in a terminal. When it runs from `cron` or a pipe, it skips the question.

### 5. Find your session in the list of users

```bash
tty
who
```

Example output:

```text
/dev/pts/1
alex     pts/0        2026-12-05 09:30 (192.168.1.20)
alex     pts/1        2026-12-05 10:02 (192.168.1.20)
```

Your current session is the `who` line with the same terminal, `pts/1`.

### 6. See the device file of your terminal

```bash
ls -l $(tty)
```

Example output:

```text
crw--w---- 1 alex tty 136, 1 Dec  5 10:05 /dev/pts/1
```

The `c` at the start means a character device. You own your terminal, and the group `tty` can write to it. This is how `wall` and `write` send you messages.

## Tips and common mistakes

- In scripts, `[ -t 0 ]` does the same check as `tty -s` and is built into the shell.
- `tty` checks standard input only. A command can still print to the terminal when its input comes from a pipe.
- You can write to your own terminal device, for example `echo "Done" > $(tty)`. Do not write to the terminals of other users. Use `write` or `wall` instead.

## Try it yourself

1. Run `tty` in two different terminal windows and compare the numbers.
2. Run `echo test | tty` and then `echo $?` to see the exit status.
3. Run `ps -t pts/0` (use your own terminal name) to see the processes running in that terminal.

## Related commands

- `who`: shows the users and their terminals.
- `w`: shows the users, their terminals and what they are running.
- `stty`: shows and changes terminal settings.
- `ps`: shows processes, with `ps -t TERMINAL` for one terminal.
- `mesg`: allows or blocks messages to your terminal.
