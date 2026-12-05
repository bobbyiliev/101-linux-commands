# The `nano` command

The `nano` command opens a simple text editor in the terminal, where you can create and edit text files.

## What it does

`nano` is the easiest terminal text editor for beginners. You type text as in any normal editor, and the most important keyboard shortcuts are always shown at the bottom of the screen. Use it to edit configuration files, write short notes or scripts, or change files on a remote server over SSH.

When you run `nano FILE`, it opens the file. If the file does not exist, `nano` creates it when you save. With no file name, `nano` opens an empty buffer (an unsaved text area) and asks for a name when you save.

`nano` is installed on Ubuntu, Debian and Fedora by default. If it is missing, install it with `sudo apt install nano` or `sudo dnf install nano`.

In the help lines at the bottom of the screen, `^` means the `Ctrl` key and `M-` means the `Alt` key. So `^X` means `Ctrl+X`, and `M-U` means `Alt+U`. The most useful shortcuts are:

| Shortcut | What it does |
|:---|:---|
| `Ctrl+S` | Saves the file |
| `Ctrl+O` | Saves the file under a name you choose ("Write Out") |
| `Ctrl+X` | Closes the file and exits. Asks whether to save if there are changes |
| `Ctrl+K` | Cuts the current line |
| `Ctrl+U` | Pastes the last cut text |
| `Alt+6` | Copies the current line |
| `Ctrl+W` | Searches for text ("Where Is") |
| `Ctrl+\` | Searches and replaces text |
| `Ctrl+/` or `Ctrl+_` | Goes to a line number |
| `Alt+U` | Undoes the last action |
| `Alt+E` | Redoes the last undone action |
| `Ctrl+G` | Shows the help screen |

## Syntax

```bash
nano [OPTIONS] [+LINE[,COLUMN]] [FILE...]
```

- `OPTIONS` change how the editor looks and behaves.
- `+LINE,COLUMN` places the cursor on a line (and column) when the file opens.
- `FILE` is the file to open or create. You can open several files.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-l` | `--linenumbers` | Shows line numbers on the left |
| `-v` | `--view` | Opens the file in read-only mode |
| `-m` | `--mouse` | Lets you use the mouse to place the cursor |
| `-i` | `--autoindent` | Starts new lines with the same indentation as the line before |
| `-E` | `--tabstospaces` | Types spaces instead of a tab character when you press `Tab` |
| `-T N` | `--tabsize=N` | Makes a tab `N` columns wide |
| `-B` | `--backup` | Keeps a backup of the old file, with `~` at the end of the name |
| `-c` | `--constantshow` | Always shows the cursor position at the bottom |
| `-S` | `--softwrap` | Shows long lines on several screen rows |
| `-V` | `--version` | Shows the version and exits |

## Examples

### 1. Create or open a file

```bash
nano notes.txt
```

Example output:

```text
  GNU nano 7.2                        notes.txt



                                  [ New File ]
^G Help      ^O Write Out ^W Where Is  ^K Cut       ^T Execute   ^C Location
^X Exit      ^R Read File ^\ Replace   ^U Paste     ^J Justify   ^/ Go To Line
```

The top line shows the file name. The two lines at the bottom show the main shortcuts. Start typing to add text.

### 2. Save and exit

1. Press `Ctrl+X`.
2. `nano` asks `Save modified buffer?`. Press `Y` to save, or `N` to exit without saving.
3. `nano` shows the file name. Press `Enter` to keep it.

You can also press `Ctrl+S` at any time to save without exiting.

### 3. Edit a system file

```bash
sudo nano /etc/hosts
```

Files in `/etc` belong to root, so you need `sudo` to save changes. Without `sudo`, `nano` opens the file, but saving fails with `Permission denied`.

### 4. Open a file at a specific line

```bash
nano +25 script.sh
```

The cursor starts on line 25. This is useful when an error message tells you the line number. Use `+25,10` to also go to column 10.

### 5. Show line numbers

```bash
nano -l script.sh
```

### 6. Look at a file without changing it

```bash
nano -v /etc/fstab
```

In view mode, you cannot change the text by mistake.

### 7. Move a line to another place

1. Put the cursor on the line and press `Ctrl+K` to cut it.
2. Move the cursor to the new place.
3. Press `Ctrl+U` to paste it.

Press `Ctrl+K` several times to cut several lines. `Ctrl+U` pastes all of them together.

### 8. Search and replace

1. Press `Ctrl+\`.
2. Type the text to find and press `Enter`.
3. Type the new text and press `Enter`.
4. Press `Y` to replace one match, or `A` to replace all of them.

## Tips and common mistakes

- If you cannot save a file, check the message at the bottom. `Permission denied` means you need to open the file with `sudo`.
- If `nano` disappears and the terminal shows `Stopped`, you pressed `Ctrl+Z`, which pauses the program. Type `fg` and press `Enter` to bring it back.
- Some programs, such as `crontab -e` and `git commit`, open the default editor. Set `nano` as the default with `export EDITOR=nano` in your `~/.bashrc`.
- The shortcut list at the bottom changes when you are in a prompt, such as the search prompt. Press `Ctrl+C` to cancel a prompt.

## Try it yourself

1. Run `nano practice.txt`, type three lines of text, and save with `Ctrl+S`. Exit with `Ctrl+X`.
2. Open the file again with `nano -l practice.txt`. Cut the first line with `Ctrl+K` and paste it at the end with `Ctrl+U`.
3. Use `Ctrl+W` to search for a word in the file.

## Going further

- Settings that you want every time go into the file `~/.nanorc`. For example, add the line `set linenumbers` to always show line numbers.
- `Alt+A` starts a selection. Move the cursor to select text, then use `Ctrl+K` to cut it or `Alt+6` to copy it.
- `nano` shows colors for many file types, such as shell scripts and Python files. The color rules are in `/usr/share/nano/`.

## Related commands

- `vim`: a more advanced terminal editor with different modes.
- `cat`: prints a whole file to the terminal.
- `less`: shows a long file one screen at a time.
- `touch`: creates an empty file.
