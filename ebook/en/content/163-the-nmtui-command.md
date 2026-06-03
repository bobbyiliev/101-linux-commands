# The `nmtui` command

The `nmtui` command opens NetworkManager's text user interface for configuring network connections in Linux.
It is useful on servers and systems without a graphical desktop environment.

### Examples:

1. Open the main menu interface:

```bash
nmtui
```

2. Edit a network connection:

```bash
nmtui edit
```

3. Activate or deactivate a connection:

```bash
nmtui connect
```

4. Set or change the system hostname:

```bash
nmtui hostname
```

5. Connect to a specific Wi-Fi network:

```bash
nmtui connect "MyWiFiNetwork"
```

### Syntax:

```
nmtui [command]
```

### Common Commands:

|**Command**|**Description**|
|:---|:---|
|`nmtui`|Launch the interactive main menu|
|`nmtui edit`|Open the "Edit a connection" screen|
|`nmtui connect`|Open the "Activate a connection" screen|
|`nmtui hostname`|Open the "Set system hostname" dialog|
|`nmtui connect <SSID>`|Connect to a specific Wi-Fi network|
|`nmtui help`|Display basic usage help|

### Interface Navigation:

- Use the arrow keys or `Tab` to move between fields.
- Press `Enter` to select an option.
- Press `Space` to toggle checkboxes or options.
- Press `Esc` or select `Quit` to exit safely.

### Troubleshooting:

|**Issue**|**Possible Solution**|
|:---|:---|
|`nmtui` command not found|Install NetworkManager TUI: `sudo apt install network-manager` on Debian/Ubuntu or `sudo dnf install NetworkManager-tui` on Fedora/RHEL-based systems|
|Changes do not take effect|Restart NetworkManager with `sudo systemctl restart NetworkManager`|
|Interface not showing|Ensure the interface is managed by NetworkManager|
|Wi-Fi missing|Check that wireless drivers are installed and `nmcli device status` shows the Wi-Fi adapter|
