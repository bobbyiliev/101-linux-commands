# The `ifplugstatus` command

The `ifplugstatus` command shows whether a network interface has a physical link, for example whether a network cable is plugged in.

## What it does

A network interface can be turned on and still have no link. The most common reason is an unplugged or broken cable, or a switch port that is off. `ifplugstatus` checks the link of each interface and tells you if it detects one.

With no arguments, `ifplugstatus` checks every interface on the system. With an interface name, it checks only that interface. It only reads the status and does not change any settings, unless you use `-a`.

The output uses the old term "link beat", which comes from early Ethernet. On modern network cards, `link beat detected` means the same as "the link is up".

`ifplugstatus` is part of the `ifplugd` package. Install it with `sudo apt install ifplugd` on Ubuntu and Debian. Current Fedora and RHEL releases do not ship this package. There, use `ethtool` or `ip link` instead (see "Tips and common mistakes").

## Syntax

```bash
ifplugstatus [OPTIONS] [INTERFACE]
```

- `OPTIONS` change the output.
- `INTERFACE` is the name of the interface to check, such as `eth0` or `enp3s0`. Without it, `ifplugstatus` checks all interfaces.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-q` | `--quiet` | Prints nothing. Use the exit code to see the result |
| `-v` | `--verbose` | Shows the result of each method used to detect the link |
| `-a` | `--auto` | Turns the interface on (up) before it checks the link |
| `-V` | `--version` | Shows the version |
| `-h` | `--help` | Shows the help |

## Examples

### 1. Check all interfaces

```bash
ifplugstatus
```

Example output:

```text
lo: link beat detected
enp3s0: link beat detected
wlp2s0: unplugged
```

`link beat detected` means the interface has a link. `unplugged` means it has none.

### 2. Check one interface

```bash
ifplugstatus enp3s0
```

Example output:

```text
enp3s0: link beat detected
```

### 3. Use the result in a script

```bash
ifplugstatus -q enp3s0
echo $?
```

Example output:

```text
2
```

With `-q`, nothing is printed. The exit code (the number in `$?`) tells you the result:

- `2`: a link is detected.
- `3`: no link (unplugged).
- `1`: an error, for example the interface does not exist.

A script can check this code before it starts a network job:

```bash
ifplugstatus -q enp3s0
if [ $? -eq 2 ]; then
    echo "Cable connected"
fi
```

### 4. See how the link was detected

```bash
sudo ifplugstatus -v enp3s0
```

Example output:

```text
enp3s0:
    SIOCETHTOOL: link beat detected
    SIOCGMIIPHY: link beat detected
    Wireless failed.
    IFF_RUNNING: link beat detected
```

`ifplugstatus` tries several methods. Some of them need root rights, so they fail without `sudo`. The `Wireless failed.` line is normal for a wired card.

### 5. Watch the link while you plug in a cable

```bash
watch -n 1 ifplugstatus enp3s0
```

`watch` runs the command every second. Plug the cable in or out and see the status change. Press `Ctrl+C` to stop.

## Tips and common mistakes

- Use `ip -br link` to find the names of your interfaces. If you give a name that does not exist, `ifplugstatus` prints `Failure (No such device)`.
- An interface that is turned off (down) usually shows `unplugged`, even if the cable is in. Check with `ip link show INTERFACE` and look for `state UP`.
- On Wi-Fi interfaces the result is less useful, because there is no cable. Use `nmcli device status` to see if Wi-Fi is connected.
- Without `ifplugstatus`, you can check the link with `ip link show INTERFACE` (look for `LOWER_UP`) or `sudo ethtool INTERFACE` (look for `Link detected: yes`).

## Try it yourself

1. Run `ifplugstatus` and find which interfaces have a link.
2. Run `ifplugstatus -q lo; echo $?` and check that the exit code is `2`.
3. On a computer with a wired connection, run `watch -n 1 ifplugstatus` and unplug the cable for a few seconds.

## Related commands

- `ip`: shows interfaces, their state and their addresses.
- `ethtool`: shows and changes settings of network cards, including the link speed.
- `nmcli`: shows the state of devices managed by NetworkManager.
- `ping`: checks whether a host answers once the link is up.
