# The `alias` command

The `alias` command creates a short name for a longer command, or lists the short names you already have.

## What it does

An alias is a name that the shell replaces with some text before it runs the command. For example, after `alias ll='ls -alF'`, typing `ll` runs `ls -alF`. Aliases save typing for commands you use often, and they can add safe default options to a command.

Run `alias` with no arguments to see all aliases in the current shell. Many distributions define some for you. On Ubuntu, for example, `ll`, `la` and `l` are aliases for `ls` with different options.

An alias you create in the terminal lasts only until you close that terminal. To keep it, add it to your shell's startup file, such as `~/.bashrc`. To remove an alias, use `unalias`. `alias` is built into the shell.

## Syntax

```bash
alias [-p] [NAME[=VALUE] ...]
```

- `NAME` is the short name you type.
- `VALUE` is the text the shell puts in its place. Put it in single quotes if it contains spaces.
- With only `NAME`, `alias` shows that one alias. With no arguments, it shows all of them.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-p` | | Prints all aliases in a form you can reuse as commands |

The `unalias` command has one option:

- `unalias -a` removes all aliases in the current shell.

## Examples

### 1. List all aliases

```bash
alias
```

Example output (Ubuntu):

```text
alias egrep='egrep --color=auto'
alias fgrep='fgrep --color=auto'
alias grep='grep --color=auto'
alias l='ls -CF'
alias la='ls -A'
alias ll='ls -alF'
alias ls='ls --color=auto'
```

### 2. Create an alias

```bash
alias gst='git status'
gst
```

Now `gst` runs `git status`. There must be no spaces around the `=` sign.

### 3. Show one alias

```bash
alias ll
```

Example output:

```text
alias ll='ls -alF'
```

You can also run `type ll`, which prints ``ll is aliased to `ls -alF'``.

### 4. Add a safety option to a command

```bash
alias rm='rm -i'
rm notes.txt
```

Example output:

```text
rm: remove regular file 'notes.txt'? 
```

With this alias, `rm` asks before it deletes each file. Type `y` to delete or `n` to keep the file.

### 5. Create an alias for a longer command

```bash
alias update='sudo apt update && sudo apt upgrade'
alias ports='ss -tulpn'
```

On Fedora and RHEL, use `sudo dnf upgrade` instead of the two `apt` commands.

### 6. Run the real command instead of the alias

Put a backslash in front of the name to skip the alias once.

```bash
\rm notes.txt
```

This runs `rm` without the `-i` option from example 4.

### 7. Remove an alias

```bash
unalias gst
alias gst
```

Example output:

```text
bash: alias: gst: not found
```

### 8. Keep an alias after you close the terminal

Add the alias to the end of `~/.bashrc`, then reload the file:

```bash
echo "alias gst='git status'" >> ~/.bashrc
source ~/.bashrc
```

New terminals read `~/.bashrc` when they start, so the alias is there every time.

## Tips and common mistakes

- Do not put spaces around `=`. `alias gst = 'git status'` fails with `alias: gst: not found` and `alias: =: not found`.
- Use single quotes for the value. With double quotes, variables such as `$HOME` or `$(date)` are replaced once, when you create the alias, not each time you use it.
- Aliases are only for the start of a command. For anything with arguments in the middle, or with logic, write a shell function instead, for example `mkcd() { mkdir -p "$1" && cd "$1"; }`.
- Aliases do not work in shell scripts by default. In a script, write the full command.
- The startup file depends on your shell: `~/.bashrc` for Bash, `~/.zshrc` for Zsh, and `~/.config/fish/config.fish` for Fish. On Ubuntu, you can also put aliases in `~/.bash_aliases`, which `~/.bashrc` loads.
- Be careful when you give an alias the name of another command. `alias ls='rm'` would be very harmful. Check an unknown name with `type NAME` first.

## Try it yourself

1. Run `alias` and find what `ll` does on your system.
2. Create `alias now='date +%H:%M'`, run `now`, and then remove it with `unalias now`.
3. Add an alias of your own to `~/.bashrc`, run `source ~/.bashrc`, and open a new terminal to check that it still works.

## Going further

- If the value of an alias ends with a space, the shell also checks the next word for an alias. This is why `alias sudo='sudo '` lets you use your aliases after `sudo`.
- `command NAME` and `\NAME` both skip aliases. `type -a NAME` shows all aliases, functions and programs with that name.
- Zsh also has global aliases (`alias -g`) that work anywhere in a command line. Bash does not have them.

## Related commands

- `unalias`: removes an alias.
- `type`: shows whether a name is an alias, a function, a builtin or a program.
- `source`: reloads a file such as `~/.bashrc` in the current shell.
- `history`: shows the commands you type often, which are good candidates for aliases.
- `export`: sets environment variables, which are often defined in the same startup files.
