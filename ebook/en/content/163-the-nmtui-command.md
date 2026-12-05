# The `nmtui` command

The `nmtui` command opens a menu in the terminal where you can set up network connections, Wi-Fi and the host name through NetworkManager.

## What it does

`nmtui` means NetworkManager Text User Interface. It shows menus, lists and forms inside the terminal, and you move around with the keyboard. It does the same job as `nmcli`, but you do not need to remember any commands or setting names.

This is useful on servers and other systems without a graphical desktop, or in an SSH session. With `nmtui` you can:

- Create, change and delete connections (wired, Wi-Fi, VPN and more).
- Set a static IP address, gateway and DNS servers.
- Turn connections on and off, and connect to Wi-Fi networks.
- Change the host name (the name of your computer on the network).

With no arguments, `nmtui` opens the main menu. Changes you save are kept after a restart. NetworkManager must be installed and running. `nmtui` is part of the `network-manager` package on Ubuntu and Debian, and of the `NetworkManager-tui` package on Fedora and RHEL.

## Syntax

```bash
nmtui [edit [CONNECTION] | connect [CONNECTION] | hostname [NAME]]
```

- `edit` opens the "Edit a connection" screen. With a connection name, it opens that connection directly.
- `connect` opens the "Activate a connection" screen. With a connection name, it turns that connection on directly.
- `hostname` opens the "Set system hostname" screen. With a name, it sets the host name directly.

## Examples

### 1. Open the main menu

```bash
sudo nmtui
```

Example output:

```text
┌─┤ NetworkManager TUI ├──┐
│                         │
│ Please select an option │
│                         │
│ Edit a connection       │
│ Activate a connection   │
│ Set system hostname     │
│ Radio                   │
│                         │
│ Quit                    │
│                         │
│                    <OK> │
│                         │
└─────────────────────────┘
```

Use the arrow keys to choose an item and press `Enter`. Older versions do not have the `Radio` item.

### 2. Set a static IP address

```bash
sudo nmtui edit
```

1. Choose your connection, for example `Wired connection 1`, and select `<Edit...>`.
2. Next to `IPv4 CONFIGURATION`, change `<Automatic>` to `<Manual>` and select `<Show>`.
3. Fill in the fields, for example:
   - `Addresses`: `192.168.1.50/24`
   - `Gateway`: `192.168.1.1`
   - `DNS servers`: `1.1.1.1`
4. Go to `<OK>` at the bottom and press `Enter`.

The new settings are saved, but they are used only after the connection is turned on again (see the next example).

### 3. Turn a connection off and on

```bash
sudo nmtui connect
```

Choose the connection and select `<Deactivate>`, then select `<Activate>`. Active connections have a `*` in front of their name.

### 4. Connect to a Wi-Fi network

```bash
nmtui connect
```

The list shows the Wi-Fi networks in range under your Wi-Fi device. Choose one, select `<Activate>` and type the password when `nmtui` asks for it.

### 5. Open one connection directly

```bash
sudo nmtui edit "Wired connection 1"
```

This skips the list and opens the form for this connection.

### 6. Change the host name

```bash
sudo nmtui hostname
```

Type the new name and select `<OK>`. The new name is used right away. New terminal windows show it in the prompt.

## Tips and common mistakes

- Move with the arrow keys or `Tab`. Press `Enter` to select a button and `Space` to tick a checkbox. Press `Esc` to go back or close a screen.
- If the screen looks broken, make the terminal window larger. `nmtui` needs a minimum size to draw its menus.
- Be careful when you change the connection you use to reach a remote server over SSH. A wrong address or gateway cuts your connection, and you cannot fix it from there.
- If `nmtui` shows no devices, NetworkManager does not manage them. Ubuntu Server, for example, uses Netplan with `systemd-networkd` by default. Check with `nmcli device status`.
- If you see `command not found`, install the package named above.

## Try it yourself

1. Run `nmtui` and look at the main menu. Choose `Quit` to leave without changes.
2. Run `nmtui connect` and find which connections are active (they have a `*`).
3. Run `nmtui edit`, open a connection and look at its IPv4 settings. Select `<Cancel>` to leave without saving.

## Related commands

- `nmcli`: the command-line tool for NetworkManager, useful in scripts.
- `ip`: shows interfaces, addresses and routes.
- `hostnamectl`: shows and changes the host name.
- `ping`: checks whether a host answers.
