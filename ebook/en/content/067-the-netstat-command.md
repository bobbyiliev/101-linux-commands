# The `netstat` command

The `netstat` command shows network connections, listening ports, the routing table and network statistics.

## What it does

The name `netstat` means "network statistics". Its most common use is to see which programs are listening on which ports, and which connections are open between your computer and other hosts. It can also show the routing table and the traffic counters of each interface.

With no options, `netstat` lists the open connections, including local Unix sockets (connections between programs on the same computer). This list is usually long, so most people add options such as `-t` (TCP), `-u` (UDP), `-l` (listening) and `-n` (numbers instead of names).

`netstat` comes from the old `net-tools` package. Current Linux systems use `ss` for connections and `ip` for routes and interfaces, and many of them no longer install `net-tools` by default. Each example below also shows the matching `ss` or `ip` command. If you need `netstat`, install it with `sudo apt install net-tools` on Ubuntu and Debian, or `sudo dnf install net-tools` on Fedora and RHEL.

## Syntax

```bash
netstat [OPTIONS]
```

- `OPTIONS` choose what to show (connections, routes, interfaces or statistics) and how to show it. You can combine short options, for example `netstat -tulpn`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-t` | `--tcp` | Shows TCP connections |
| `-u` | `--udp` | Shows UDP connections |
| `-l` | `--listening` | Shows only ports that are waiting for connections (listening) |
| `-a` | `--all` | Shows listening ports and open connections |
| `-n` | `--numeric` | Shows numbers for addresses and ports instead of names |
| `-p` | `--programs` | Shows the process ID and name of the program that owns each connection |
| `-r` | `--route` | Shows the routing table |
| `-i` | `--interfaces` | Shows a table of network interfaces with traffic counters |
| `-s` | `--statistics` | Shows statistics for each protocol |
| `-c` | `--continuous` | Repeats the output every second |

## Examples

### 1. Show which programs are listening on which ports

```bash
sudo netstat -tulpn
```

Example output:

```text
Active Internet connections (only servers)
Proto Recv-Q Send-Q Local Address           Foreign Address         State       PID/Program name
tcp        0      0 0.0.0.0:22              0.0.0.0:*               LISTEN      812/sshd
tcp        0      0 127.0.0.1:3306          0.0.0.0:*               LISTEN      1044/mysqld
tcp6       0      0 :::80                   :::*                    LISTEN      950/nginx
udp        0      0 127.0.0.53:53           0.0.0.0:*                           640/systemd-resolve
```

This is the most common use of `netstat`. The options mean TCP (`-t`), UDP (`-u`), listening (`-l`), programs (`-p`) and numeric (`-n`). You need `sudo` to see the program names of processes that other users own.

In the `Local Address` column, `0.0.0.0` or `:::` means the port is open on all addresses. `127.0.0.1` means only programs on the same computer can connect.

The same with `ss`:

```bash
sudo ss -tulpn
```

### 2. Show all TCP connections

```bash
netstat -tan
```

Example output:

```text
Active Internet connections (servers and established)
Proto Recv-Q Send-Q Local Address           Foreign Address         State
tcp        0      0 0.0.0.0:22              0.0.0.0:*               LISTEN
tcp        0      0 192.168.1.20:22         192.168.1.15:51544      ESTABLISHED
```

`ESTABLISHED` means the connection is open and active. The same with `ss`:

```bash
ss -tan
```

### 3. Find which program uses a port

```bash
sudo netstat -tulpn | grep ':80 '
```

The same with `ss`, which can filter by port on its own:

```bash
sudo ss -tlpn 'sport = :80'
```

### 4. Show the routing table

```bash
netstat -rn
```

Example output:

```text
Kernel IP routing table
Destination     Gateway         Genmask         Flags   MSS Window  irtt Iface
0.0.0.0         192.168.1.1     0.0.0.0         UG        0 0          0 eth0
192.168.1.0     0.0.0.0         255.255.255.0   U         0 0          0 eth0
```

The line with destination `0.0.0.0` is the default route. The same with `ip`:

```bash
ip route
```

### 5. Show traffic for each interface

```bash
netstat -i
```

Example output:

```text
Kernel Interface table
Iface             MTU    RX-OK RX-ERR RX-DRP RX-OVR    TX-OK TX-ERR TX-DRP TX-OVR Flg
eth0             1500    18523      0      0 0          9120      0      0      0 BMRU
lo              65536      220      0      0 0           220      0      0      0 LRU
```

`RX` is received traffic and `TX` is sent traffic. The same with `ip`:

```bash
ip -s link
```

### 6. Show protocol statistics

```bash
netstat -s
```

This prints counters for IP, ICMP, TCP and UDP, such as the number of failed connection attempts. The same with `ss` (summary only):

```bash
ss -s
```

## Tips and common mistakes

- If you see `netstat: command not found`, the `net-tools` package is not installed. Use `ss` and `ip` instead.
- Without `-n`, `netstat` looks up names for every address and port, which can be slow. Add `-n` when the output takes a long time.
- Without `sudo`, the `PID/Program name` column shows `-` for processes that belong to other users.
- The options of `ss` are almost the same as the options of `netstat`, so `netstat -tulpn` becomes `ss -tulpn`.

## Try it yourself

1. Run `sudo netstat -tulpn` (or `sudo ss -tulpn`) and find which program listens on port 22, if any.
2. Run `netstat -rn` and `ip route` and compare the default gateway in both.
3. Open a website in your browser and run `ss -tn` to see the open connections.

## Related commands

- `ss`: shows sockets and connections. It replaces `netstat`.
- `ip`: shows interfaces, addresses and routes.
- `lsof`: shows open files, including network connections.
- `nc`: opens TCP and UDP connections for testing.
