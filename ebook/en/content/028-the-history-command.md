# The `history` command

The `history` command shows the list of commands you typed before, each with a number.

## What it does

Your shell remembers the commands you type. `history` prints this list, oldest first, with a number in front of each command. You can use it to find a long command you ran yesterday, to repeat it, or to see what you did before something went wrong.

While the shell runs, the list is kept in memory. When you close the shell, Bash saves it to the file `~/.bash_history` in your home directory, and loads it again when you open a new terminal. Zsh uses `~/.zsh_history` or the file set in `HISTFILE`.

`history` is built into the shell. With no options, it shows the whole list. The examples in this chapter use Bash, the default shell on most Linux systems.

## Syntax

```bash
history [N]
history [OPTIONS]
```

- `N` shows only the last `N` commands.
- `OPTIONS` clear, delete, save or reload entries.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-c` | | Clears the history list of the current shell |
| `-d` | | Deletes the entry with the given number, for example `-d 42` |
| `-a` | | Appends the new commands of this session to the history file now |
| `-w` | | Writes the whole current list to the history file, replacing it |
| `-r` | | Reads the history file and adds its contents to the list |
| `-n` | | Reads only the lines from the history file that are not yet in the list |
| `-p` | | Shows how history expansion (such as `!!`) would expand, without running it |
| `-s` | | Adds the given text to the list as a new entry, without running it |

## Examples

### 1. Show your history

```bash
history
```

Example output (shortened):

```text
  498  cd ~/projects/website
  499  git status
  500  git pull
  501  npm run build
  502  history
```

### 2. Show only the last commands

```bash
history 5
```

This shows the last five commands, including `history 5` itself.

### 3. Search your history

Send the list to `grep` to find commands that contain a word.

```bash
history | grep ssh
```

Example output:

```text
  312  ssh alex@192.168.1.20
  407  ssh-keygen -t ed25519
  503  history | grep ssh
```

### 4. Run a command again by its number

Type `!` and the number. Bash prints the command, then runs it.

```bash
!312
```

Example output:

```text
ssh alex@192.168.1.20
```

The `!!` chapter shows more ways to reuse earlier commands, such as `!!` for the last command and `!$` for its last argument.

### 5. Search while you type with Ctrl+R

Press `Ctrl+R` and start typing part of a command. Bash shows the newest command that matches:

```text
(reverse-i-search)`pull': git pull
```

Press `Ctrl+R` again to go to older matches. Press Enter to run the command, or the Right arrow key to edit it first. Press `Ctrl+G` to cancel.

### 6. Delete one entry

If you typed a password on the command line by mistake, delete that entry.

```bash
history -d 512
history -w
```

`-d` removes it from the list in memory, and `-w` writes the cleaned list to `~/.bash_history`.

### 7. Show the date and time of each command

```bash
HISTTIMEFORMAT="%F %T  " history 3
```

Example output:

```text
  510  2026-12-05 10:31:12  git pull
  511  2026-12-05 10:31:40  npm run build
  512  2026-12-05 10:32:05  HISTTIMEFORMAT="%F %T  " history 3
```

Bash saves these times in `~/.bash_history` only when `HISTTIMEFORMAT` is set. Commands loaded from a file without times all show the time the shell started. Add `export HISTTIMEFORMAT="%F %T  "` to your `~/.bashrc` to keep the times.

## Tips and common mistakes

- Bash writes the history file when the shell exits. If you have several terminals open, each one saves its own list, and the last one to close can overwrite the others. Add `shopt -s histappend` to `~/.bashrc` to append instead (Ubuntu turns this on by default).
- Commands that start with a space are not saved if `HISTCONTROL` contains `ignorespace` or `ignoreboth`. Ubuntu sets `HISTCONTROL=ignoreboth` by default. Use this for commands with secrets, but avoid typing secrets on the command line at all.
- `history -c` clears only the list in memory. To also empty the file, run `history -c` and then `history -w`.
- The history file is a plain text file in your home directory. Anyone who can read your files, such as `root`, can read your history.
- Running `sudo` does not add commands to root's history. They go to your own history.

## Try it yourself

1. Run `history 10` and find the number of a command you ran recently. Run it again with `!NUMBER`.
2. Press `Ctrl+R`, type `ls`, and press `Ctrl+R` a few more times to see older matches. Press `Ctrl+G` to cancel.
3. Run `echo test-entry`, find it with `history | grep test-entry`, and delete it with `history -d NUMBER`.

## Going further

You can set these variables in `~/.bashrc` to change how history works:

- `HISTSIZE=10000`: how many commands the shell keeps in memory.
- `HISTFILESIZE=20000`: how many lines the history file keeps.
- `HISTCONTROL=ignoreboth`: do not save duplicates of the previous command or commands that start with a space. Use `erasedups` to remove all older duplicates.
- `HISTIGNORE="ls:pwd:exit"`: do not save these exact commands.
- `PROMPT_COMMAND="history -a"`: save each command to the file at once, so it is not lost if the terminal crashes.

Run `source ~/.bashrc` to apply the changes in the current shell.

## Related commands

- `!!`: runs the last command again (history expansion).
- `fc`: opens earlier commands in an editor, or lists them.
- `alias`: creates short names for commands you type often.
- `grep`: searches the output of `history`.
