# The `xeyes` command

The `xeyes` command opens a small window with two eyes that follow your mouse pointer.

## What it does

`xeyes` is a small graphical program from the X Window System, the system that draws windows on many Linux desktops. It shows a pair of eyes. When you move the mouse, the eyes look at the pointer.

It looks like a toy, but it has some uses:

- It helps you find the mouse pointer on a large screen or on several monitors.
- It is a quick test that graphical programs work, for example over SSH with X forwarding (`ssh -X`).
- On desktops that use Wayland, the eyes move only when the pointer is over a window from an X11 program. This shows you which programs run through XWayland (the X11 support layer of Wayland).

`xeyes` needs a graphical desktop. It does not work on a server without a display, and there is no text output to show here.

`xeyes` is not always installed. Install it with:

```bash
sudo apt install x11-apps      # Ubuntu and Debian
sudo dnf install xeyes         # Fedora
```

## Syntax

```bash
xeyes [OPTIONS]
```

- `OPTIONS` change the window, for example its size and position. With no options, `xeyes` opens a small window that you can move and resize.

## Examples

### 1. Open the eyes

```bash
xeyes &
```

The `&` runs `xeyes` in the background, so you can keep using the terminal. Close the window to quit.

### 2. Set the size and position

```bash
xeyes -geometry 300x200+50+50 &
```

The window is 300 pixels wide and 200 pixels high, 50 pixels from the left and top edges of the screen.

### 3. Test X forwarding over SSH

```bash
ssh -X alex@server.example.com xeyes
```

If the eyes appear on your local screen, graphical programs from the server can show their windows on your computer.

## Tips and common mistakes

- `Error: Can't open display` means there is no graphical display. Run `xeyes` from a terminal on your desktop, or use `ssh -X` when you connect to a server.

## Related commands

- `xclock`: shows a clock in a window. It is in the same `x11-apps` package on Ubuntu and Debian.
- `ssh`: connects to another computer. The `-X` option forwards graphical programs.
