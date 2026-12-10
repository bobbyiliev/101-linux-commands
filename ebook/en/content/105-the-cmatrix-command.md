# The `cmatrix` command

The `cmatrix` command fills your terminal with falling green characters, like the screens in the film "The Matrix".

## What it does

`cmatrix` is a fun program. It draws columns of characters that fall down the terminal until you press `q`. It does not do any useful work. People use it as a screen saver for a terminal, or to show how a program can draw on the whole screen.

![The cmatrix command](https://i.imgur.com/h5ZKcKQ.png)

`cmatrix` is not installed by default. Install the `cmatrix` package (see the `apt` chapter for more about installing packages):

```bash
sudo apt install cmatrix      # Ubuntu and Debian
sudo dnf install cmatrix      # Fedora
```

## Syntax

```bash
cmatrix [OPTIONS]
```

- `OPTIONS` change the color, speed and style. With no options, `cmatrix` shows green characters until you press `q` or `Ctrl+C`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-C COLOR` | | Uses this color: `green`, `red`, `blue`, `white`, `yellow`, `cyan`, `magenta` or `black` |
| `-b` | | Shows some characters in bold |
| `-B` | | Shows all characters in bold |
| `-u DELAY` | | Sets the speed, from `0` (fastest) to `10` (slowest). The default is `4` |
| `-a` | | Lets the columns fall at different speeds |
| `-s` | | Screen saver mode. Quits at the first key you press |
| `-r` | | Rainbow mode. Uses many colors |
| `-h` | | Shows the list of options |

## Examples

### 1. Start `cmatrix`

```bash
cmatrix
```

Press `q` to quit.

### 2. Use another color

```bash
cmatrix -C red
```

![cmatrix in red](https://i.imgur.com/PwMXSVx.png)

### 3. Make it slower and bold

```bash
cmatrix -b -u 8
```

### 4. Use it as a screen saver

```bash
cmatrix -s
```

Any key stops it.

## Related commands

- `sl`: shows a steam locomotive that drives across the terminal.
- `banner`: prints text in large letters.
- `clear`: clears the terminal.
