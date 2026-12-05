# The `sl` command

The `sl` command shows an animated steam locomotive that drives across your terminal.

## What it does

`sl` is a joke program. Its name is `ls` with the letters swapped. It was written for people who often type `sl` when they mean `ls`. Instead of an error message, they see a train move across the screen.

The animation takes a few seconds. While it runs, `sl` ignores `Ctrl+C`, so you have to wait until the train has passed. `sl` has no practical use. It is a safe and fun way to see that a program can draw on the whole terminal.

![The sl command](https://i.imgur.com/CInBHak.png)

`sl` is not installed by default. Install the `sl` package:

```bash
sudo apt install sl      # Ubuntu and Debian
sudo dnf install sl      # Fedora
```

On Ubuntu and Debian, the program is installed in `/usr/games`. If your shell cannot find `sl` after the installation, open a new terminal or run `/usr/games/sl`.

## Syntax

```bash
sl [OPTIONS]
```

- `OPTIONS` change the train. With no options, a large steam locomotive drives from right to left.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-a` | | Shows people on the train who call for help |
| `-l` | | Shows a smaller train |
| `-F` | | Makes the train fly up the screen |
| `-c` | | Shows a different locomotive (the C51) |

## Examples

### 1. Run the train

```bash
sl
```

### 2. Combine options

```bash
sl -aF
```

The train flies, and people on it call for help.

## Related commands

- `ls`: lists files. This is the command you probably meant to type.
- `cmatrix`: shows falling characters like in the film "The Matrix".
- `banner`: prints text in large letters.
