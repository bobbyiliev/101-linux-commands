# The `vim` command

The `vim` command opens Vim, a text editor in the terminal that you control completely with the keyboard.

## What it does

Vim ("Vi IMproved") is a newer version of the classic `vi` editor. A version of `vi` or `vim` is installed on almost every Linux system, including small servers, so it helps to know the basics even if you prefer another editor.

Vim works differently from most editors. It has modes, and the keys you press do different things in each mode. When Vim starts, you are in Normal mode, where letters are commands and not text. This is why new users often cannot type or exit. The modes you need first are:

- **Normal mode**: for moving around and running commands such as delete, copy and paste. Press `Esc` to come back to this mode from any other mode.
- **Insert mode**: for typing text. Press `i` in Normal mode to start it. The bottom line shows `-- INSERT --`.
- **Command-line mode**: for commands such as save and quit. Press `:` in Normal mode. The cursor moves to the bottom line, where you type the command and press `Enter`.
- **Visual mode**: for selecting text. Press `v` in Normal mode.

When you run `vim FILE`, Vim opens the file. If it does not exist, Vim creates it when you save. On Ubuntu and Debian, install the full version with `sudo apt install vim`. On Fedora and RHEL, use `sudo dnf install vim-enhanced`.

## Syntax

```bash
vim [OPTIONS] [FILE...]
```

- `OPTIONS` change how Vim starts, for example in read-only mode.
- `FILE` is the file to open or create. You can open several files.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `+NUM` | | Starts with the cursor on line `NUM` |
| `+` | | Starts with the cursor on the last line |
| `+/TEXT` | | Starts with the cursor on the first line that contains `TEXT` |
| `-R` | | Opens the file in read-only mode |
| `-o` | | Opens several files in windows above each other |
| `-O` | | Opens several files in windows side by side |
| `-p` | | Opens several files in tabs |
| `-d` | | Compares two or more files and shows the differences (diff mode) |
| `-n` | | Does not use a swap file |
| `-r` | | Lists swap files, or recovers a file after a crash when you give a file name |
| | `--clean` | Starts without your personal settings and plugins |
| `-h` | `--help` | Shows the help message |

## Examples

### 1. Open a file, type text, save and quit

```bash
vim notes.txt
```

Then:

1. Press `i` to go to Insert mode.
2. Type your text.
3. Press `Esc` to go back to Normal mode.
4. Type `:wq` and press `Enter` to save and quit.

### 2. Save, quit, or quit without saving

Type these commands in Normal mode (press `Esc` first if you are not sure which mode you are in), then press `Enter`.

| Command | What it does |
|:---|:---|
| `:w` | Saves the file |
| `:q` | Quits. Fails if there are unsaved changes |
| `:wq` or `:x` | Saves and quits |
| `:q!` | Quits and throws away all unsaved changes |

If Vim shows `E37: No write since last change (add ! to override)`, you tried `:q` with unsaved changes. Use `:wq` to save or `:q!` to discard them.

### 3. Start typing in different places

In Normal mode, these keys switch to Insert mode:

- `i`: before the cursor.
- `a`: after the cursor.
- `A`: at the end of the line.
- `o`: on a new line below the current line.
- `O`: on a new line above the current line.

### 4. Move around the file

Use these keys in Normal mode. The arrow keys also work.

- `h`, `j`, `k`, `l`: left, down, up, right.
- `w` and `b`: forward and back one word.
- `0` and `$`: start and end of the line.
- `gg` and `G`: first and last line of the file.
- `:25` and `Enter`: go to line 25.

### 5. Delete, copy and paste

In Normal mode:

- `x`: deletes the character under the cursor.
- `dd`: deletes (cuts) the current line. `3dd` deletes three lines.
- `dw`: deletes to the start of the next word.
- `yy`: copies the current line. In Vim, copying is called "yanking".
- `p`: pastes after the cursor, or below the current line for whole lines.
- `u`: undoes the last change. `Ctrl+r` redoes it.

### 6. Search and replace

In Normal mode, type `/` and the text you are looking for, then press `Enter`:

```text
/error
```

Press `n` to go to the next match and `N` to go to the previous one. To replace every `http` with `https` in the whole file, type:

```text
:%s/http/https/g
```

### 7. Open a file at a specific line

```bash
vim +42 script.sh
```

This is useful when an error message tells you the line number.

### 8. Edit a system file

```bash
sudo vim /etc/hosts
```

Files in `/etc` belong to root. Without `sudo`, Vim opens the file in read-only mode and you see `E45: 'readonly' option is set` when you try to save.

## Tips and common mistakes

- If you are lost, press `Esc` two times. This always brings you back to Normal mode. Then type `:q!` and press `Enter` to quit without saving.
- Vim commands are case sensitive. `o` and `O` do different things.
- If you open a file and see a message about a swap file (`.swp`), Vim was probably closed without saving, or the file is open in another window. Press `R` to recover the changes, or `E` to edit the file anyway.
- On a minimal system, only `vi` may be installed. The basic keys in this chapter work the same in `vi`.
- Some programs, such as `crontab -e` and `git commit`, open Vim by default. Now you know how to save (`:wq`) and quit (`:q!`).

## Try it yourself

1. Run `vimtutor`. It is a 30-minute lesson that comes with Vim and teaches the basics step by step.
2. Run `vim practice.txt`, type two lines in Insert mode, and save with `:wq`.
3. Open the file again, delete the first line with `dd`, undo it with `u`, and quit with `:q!`.

## Going further

- Put your settings in `~/.vimrc`. For example, `set number` shows line numbers and `syntax on` turns on colors.
- `:set paste` before you paste text from outside Vim keeps the indentation correct in older versions.
- `:help` opens the built-in manual. Type `:q` to close it.
- [vim.org](https://www.vim.org/) is the official Vim website, with documentation and downloads.

## Related commands

- `nano`: a simpler terminal editor that shows its shortcuts on the screen.
- `vimtutor`: starts the interactive Vim lesson.
- `vimdiff`: compares files side by side, the same as `vim -d`.
- `less`: shows a file one screen at a time without editing it.
