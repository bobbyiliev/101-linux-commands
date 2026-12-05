# The `nmcli` command

The `nmcli` command shows and changes network settings through NetworkManager, including wired, Wi-Fi and VPN connections.

## What it does

NetworkManager is a service (a program that runs in the background) that manages network connections on most Linux desktops and on many servers, for example on Fedora, RHEL and Ubuntu Desktop. `nmcli` is its command-line tool. The name means NetworkManager Command Line Interface.

NetworkManager works with two main things:

- A device is a network interface, such as `enp3s0` (wired) or `wlp2s0` (Wi-Fi).
- A connection is a saved set of settings (a profile), such as a Wi-Fi network name and password, or a static IP address. A connection is used on a device.

Changes you make with `nmcli` are saved, so they stay after a restart. This is the main difference from `ip`, whose changes are lost. With no arguments, `nmcli` prints a short overview of all devices and their addresses.

`nmcli` is part of NetworkManager. Install it with `sudo apt install network-manager` on Ubuntu and Debian, or `sudo dnf install NetworkManager` on Fedora and RHEL. Ubuntu Server uses Netplan with `systemd-networkd` by default, so `nmcli` may show its devices as `unmanaged` there.

## Syntax

```bash
nmcli [OPTIONS] OBJECT [COMMAND] [ARGUMENTS]
```

- `OPTIONS` change the output, for example `-t` for script-friendly output.
- `OBJECT` is what you work with. The most common ones are `general`, `device`, `connection`, `radio` and `networking`. You can shorten them, for example `nmcli d` for `nmcli device` and `nmcli c` for `nmcli connection`.
- `COMMAND` is the action, such as `status`, `show`, `up`, `down` or `modify`.
- `ARGUMENTS` give the details, such as a connection name.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-f FIELDS` | `--fields FIELDS` | Shows only the listed fields (columns) |
| `-g FIELDS` | `--get-values FIELDS` | Prints only the values of the listed fields, without headers |
| `-t` | `--terse` | Prints short output for scripts, with fields separated by `:` |
| `-p` | `--pretty` | Prints output with headers and aligned columns |
| `-m MODE` | `--mode MODE` | Sets the output mode to `tabular` or `multiline` |
| `-c WHEN` | `--colors WHEN` | Turns colors on (`yes`), off (`no`) or `auto` |
| `-a` | `--ask` | Asks for missing values, such as a Wi-Fi password |
| `-s` | `--show-secrets` | Shows passwords in the output |
| `-w SECONDS` | `--wait SECONDS` | Waits at most `SECONDS` for an action to finish |
| `-v` | `--version` | Shows the version |

## Examples

### 1. Show the status of your devices

```bash
nmcli device status
```

Example output:

```text
DEVICE  TYPE      STATE                   CONNECTION
enp3s0  ethernet  connected               Wired connection 1
wlp2s0  wifi      connected               HomeWiFi
lo      loopback  connected (externally)  lo
```

Each line shows a device, its type, its state and the connection that uses it.

### 2. Show the saved connections

```bash
nmcli connection show
```

Example output:

```text
NAME                UUID                                  TYPE      DEVICE
HomeWiFi            4b2c8d1e-6f3a-4a57-9c2e-1d7b8e0f5a21  wifi      wlp2s0
Wired connection 1  a1f0c3d2-8b47-3e6c-b5a9-2f4e7d1c9b80  ethernet  enp3s0
OfficeWiFi          7e9d1a3b-5c2f-4d86-a0b1-3c4d5e6f7a8b  wifi      --
```

A connection with `--` in the `DEVICE` column is saved but not in use. Add `--active` to see only the active connections.

### 3. List the Wi-Fi networks around you

```bash
nmcli device wifi list
```

Example output:

```text
IN-USE  BSSID              SSID        MODE   CHAN  RATE        SIGNAL  BARS  SECURITY
*       A4:2B:B0:12:34:56  HomeWiFi    Infra  36    540 Mbit/s  82      ▂▄▆█  WPA2
        C8:3A:35:AB:CD:EF  OfficeWiFi  Infra  6     130 Mbit/s  54      ▂▄__  WPA2 WPA3
```

The `*` marks the network you are connected to. `SIGNAL` is the signal strength from 0 to 100.

### 4. Connect to a Wi-Fi network

```bash
nmcli --ask device wifi connect "HomeWiFi"
```

`nmcli` asks for the password and saves a new connection called `HomeWiFi`. You can also give the password on the command line with `password "PASSWORD"`, but then it is saved in your shell history.

### 5. Turn a connection off and on

```bash
nmcli connection down "HomeWiFi"
nmcli connection up "HomeWiFi"
```

### 6. Set a static IP address

```bash
sudo nmcli connection modify "Wired connection 1" ipv4.method manual ipv4.addresses 192.168.1.50/24 ipv4.gateway 192.168.1.1 ipv4.dns "1.1.1.1 8.8.8.8"
sudo nmcli connection up "Wired connection 1"
```

The first command changes the saved settings. The second command applies them. To go back to an address from the router (DHCP), set `ipv4.method auto` and clear the other values with `ipv4.addresses "" ipv4.gateway ""`.

### 7. Turn Wi-Fi off and on

```bash
nmcli radio wifi off
nmcli radio wifi on
```

Run `nmcli radio` to see the current state of the Wi-Fi and mobile radios.

### 8. Show one value for a script

```bash
nmcli -g IP4.ADDRESS device show enp3s0
```

Example output:

```text
192.168.1.50/24
```

## Tips and common mistakes

- Put connection names with spaces in quotes, for example `"Wired connection 1"`.
- Be careful when you change the connection you use to reach a remote server over SSH. A wrong address or gateway cuts your connection, and you cannot fix it from there.
- A change made with `nmcli connection modify` does not take effect until you run `nmcli connection up` for that connection again.
- If a device shows `unmanaged`, NetworkManager does not control it. Another tool, such as Netplan or `systemd-networkd`, manages it.
- Reading settings works as a normal user. Changing system-wide settings can need `sudo`, depending on your system's rules.

## Try it yourself

1. Run `nmcli` with no arguments and find your IP address and DNS servers.
2. Run `nmcli device status` and `nmcli connection show` and match each device to its connection.
3. Run `nmcli general status` to see whether NetworkManager reports full internet connectivity.

## Going further

- `nmcli connection show "NAME"` prints every setting of one connection, such as `ipv4.dns` and `connection.autoconnect`.
- `nmcli connection add type ethernet ifname enp3s0 con-name office` creates a new connection.
- `nmcli device wifi hotspot ssid MyHotspot password "PASSWORD"` turns your Wi-Fi card into a hotspot.
- `nmcli monitor` shows changes to devices and connections as they happen.

## Related commands

- `nmtui`: a menu-based tool for NetworkManager in the terminal.
- `ip`: shows and changes interfaces, addresses and routes (changes are not saved).
- `ping`: checks whether a host answers.
- `hostnamectl`: shows and changes the host name.
