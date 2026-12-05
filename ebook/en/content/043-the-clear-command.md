# The `clear` command

The `clear` command removes all text from the terminal screen and moves the prompt to the top.

## What it does

When your terminal is full of old commands and output, run `clear` to get an empty screen. Your prompt moves to the top left corner. Nothing else changes: your files, your current directory and your command history stay the same.

By default, `clear` also deletes the scrollback (the old lines you can scroll up to see), if the terminal supports it. Use `-x` to keep the scrollback.

## Syntax

```bash
clear [OPTIONS]
```

- `OPTIONS` are rarely needed. Most of the time you run `clear` with no options.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-x` | | Clears the screen but keeps the scrollback |
| `-T TYPE` | | Uses the terminal type `TYPE` instead of the value of the `TERM` variable |
| `-V` | | Prints the version of the ncurses library and exits |

## Examples

### 1. Clear the screen

```bash
clear
```

The screen is empty, and the prompt is at the top:

```text
alex@laptop:~$
```

### 2. Use the keyboard shortcut

Press `Ctrl+L`. In Bash and most other shells, this clears the screen like `clear` does. The text you have already typed on the command line stays.

### 3. Clear the screen but keep the scrollback

```bash
clear -x
```

The screen is empty, but you can still scroll up to see the old output.

### 4. Clear the screen at the start of a script

```bash
#!/bin/bash
clear
echo "Backup menu"
echo "1) Back up home directory"
echo "2) Quit"
```

The menu always appears at the top of an empty screen.

## Tips and common mistakes

- If your terminal shows strange characters or does not react normally, for example after you print a binary file with `cat`, `clear` may not be enough. Run `reset` to restore the terminal settings.
- `clear` needs to know the terminal type from the `TERM` variable. If it is not set, for example in some scripts or containers, you see `TERM environment variable not set.`.
## Try it yourself

1. Run `ls -l /etc` to fill the screen, then run `clear`.
2. Fill the screen again and press `Ctrl+L`.
3. Run `clear -x` and scroll up to check that the old output is still there.

## Related commands

- `reset`: restores the terminal to its normal settings and clears the screen.
- `tput`: controls the terminal from scripts. `tput clear` does the same as `clear`.
- `exit`: closes the terminal session.
- `history`: shows the commands you typed before. `clear` does not change it.
