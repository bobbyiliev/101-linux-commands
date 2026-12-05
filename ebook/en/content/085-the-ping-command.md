# The `ping` command

The `ping` command checks whether another computer on the network can be reached and how long its replies take.

## What it does

`ping` sends small test messages, called ICMP echo requests, to a host (another computer, server or router). If the host is up and allowed to answer, it sends a reply. `ping` shows each reply and the time it took.

This round-trip time is called latency. It is measured in milliseconds (ms). Low latency means a fast connection. High latency or missing replies can point to network congestion, a bad connection or a host that is down.

On Linux, `ping` keeps sending one request per second until you stop it with `Ctrl+C`. It then prints a summary with the number of packets sent and received and the minimum, average and maximum times.

## Syntax

```bash
ping [OPTIONS] DESTINATION
```

- `OPTIONS` change how many requests are sent, how often, and how big they are.
- `DESTINATION` is a host name such as `example.com` or an IP address such as `8.8.8.8`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-c COUNT` | | Stops after sending `COUNT` requests |
| `-i SECONDS` | | Waits `SECONDS` between requests (default is 1) |
| `-s SIZE` | | Sends `SIZE` bytes of data in each request (default is 56) |
| `-W SECONDS` | | Waits at most `SECONDS` for each reply |
| `-w SECONDS` | | Stops after `SECONDS`, no matter how many requests were sent |
| `-q` | | Quiet mode. Shows only the summary at the end |
| `-n` | | Shows IP addresses only and does not look up host names |
| `-4` | | Uses IPv4 only |
| `-6` | | Uses IPv6 only |
| `-I INTERFACE` | | Sends the requests from a specific network interface, such as `eth0` |
| `-D` | | Prints a timestamp before each line |
| `-V` | | Shows the version of `ping` and exits |

## Examples

### 1. Check if a host is reachable

```bash
ping example.com
```

Example output:

```text
PING example.com (172.66.147.243) 56(84) bytes of data.
64 bytes from 172.66.147.243: icmp_seq=1 ttl=57 time=12.7 ms
64 bytes from 172.66.147.243: icmp_seq=2 ttl=57 time=11.9 ms
64 bytes from 172.66.147.243: icmp_seq=3 ttl=57 time=12.1 ms
^C
--- example.com ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2003ms
rtt min/avg/max/mdev = 11.900/12.233/12.700/0.340 ms
```

Press `Ctrl+C` to stop. Each line shows the sequence number (`icmp_seq`), the time to live (`ttl`) and the round-trip time. The last lines show the summary. `0% packet loss` means every request got an answer.

### 2. Send a fixed number of requests

```bash
ping -c 4 8.8.8.8
```

`ping` stops by itself after 4 requests. This is the form to use in scripts, because the command does not run forever.

### 3. Change the time between requests

```bash
ping -i 2 -c 5 example.com
```

This sends 5 requests, one every 2 seconds. Very short intervals (and flood ping with `-f`) need root rights.

### 4. Send bigger packets

```bash
ping -s 1000 -c 3 example.com
```

Example output:

```text
PING example.com (172.66.147.243) 1000(1028) bytes of data.
1008 bytes from 172.66.147.243: icmp_seq=1 ttl=57 time=13.2 ms
```

Bigger packets can help you find problems that only appear with large amounts of data.

### 5. Show only the summary

```bash
ping -q -c 10 example.com
```

Example output:

```text
PING example.com (172.66.147.243) 56(84) bytes of data.

--- example.com ping statistics ---
10 packets transmitted, 10 received, 0% packet loss, time 9013ms
rtt min/avg/max/mdev = 11.802/12.415/13.390/0.457 ms
```

### 6. Check your local router

```bash
ping -c 3 192.168.1.1
```

If your router answers but internet hosts do not, the problem is probably between your router and your internet provider. Use `ip route` to find the address of your router (the default gateway).

## Tips and common mistakes

- No reply does not always mean the host is down. Many servers and firewalls block ICMP on purpose.
- If you see `ping: example.com: Name or service not known` (or `Temporary failure in name resolution`), `ping` could not turn the name into an IP address. Try pinging an IP address such as `8.8.8.8`. If that works, the problem is with DNS (the system that turns names into addresses).
- `ping` on Windows stops after 4 requests by default. On Linux it runs until you press `Ctrl+C`, unless you use `-c`.
- The `-v` option means verbose output. Use `-V` (capital) to see the version.

## Try it yourself

1. Run `ping -c 3 127.0.0.1`. This address is your own computer, so it always answers if networking works.
2. Run `ping -c 5 example.com` and read the `packet loss` value in the summary.
3. Run `ping -c 5 -i 0.5 example.com` and compare the total `time` in the summary with the previous run.

## Going further

- `ping -6 HOST` (or `ping6` on older systems) tests IPv6 connectivity.
- `ping -t 5 HOST` sets the time to live. The packet is dropped after 5 routers, which helps you test parts of a route.
- `ping -M do -s 1472 HOST` sends packets that must not be split into smaller parts. You can use it to find the largest packet size (MTU) your connection allows.

## Related commands

- `traceroute`: shows each router between you and a host.
- `ip`: shows your network interfaces, addresses and routes.
- `dig`: looks up DNS records for a domain.
- `curl`: tests whether a web server answers.
