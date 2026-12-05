# The `!!` command

The `!!` command repeats the last command you typed in the shell.

## What it does

`!!` (often read as "bang bang") is part of history expansion, a feature of Bash and Zsh. Before the shell runs a command line, it looks for words that start with `!` and replaces them with text from your command history. `!!` is replaced with the whole previous command.

The most common use is `sudo !!`. If a command fails because it needs administrator rights, you type `sudo !!` instead of typing the whole command again. The shell first prints the expanded command, so you can see what it runs.

Other forms reuse a command by its number or its first word, or take only some words from the last command. For example, `!$` is the last word of the previous command. History expansion works in interactive shells. It is turned off in scripts.

## Syntax

```bash
!!
!N
!-N
!STRING
!?STRING?
^OLD^NEW
```

- `!!` is the previous command.
- `!N` is the command with number `N` in the output of `history`.
- `!-N` is the command `N` lines back. `!-1` is the same as `!!`.
- `!STRING` is the newest command that starts with `STRING`, for example `!ssh`.
- `!?STRING?` is the newest command that contains `STRING`.
- `^OLD^NEW` runs the previous command again with the first `OLD` replaced by `NEW`.

You can also take single words from the previous command:

- `!$` is the last word (usually the last argument).
- `!^` is the first argument.
- `!*` is all arguments.
- `!:N` is word number `N`. Word `0` is the command name.

## Examples

### 1. Repeat the last command

```bash
!!
```

Example output:

```text
echo hello world
hello world
```

The first line is the command that `!!` expands to. The shell prints it, then runs it.

### 2. Run the last command again with sudo

```bash
apt update
sudo !!
```

Example output:

```text
Reading package lists... Done
E: Could not open lock file /var/lib/apt/lists/lock - open (13: Permission denied)
E: Unable to lock directory /var/lib/apt/lists/
sudo apt update
[sudo] password for alex: 
```

The first command fails because it needs root rights. `sudo !!` becomes `sudo apt update`.

### 3. Reuse the last argument

```bash
mkdir -p ~/projects/website
cd !$
```

Example output:

```text
cd ~/projects/website
```

`!$` is replaced by `~/projects/website`, the last word of the `mkdir` command. You can also press `Alt+.` to insert the last argument while you type.

### 4. Run the newest command that starts with a word

```bash
!ssh
```

Example output:

```text
ssh alex@192.168.1.20
```

This runs the last command that started with `ssh`, however long ago it was. Use `!ssh:p` to only print it without running it.

### 5. Fix a typo in the last command

```bash
cat /etc/hots
^hots^hosts
```

Example output (shortened):

```text
cat: /etc/hots: No such file or directory
cat /etc/hosts
127.0.0.1	localhost
127.0.1.1	laptop
```

`^hots^hosts` replaces the first `hots` with `hosts` and runs the command again.

### 6. Run a command by its number

```bash
history 3
!501
```

Example output:

```text
  500  git pull
  501  npm run build
  502  history 3
npm run build
```

## Tips and common mistakes

- The command runs at once. Before you use `!!` or `!STRING` after a dangerous command (such as `rm`), check what it expands to. Add `:p` to print without running, for example `!rm:p`.
- To make Bash always show the expanded command and wait for Enter, add `shopt -s histverify` to your `~/.bashrc`.
- A `!` inside double quotes can cause the error `event not found`, for example `echo "Hi!there"`. Use single quotes (`echo 'Hi!there'`) or put a backslash before the `!`.
- History expansion does not work in shell scripts. In a script, `!!` is plain text. Use variables instead.
- If you never use history expansion and the `!` errors bother you, turn it off with `set +H`.

## Try it yourself

1. Run `ls /etc/hostname`, then run `!!`. Check that the shell prints the command before the output.
2. Run `cp /etc/hosts /tmp/hosts.bak`, then `ls -l !$`. The file `/tmp/hosts.bak` is listed.
3. Run `!cp:p` to see your last `cp` command without running it.

## Going further

Modifiers change the word you take. Put them after a colon:

- `!$:h` keeps the directory part of a path: `/usr/share/doc/bash/README.gz` becomes `/usr/share/doc/bash`.
- `!$:t` keeps only the file name: `README.gz`.
- `!$:r` removes the file extension: `/usr/share/doc/bash/README`.
- `!!:s/old/new/` replaces the first `old`, and `!!:gs/old/new/` replaces every `old`.
- `history -p '!!'` prints what an expansion would become, without running anything.

## Related commands

- `history`: shows the list of earlier commands with their numbers.
- `fc`: opens the last command in a text editor, so you can change it before you run it again.
- `sudo`: runs a command as root. It is often used as `sudo !!`.
- `alias`: creates short names for commands you type often.
