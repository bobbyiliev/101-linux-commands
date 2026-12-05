# The `env` command

The `env` command prints the environment variables, or runs a command with a changed set of environment variables.

## What it does

Every program on Linux gets a set of environment variables when it starts: names with values, such as `HOME=/home/alex` or `LANG=en_US.UTF-8`. Programs read them to find settings, such as your home directory, your language or where to look for other programs (`PATH`).

With no arguments, `env` prints all environment variables, one `NAME=value` per line. With a command, `env` starts that command with the environment you describe: you can add or change variables, remove some, or start with an empty environment. Your current shell is not changed.

`env` is also used in the first line of scripts, such as `#!/usr/bin/env python3`. It finds `python3` in your `PATH`, so the script works even if Python is installed in a different directory on another system.

## Syntax

```bash
env [OPTIONS] [NAME=VALUE...] [COMMAND [ARGUMENTS...]]
```

- `OPTIONS` change how the environment is built.
- `NAME=VALUE` sets a variable for the command.
- `COMMAND` is the program to run, with its `ARGUMENTS`. If you leave it out, `env` prints the resulting environment.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-i` | `--ignore-environment` | Starts with an empty environment |
| `-u` | `--unset` | Removes a variable from the environment, for example `-u HOME` |
| `-C` | `--chdir` | Runs the command in another directory |
| `-0` | `--null` | Ends each output line with a NUL byte instead of a newline |
| `-S` | `--split-string` | Splits one string into several arguments. Used in `#!` lines |
| `-v` | `--debug` | Prints what `env` does at each step |

## Examples

### 1. List all environment variables

```bash
env
```

Example output (shortened):

```text
SHELL=/bin/bash
PWD=/home/alex
LOGNAME=alex
HOME=/home/alex
LANG=en_US.UTF-8
USER=alex
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
```

The list is not sorted. Use `env | sort` to sort it.

### 2. Find one variable

```bash
env | grep PATH
```

### 3. Run a command with a changed variable

```bash
env TZ=Asia/Tokyo date
```

Example output:

```text
Sat Dec  5 19:32:32 JST 2026
```

`date` shows the time in Tokyo, because the `TZ` variable sets the time zone. Your shell still uses your own time zone.

### 4. Remove a variable for one command

```bash
env -u HOME bash -c 'echo "HOME is: $HOME"'
```

Example output:

```text
HOME is: 
```

### 5. Run a command with an empty environment

```bash
env -i PATH=/usr/bin:/bin env
```

Example output:

```text
PATH=/usr/bin:/bin
```

With `-i`, the command gets only the variables you list. This is useful to test whether a script depends on your personal settings.

### 6. Run a command in another directory

```bash
env -C /etc pwd
```

Example output:

```text
/etc
```

### 7. Use env in the first line of a script

```bash
#!/usr/bin/env python3
print("Hello from Python")
```

When you run this script, `env` searches your `PATH` for `python3` and starts it.

## Tips and common mistakes

- `env` shows only environment variables. Shell variables that you did not `export` are missing. Use `set` to see all shell variables.
- `env NAME=value` does not change your current shell. The variable exists only for the command that `env` starts. Use `export` to change your shell.
- In Bash, `NAME=value command` does the same as `env NAME=value command`. `env` is useful when you need its options, such as `-i` or `-u`, or in `#!` lines.
- The `-i` option also removes `PATH`. If you do not set `PATH` again, `env` may not find the command. Use the full path, such as `/usr/bin/date`, or set `PATH` as in example 5.
- Environment variables can contain secrets such as API keys. Be careful when you share the output of `env`.

## Try it yourself

1. Run `env | sort` and find your `HOME` and `LANG` values.
2. Run `env LANG=C ls /nope` and compare the error message with `ls /nope`. On a system with another language, `LANG=C` gives English messages.
3. Run `env -i /usr/bin/env` and check that the output is empty.

## Going further

- `#!/usr/bin/env -S python3 -u` uses `-S` to pass more than one word on the `#!` line. Without `-S`, Linux passes `python3 -u` as one single argument.
- `env -0` together with `sort -z` or `xargs -0` handles values that contain newlines.
- `env` exits with status `127` if it cannot find the command, and `126` if it finds it but cannot run it.

## Related commands

- `printenv`: prints all environment variables, or the value of one.
- `export`: makes a shell variable part of the environment.
- `set`: lists all shell variables, including the ones that are not exported.
- `unset`: removes a variable from the current shell.
