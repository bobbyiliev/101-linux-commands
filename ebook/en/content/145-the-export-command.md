# The `export` command

The `export` command marks a shell variable as an environment variable, so that programs you start from the shell can see it.

## What it does

A shell variable is a name with a value, such as `GREETING=hello`. By default, a variable exists only inside the current shell. Programs and scripts that you start from that shell (called child processes) do not see it. `export` changes this. An exported variable becomes part of the environment, which is a set of variables that every child process gets a copy of.

Many programs read settings from environment variables. For example, `PATH` tells the shell where to look for programs, `EDITOR` tells tools such as `git` which text editor to open, and `LANG` sets the language.

You can create and export a variable in one step (`export NAME=value`), or export a variable that already exists (`export NAME`). Run `export -p` to list all exported variables. `export` is built into the shell, and the change lasts only until you close the shell, unless you add it to a startup file such as `~/.bashrc`.

## Syntax

```bash
export [OPTIONS] [NAME[=VALUE] ...]
```

- `NAME` is the name of the variable. By convention, environment variables use capital letters.
- `VALUE` is the value. Put it in quotes if it contains spaces. If you leave it out, the current value is exported.
- With no arguments, or with `-p`, `export` lists all exported variables.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-p` | | Lists all exported variables in a form you can reuse as commands |
| `-n` | | Removes the export mark, so the variable is local to the shell again |
| `-f` | | Exports a shell function instead of a variable (Bash only) |

## Examples

### 1. See the difference between a shell variable and an exported one

```bash
GREETING=hello
bash -c 'echo "child sees: $GREETING"'
export GREETING
bash -c 'echo "child sees: $GREETING"'
```

Example output:

```text
child sees: 
child sees: hello
```

`bash -c` starts a new shell as a child process. It sees `GREETING` only after the variable is exported.

### 2. Create and export a variable in one step

```bash
export EDITOR=nano
```

Now programs such as `git` and `crontab -e` open `nano` when they need an editor.

### 3. Add a directory to PATH

```bash
export PATH="$PATH:$HOME/bin"
```

The shell now also looks for programs in `~/bin`. Always include `$PATH` in the new value. If you write `export PATH="$HOME/bin"`, the shell can no longer find commands such as `ls`.

### 4. Export several variables at once

```bash
export DB_HOST=localhost DB_PORT=5432
```

### 5. List exported variables

```bash
export -p
```

Example output (shortened):

```text
declare -x EDITOR="nano"
declare -x HOME="/home/alex"
declare -x LANG="en_US.UTF-8"
declare -x PATH="/usr/local/bin:/usr/bin:/bin:/home/alex/bin"
declare -x SHELL="/bin/bash"
declare -x USER="alex"
```

`declare -x` is how Bash shows an exported variable.

### 6. Stop exporting a variable

```bash
export -n GREETING
```

The variable keeps its value in the current shell, but child processes no longer get it. To remove the variable completely, use `unset GREETING`.

### 7. Make a variable permanent

Add the `export` line to `~/.bashrc` and reload the file:

```bash
echo 'export EDITOR=nano' >> ~/.bashrc
source ~/.bashrc
```

New terminals read `~/.bashrc` when they start, so the variable is always set.

## Tips and common mistakes

- Do not put spaces around `=`. `export NAME = value` fails with ``export: `=': not a valid identifier``.
- Do not use `$` in front of the name when you export it. Write `export NAME`, not `export $NAME`.
- An exported variable goes from a parent to its children, never back. A script that runs `export` cannot change the variables of the shell that started it. To change your current shell, load the script with `source script.sh`.
- To set a variable for one command only, write it in front of the command without `export`: `LANG=C sort names.txt`.
- The startup file depends on your shell and login type. Use `~/.bashrc` for Bash terminals and `~/.zshrc` for Zsh. For variables that every user needs, administrators can use `/etc/environment`, which contains `NAME=value` lines without `export`.
- Avoid storing passwords and API keys in startup files. Other programs you run can read your environment.

## Try it yourself

1. Run `MYCOLOR=blue` and then `bash -c 'echo $MYCOLOR'`. The output is empty.
2. Run `export MYCOLOR` and the same `bash -c` command again. Now it prints `blue`.
3. Run `export -p | grep MYCOLOR` to find it in the list, then remove it with `unset MYCOLOR`.

## Going further

- `export -f NAME` exports a Bash function so that child Bash shells can use it, for example in `bash -c` or with `xargs`.
- `declare -x NAME=value` does the same as `export NAME=value`.
- `export VAR="${VAR:-default}"` keeps the current value of `VAR` if it is set, and uses `default` if it is not.
- `set -a` exports every variable that you create after it, until you run `set +a`. This is useful to load a file of `NAME=value` lines.

## Related commands

- `env`: lists environment variables, or runs a command with a changed environment.
- `printenv`: prints the value of environment variables.
- `unset`: removes a variable.
- `set`: lists all shell variables, including the ones that are not exported.
- `source`: runs a file in the current shell, for example to reload `~/.bashrc`.
