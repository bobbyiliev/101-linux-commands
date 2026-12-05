# The `ifconfig` command

The `ifconfig` command shows and changes the settings of network interfaces, such as their IP addresses and whether they are up or down.

## What it does

A network interface is a connection point between your computer and a network, for example a wired card (`eth0`, `enp3s0`), a Wi-Fi card (`wlan0`, `wlp2s0`) or the loopback interface (`lo`), which your computer uses to talk to itself.

With no arguments, `ifconfig` lists the interfaces that are up, with their IP address, netmask, MAC address and traffic counters. With an interface name and settings, it changes that interface, for example its IP address or MTU.

`ifconfig` comes from the old `net-tools` package. Current Linux systems use the `ip` command instead, and many of them no longer install `net-tools` by default. You still see `ifconfig` in older guides, so it helps to know how to read its output. Each example below also shows the matching `ip` command. If you need `ifconfig`, install it with `sudo apt install net-tools` on Ubuntu and Debian, or `sudo dnf install net-tools` on Fedora and RHEL.

## Syntax

```bash
ifconfig [-a] [-s] [INTERFACE]
sudo ifconfig INTERFACE [ADDRESS] [SETTINGS]
```

- `INTERFACE` is the name of the interface, such as `eth0`. Without it, `ifconfig` shows all active interfaces.
- `ADDRESS` is the IP address to give the interface.
- `SETTINGS` are keywords such as `up`, `down`, `netmask` or `mtu`. Changing settings needs root rights.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-a` | | Shows all interfaces, also the ones that are down |
| `-s` | | Shows a short table with one line per interface |
| `-v` | | Shows more details about errors |
| `up` | | Turns the interface on |
| `down` | | Turns the interface off |
| `netmask MASK` | | Sets the netmask, for example `255.255.255.0` |
| `mtu SIZE` | | Sets the largest packet size the interface sends |
| `hw ether MAC` | | Changes the MAC (hardware) address |
| `promisc` | | Receives all packets on the network, also the ones meant for other computers. `-promisc` turns it off |

## Examples

### 1. Show the active interfaces

```bash
ifconfig
```

Example output:

```text
eth0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500
        inet 192.168.1.20  netmask 255.255.255.0  broadcast 192.168.1.255
        ether ba:9b:a4:d1:54:9a  txqueuelen 1000  (Ethernet)
        RX packets 18523  bytes 21544810 (21.5 MB)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 9120  bytes 1033211 (1.0 MB)
        TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0

lo: flags=73<UP,LOOPBACK,RUNNING>  mtu 65536
        inet 127.0.0.1  netmask 255.0.0.0
        inet6 ::1  prefixlen 128  scopeid 0x10<host>
        loop  txqueuelen 1000  (Local Loopback)
```

For each interface you see:

- `flags`: the state. `UP` means the interface is on, and `RUNNING` means it has a link.
- `inet`: the IPv4 address, netmask and broadcast address. `inet6` is the IPv6 address.
- `ether`: the MAC address.
- `RX` and `TX`: the packets and bytes received and sent, and any errors.

The same information with `ip`:

```bash
ip addr show
```

### 2. Show one interface

```bash
ifconfig eth0
```

With `ip`:

```bash
ip addr show eth0
```

### 3. Show all interfaces, also the ones that are down

```bash
ifconfig -a
```

With `ip`:

```bash
ip link show
```

### 4. Show a short summary

```bash
ifconfig -s
```

Example output:

```text
Iface      MTU    RX-OK RX-ERR RX-DRP RX-OVR    TX-OK TX-ERR TX-DRP TX-OVR Flg
eth0      1500    18523      0      0 0          9120      0      0      0 BMRU
lo       65536        0      0      0 0             0      0      0      0 LRU
```

With `ip`, the closest short form is:

```bash
ip -br addr
```

### 5. Turn an interface off and on

```bash
sudo ifconfig eth0 down
sudo ifconfig eth0 up
```

With `ip`:

```bash
sudo ip link set eth0 down
sudo ip link set eth0 up
```

### 6. Give an interface an IP address

```bash
sudo ifconfig eth0 192.168.1.50 netmask 255.255.255.0
```

With `ip`, you write the netmask as a prefix length (`/24` is the same as `255.255.255.0`):

```bash
sudo ip addr add 192.168.1.50/24 dev eth0
```

### 7. Change the MTU

```bash
sudo ifconfig eth0 mtu 1400
```

With `ip`:

```bash
sudo ip link set eth0 mtu 1400
```

## Tips and common mistakes

- If you see `ifconfig: command not found`, the `net-tools` package is not installed. Use `ip addr` instead.
- Changes made with `ifconfig` (or `ip`) are lost when you restart the computer. To make them permanent, use your system's network settings, such as NetworkManager (`nmcli`) or Netplan on Ubuntu.
- Do not turn off the interface you use to connect to a remote server. You lose the connection and cannot turn it on again from there.
- Interface names differ between systems. Run `ifconfig -a` or `ip link` first to see the real names, such as `enp3s0` or `wlp2s0`.
- `ifconfig` shows only one IPv4 address per interface. If an interface has more than one address, only `ip addr` shows all of them.

## Try it yourself

1. Run `ifconfig` (or `ip addr` if `ifconfig` is not installed) and find your IP address.
2. Find the MAC address of your main network interface.
3. Run `ifconfig lo` and `ip addr show lo` and compare the output.

## Related commands

- `ip`: the current tool to show and change interfaces, addresses and routes.
- `ss`: shows network connections. It replaces `netstat`.
- `nmcli`: changes network settings through NetworkManager, and keeps them after a restart.
- `ping`: checks whether another host answers.
