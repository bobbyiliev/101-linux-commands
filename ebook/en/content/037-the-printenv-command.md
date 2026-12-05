# The `printenv` command

The `printenv` command prints the values of environment variables.

## What it does

Environment variables are names with values that every program gets when it starts, such as `HOME` (your home directory) or `PATH` (the directories where the shell looks for programs). `printenv` shows them.

With no arguments, `printenv` prints all environment variables, one `NAME=value` per line. With one or more names, it prints only the values of those variables, without the names. Note that you write the name without a `$`: `printenv HOME`, not `printenv $HOME`.

`printenv` is useful in scripts, because its exit status tells you if a variable exists. It returns `0` if all the variables you asked for exist, and `1` if at least one is missing.

## Syntax

```bash
printenv [OPTION] [VARIABLE...]
```

- `OPTION` changes the output format.
- `VARIABLE` is the name of a variable to print. If you leave it out, `printenv` prints all variables.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-0` | `--null` | Ends each output line with a NUL byte instead of a newline |

## Examples

### 1. Print all environment variables

```bash
printenv
```

Example output (shortened):

```text
SHELL=/bin/bash
PWD=/home/alex
HOME=/home/alex
LANG=en_US.UTF-8
USER=alex
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
```

### 2. Print one variable

```bash
printenv HOME
```

Example output:

```text
/home/alex
```

### 3. Print several variables

```bash
printenv USER SHELL LANG
```

Example output:

```text
alex
/bin/bash
en_US.UTF-8
```

The values are printed in the order you give, one per line.

### 4. Check if a variable exists

```bash
printenv EDITOR
echo $?
```

Example output:

```text
1
```

`printenv` prints nothing for a variable that does not exist, and returns `1`. In a script, you can use this in an `if` statement:

```bash
if printenv EDITOR > /dev/null; then
    echo "EDITOR is set"
else
    echo "EDITOR is not set"
fi
```

### 5. Find variables by name

```bash
printenv | grep -i proxy
```

This shows all variables with `proxy` in the name or value, such as `http_proxy` or `HTTPS_PROXY`.

## Tips and common mistakes

- `printenv` shows only environment variables. A variable you set with `NAME=value` and did not `export` is not shown. `echo $NAME` shows it, `printenv NAME` does not.
- Do not put `$` in front of the name. `printenv $HOME` asks for a variable named `/home/alex`, which does not exist.
- Variable names are case sensitive. `printenv home` prints nothing.
- Some shells have their own built-in `printenv`, which may behave a little differently. In Bash, `printenv` is the GNU program from `coreutils`.

## Try it yourself

1. Run `printenv HOME USER` and check that the values match your user.
2. Run `NUMBER=7`, then `printenv NUMBER` and `echo $NUMBER`. Only `echo` shows the value.
3. Run `export NUMBER` and try `printenv NUMBER` again. Now it prints `7`.

## Going further

- `printenv -0` separates entries with a NUL byte. Use it with `xargs -0` or `sort -z` when values can contain newlines.
- `env` with no arguments prints the same list as `printenv`. Use `env` when you also want to run a command with a changed environment.

## Related commands

- `env`: prints the environment, or runs a command with a changed environment.
- `export`: makes a shell variable part of the environment.
- `echo`: prints the value of any variable, for example `echo $HOME`.
- `set`: lists all shell variables, including the ones that are not exported.
