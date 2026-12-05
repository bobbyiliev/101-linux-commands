# The `traceroute` command

The `traceroute` command shows the path that network packets take from your computer to another host, one router at a time.

## What it does

Data on the internet travels through many routers before it reaches its destination. Each router on the way is called a hop. `traceroute` lists these hops in order and shows how long each one takes to answer.

It works by sending packets with a small time to live (TTL) value. The TTL is a counter that each router lowers by one. When it reaches zero, the router drops the packet and sends back an error message. `traceroute` starts with a TTL of 1, then 2, then 3, and so on, so each router on the path answers in turn.

Use `traceroute` when `ping` shows that a host is slow or unreachable and you want to know where on the path the problem starts. By default, it sends three UDP probes to each hop and stops after 30 hops.

`traceroute` is not always installed. Install it with `sudo apt install traceroute` on Ubuntu and Debian, or `sudo dnf install traceroute` on Fedora and RHEL.

## Syntax

```bash
traceroute [OPTIONS] HOST
```

- `OPTIONS` change the protocol, the number of probes, the timeouts and more.
- `HOST` is a host name such as `example.com` or an IP address such as `8.8.8.8`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-n` | | Shows IP addresses only and does not look up host names. This is faster |
| `-m NUM` | `--max-hops=NUM` | Stops after `NUM` hops (default is 30) |
| `-q NUM` | `--queries=NUM` | Sends `NUM` probes to each hop (default is 3) |
| `-w SECONDS` | `--wait=SECONDS` | Waits at most `SECONDS` for each answer (default is 5) |
| `-f NUM` | `--first=NUM` | Starts at hop `NUM` instead of hop 1 |
| `-I` | `--icmp` | Uses ICMP echo requests, like `ping`. Needs root |
| `-T` | `--tcp` | Uses TCP SYN packets (port 80 by default). Needs root |
| `-p PORT` | `--port=PORT` | Sets the destination port |
| `-4` | | Uses IPv4 only |
| `-6` | | Uses IPv6 only |
| `-i INTERFACE` | `--interface=INTERFACE` | Sends the probes from a specific network interface |

## Examples

### 1. Trace the route to a website

```bash
traceroute example.com
```

Example output:

```text
traceroute to example.com (172.66.147.243), 30 hops max, 60 byte packets
 1  _gateway (192.168.1.1)  0.734 ms  0.701 ms  0.689 ms
 2  10.20.0.1 (10.20.0.1)  5.809 ms  5.774 ms  5.902 ms
 3  core1.isp.example.net (203.0.113.1)  10.185 ms  10.210 ms  10.177 ms
 4  * * *
 5  172.66.147.243 (172.66.147.243)  12.035 ms  11.980 ms  12.004 ms
```

Each line is one hop. It shows:

1. The hop number.
2. The name and IP address of the router.
3. Three round-trip times, one for each probe.

A `*` means that no answer came back in time. Many routers do not answer probes, so one line of stars in the middle of a working route is normal.

### 2. Show only IP addresses

```bash
traceroute -n 8.8.8.8
```

Looking up the name of every router takes time. With `-n`, the output appears faster.

### 3. Use one probe per hop

```bash
traceroute -n -q 1 8.8.8.8
```

Example output:

```text
traceroute to 8.8.8.8 (8.8.8.8), 30 hops max, 60 byte packets
 1  192.168.1.1  0.734 ms
 2  10.20.0.1  5.809 ms
 3  203.0.113.1  10.185 ms
 4  *
 5  8.8.8.8  10.009 ms
```

This is faster and makes the output shorter.

### 4. Limit the number of hops

```bash
traceroute -m 10 example.com
```

`traceroute` stops after 10 hops even if it has not reached the host.

### 5. Use ICMP instead of UDP

```bash
sudo traceroute -I example.com
```

Some firewalls block the UDP probes that `traceroute` sends by default. ICMP probes often get through when UDP does not.

### 6. Use TCP to reach a web server

```bash
sudo traceroute -T -p 443 example.com
```

This sends TCP packets to port 443 (HTTPS). Firewalls in front of web servers usually let this traffic through, so the trace can reach the end.

## Tips and common mistakes

- A line of `* * *` at the end, repeated until hop 30, usually means a firewall blocks the probes. It does not always mean the host is down. Try `-I` or `-T`.
- A jump in times at one hop and all hops after it points to a slow link at that hop. A slow time at only one hop is often normal, because routers give low priority to answering probes.
- Routes can change between runs, and load-balanced networks can send probes along different paths.
- On Windows, the same tool is called `tracert`.
- Traceroute output shows the routers in your network. Use `-n` and remove private addresses before you share the output publicly.

## Try it yourself

1. Run `traceroute -n 8.8.8.8` and count the hops.
2. Run `traceroute -n -q 1 example.com` and find the first hop. This is usually your own router.
3. Run the same trace twice and compare the times.

## Going further

- `tracepath HOST` gives similar results and does not need root. It is part of the `iputils` package and is often already installed.
- `mtr HOST` combines `ping` and `traceroute` and updates the results live. Install the `mtr` package (or `mtr-tiny` on Debian and Ubuntu). Use `mtr -r -c 10 HOST` for a report after 10 rounds.
- `traceroute -A HOST` shows the AS number (the network that owns each router).

## Related commands

- `ping`: checks whether a host answers and how fast.
- `ip route`: shows the routes and the default gateway of your computer.
- `dig`: looks up DNS records for a domain.
- `whois`: shows who owns a domain or an IP address.
