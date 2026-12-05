# The `help` command

The `help` command shows information about the commands that are built into the Bash shell.

## What it does

Some commands are programs stored as files, such as `ls` or `grep`. Others are part of the Bash shell itself, such as `cd`, `pwd`, `echo`, `export` and `read`. These are called built-in commands (builtins). Built-in commands usually have no man page of their own, so `help` is the place to read about them.

Run `help` with the name of a built-in command to see how to use it, its options and its exit status (the number the command returns to show success or failure). Run `help` with no arguments to see a list of all built-in commands.

`help` is itself a Bash built-in command. It works in Bash, but not in other shells such as `zsh`.

## Syntax

```bash
help [OPTIONS] [PATTERN...]
```

- `OPTIONS` change how much information is shown.
- `PATTERN` is the name of a built-in command. You can use wildcards, for example `re*`. If you leave it out, `help` lists all built-in commands.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-d` | | Shows a one-line description of each command |
| `-s` | | Shows only the short usage line (the syntax) of each command |
| `-m` | | Shows the help in a format similar to a man page |

## Examples

### 1. Show the full help for a command

```bash
help pwd
```

Example output:

```text
pwd: pwd [-LP]
    Print the name of the current working directory.

    Options:
      -L	print the value of $PWD if it names the current working
    		directory
      -P	print the physical directory, without any symbolic links

    By default, `pwd' behaves as if `-L' were specified.

    Exit Status:
    Returns 0 unless an invalid option is given or the current directory
    cannot be read.
```

### 2. Show a short description

```bash
help -d cd pwd echo
```

Example output:

```text
cd - Change the shell working directory.
pwd - Print the name of the current working directory.
echo - Write arguments to the standard output.
```

### 3. Show only the syntax

```bash
help -s cd
```

Example output:

```text
cd: cd [-L|[-P [-e]] [-@]] [dir]
```

Text in `[ ]` is optional. Here, `cd` with no directory takes you to your home directory.

### 4. Find built-in commands with a pattern

```bash
help -d "re*"
```

Example output:

```text
Shell commands matching keyword `re*'

read - Read a line from the standard input and split it into fields.
readarray - Read lines from a file into an array variable.
readonly - Mark shell variables as unchangeable.
return - Return from a shell function.
```

### 5. List all built-in commands

```bash
help
```

Example output:

```text
GNU bash, version 5.2.21(1)-release (x86_64-pc-linux-gnu)
These shell commands are defined internally.  Type `help' to see this list.
Type `help name' to find out more about the function `name'.
Use `info bash' to find out more about the shell in general.
Use `man -k' or `info' to find out more about commands not in this list.
...
```

The list continues with every built-in command and its syntax.

### 6. Ask for help on a command that is not built in

```bash
help ls
```

Example output:

```text
bash: help: no help topics match `ls'.  Try `help help' or `man -k ls' or `info ls'.
```

`ls` is a program, not a built-in command. Use `man ls` or `ls --help` instead.

## Tips and common mistakes

- To check if a command is built in, run `type NAME`. For example, `type cd` prints `cd is a shell builtin`, and `type ls` prints the path of the program.
- For programs such as `ls`, `grep` or `find`, use `man NAME` or `NAME --help`.
- Some names, such as `echo` and `printf`, exist both as a built-in command and as a program. When you type them in Bash, the built-in version runs, so `help echo` describes the one you use.
- `help` works only in Bash. In `zsh`, use `man zshbuiltins` instead.

## Try it yourself

1. Run `help` and look at the list of built-in commands.
2. Run `help -d cd` and `help cd` and compare the output.
3. Run `type cd`, `type pwd` and `type ls` to see which commands are built in.

## Related commands

- `man`: shows the manual page of a program.
- `type`: shows if a name is a built-in command, a program, an alias or a function.
- `info`: shows the GNU documentation, including the full Bash manual with `info bash`.
- `whatis`: shows a one-line description of a program.
