# The `ip` command

The `ip` command shows and changes network settings on Linux, such as interfaces, IP addresses and routes.

## What it does

`ip` is the standard network tool on current Linux systems. It is part of the `iproute2` package, which is installed by default on almost every distribution. It replaces older tools from the `net-tools` package: `ifconfig` (interfaces and addresses), `route` (routes) and `arp` (neighbors).

`ip` works on objects. You name the object first and then what you want to do with it. The objects a beginner uses most are:

- `addr` (or `a`): IP addresses on the interfaces.
- `link` (or `l`): the network interfaces themselves, for example `eth0` or `wlan0`.
- `route` (or `r`): the routing table, which tells the system where to send packets.
- `neigh` (or `n`): the neighbor table (ARP cache), which links IP addresses on your local network to MAC addresses.

If you leave out the command, `ip` uses `show`, so `ip addr` and `ip addr show` do the same thing. Anyone can show settings. Changing them needs root rights, so you use `sudo`.

## Syntax

```bash
ip [OPTIONS] OBJECT [COMMAND] [ARGUMENTS]
```

- `OPTIONS` change the output, for example `-br` for a short form or `-4` for IPv4 only.
- `OBJECT` is what you want to work with, such as `addr`, `link`, `route` or `neigh`.
- `COMMAND` is the action, such as `show`, `add`, `del` or `set`. The default is `show`.
- `ARGUMENTS` give the details, such as an address or `dev eth0` for the interface.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-br` | `-brief` | Shows one short line per interface |
| `-c` | `-color` | Shows the output in color |
| `-4` | | Shows IPv4 only |
| `-6` | | Shows IPv6 only |
| `-s` | `-statistics` | Shows traffic counters (packets, bytes, errors) |
| `-d` | `-details` | Shows more details |
| `-o` | `-oneline` | Prints each entry on one line, which is useful with `grep` |
| `-j` | `-json` | Prints the output as JSON, for scripts |
| `-p` | `-pretty` | Makes JSON output easier to read. Use it with `-j` |
| `-h` | `-human-readable` | Shows statistics with units such as `K` and `M`. Use it with `-s` |

## Examples

### 1. Show your IP addresses

```bash
ip addr
```

Example output:

```text
1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
       valid_lft forever preferred_lft forever
    inet6 ::1/128 scope host
       valid_lft forever preferred_lft forever
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc fq_codel state UP group default qlen 1000
    link/ether ba:9b:a4:d1:54:9a brd ff:ff:ff:ff:ff:ff
    inet 192.168.1.20/24 brd 192.168.1.255 scope global eth0
       valid_lft forever preferred_lft forever
```

Each interface starts with a number and its name. Look for these parts:

- `state UP`: the interface is on and has a link.
- `link/ether`: the MAC address.
- `inet`: the IPv4 address. `/24` is the prefix length, the same as the netmask `255.255.255.0`.
- `inet6`: the IPv6 address.

### 2. Show a short overview

```bash
ip -br addr
```

Example output:

```text
lo               UNKNOWN        127.0.0.1/8 ::1/128
eth0             UP             192.168.1.20/24
```

This is the fastest way to see your interfaces and addresses. `ip -br link` shows the MAC addresses instead.

### 3. Show the routing table

```bash
ip route
```

Example output:

```text
default via 192.168.1.1 dev eth0
192.168.1.0/24 dev eth0 proto kernel scope link src 192.168.1.20
```

The `default` line shows your default gateway (usually your router). Packets for any address that has no other route go there.

### 4. Find the route to one address

```bash
ip route get 8.8.8.8
```

Example output:

```text
8.8.8.8 via 192.168.1.1 dev eth0 src 192.168.1.20 uid 1000
    cache
```

This tells you which interface and gateway the system uses to reach `8.8.8.8`, and which of your addresses it sends from.

### 5. Turn an interface off and on

```bash
sudo ip link set eth0 down
sudo ip link set eth0 up
```

### 6. Add and remove an IP address

```bash
sudo ip addr add 192.168.1.50/24 dev eth0
sudo ip addr del 192.168.1.50/24 dev eth0
```

An interface can have more than one address. Adding a new one does not remove the old one.

### 7. Add a route

```bash
sudo ip route add 10.10.0.0/16 via 192.168.1.254
sudo ip route del 10.10.0.0/16
```

The first command sends all traffic for `10.10.0.0/16` through the router `192.168.1.254`. The second command removes the route again.

### 8. Show the neighbor table

```bash
ip neigh
```

Example output:

```text
192.168.1.1 dev eth0 lladdr ca:2b:e8:a7:94:d8 REACHABLE
```

This shows the devices on your local network that your computer talked to recently, with their MAC addresses.

## Tips and common mistakes

- Changes made with `ip` are lost when you restart the computer. To keep them, use your system's network settings, such as NetworkManager (`nmcli`), Netplan on Ubuntu, or the files in `/etc/network/` on Debian.
- Be careful on remote servers. If you turn off or change the interface you are connected through, you lose your SSH connection.
- `ip` accepts short forms of objects and commands: `ip a` is `ip addr`, `ip r` is `ip route`, `ip l` is `ip link`.
- Interface names differ between systems. Run `ip link` first to see the real names, such as `enp3s0` or `wlp2s0`.

- If you know the old `net-tools` commands, these are the `ip` versions: `ifconfig` is `ip addr`, `ifconfig eth0 up` is `ip link set eth0 up`, `route -n` is `ip route`, `arp -n` is `ip neigh`, and `netstat -i` is `ip -s link`.

## Try it yourself

1. Run `ip -br addr` and find your IP address.
2. Run `ip route` and find your default gateway. Then run `ping -c 3` with that address.
3. Run `ip -s -h link show lo` and look at the traffic counters.

## Going further

- `ip -j -p addr` prints JSON. Combine it with `jq` in scripts.
- `ip monitor` shows changes to interfaces, addresses and routes as they happen.
- `ip netns` manages network namespaces (separate network stacks, used by containers).
- `ip link add` creates virtual interfaces, for example a VLAN (`type vlan`), a bridge (`type bridge`) or a pair of connected interfaces (`type veth`).
- `ip rule` and `ip route ... table N` let you use more than one routing table.

## Related commands

- `ss`: shows network connections and listening ports.
- `ping`: checks whether a host answers.
- `nmcli`: changes network settings through NetworkManager, and keeps them after a restart.
- `ifconfig`: the older tool that `ip addr` and `ip link` replace.
