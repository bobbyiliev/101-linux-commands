# The `nc` command

The `nc` (netcat) command opens TCP or UDP connections, listens on ports, and sends data between computers from the command line.

## What it does

`nc`, also called netcat, reads data from your keyboard or from a file and sends it over the network. It also prints everything it receives. It can work as a client (it connects to a port on another host) or as a server (it listens on a port and waits for a connection).

Common uses are:

- Checking whether a port on a server is open, for example when a web or database server does not answer.
- Sending a raw request to a server to see its answer.
- Moving a file between two computers on the same network without setting up a file server.

With a host and a port, `nc` opens a TCP connection to that port. Everything you type is sent to the server, and the server's answer is printed. Press `Ctrl+C` to close the connection.

There are a few different versions of netcat. Ubuntu and Debian use the OpenBSD version (package `netcat-openbsd`). Fedora and RHEL use `ncat` from the Nmap project (package `nmap-ncat`), which also installs the `nc` command. The examples in this chapter work in both, but some less common options differ.

## Syntax

```bash
nc [OPTIONS] HOST PORT
nc -l [OPTIONS] PORT
```

- `HOST` is the host name or IP address to connect to.
- `PORT` is the port number, or a range such as `20-25` when you scan with `-z`.
- `-l` puts `nc` in listen mode, where it waits for a connection on `PORT`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-l` | | Listens for an incoming connection instead of connecting |
| `-v` | | Shows more information, for example whether the connection worked |
| `-z` | | Checks if a port is open without sending data (port scan) |
| `-u` | | Uses UDP instead of TCP |
| `-w SECONDS` | | Gives up if the connection does not work, or is idle, for `SECONDS` |
| `-k` | | Keeps listening after a client disconnects. Use it with `-l` |
| `-n` | | Uses IP addresses only and does not look up host names |
| `-p PORT` | | Uses `PORT` as the local (source) port |
| `-4` | | Uses IPv4 only |
| `-6` | | Uses IPv6 only |
| `-U` | | Uses a Unix domain socket (a file) instead of a network port |

## Examples

### 1. Check if a port is open

```bash
nc -zv example.com 443
```

Example output:

```text
Connection to example.com (172.66.147.243) 443 port [tcp/https] succeeded!
```

If the port is closed, you see an error instead:

```text
nc: connect to 127.0.0.1 port 22 (tcp) failed: Connection refused
```

`Connection refused` means the host is reachable but nothing listens on that port. If `nc` waits a long time and then fails, a firewall probably drops the traffic. Add `-w 3` to stop after 3 seconds.

### 2. Check a range of ports

```bash
nc -zv -w 2 192.168.1.10 20-25
```

`nc` tries each port from 20 to 25 and prints one line for each. Only scan computers that you own or are allowed to test.

### 3. Chat between two terminals

In the first terminal, start a listener on port 1234:

```bash
nc -l 1234
```

In a second terminal (or on another computer), connect to it:

```bash
nc 127.0.0.1 1234
```

Type a line in one terminal and press `Enter`. The line appears in the other terminal. Press `Ctrl+C` to stop.

### 4. Send a file to another computer

On the computer that receives the file, start a listener and save what arrives:

```bash
nc -l 1234 > backup.tar.gz
```

On the computer that sends the file:

```bash
nc -N 192.168.1.20 1234 < backup.tar.gz
```

The `-N` option closes the connection when the file is sent, so both sides stop. This option is for the OpenBSD version. With `ncat` on Fedora, leave it out. The data is not encrypted, so only use this on a network you trust. Use `scp` or `rsync` for anything private.

### 5. Send a request to a web server

```bash
printf 'HEAD / HTTP/1.1\r\nHost: example.com\r\nConnection: close\r\n\r\n' | nc example.com 80
```

Example output:

```text
HTTP/1.1 200 OK
Date: Sat, 05 Dec 2026 10:35:56 GMT
Content-Type: text/html; charset=utf-8
Connection: close
Server: cloudflare
```

This shows the raw answer of the web server. It helps you understand what tools such as `curl` do behind the scenes.

### 6. Test a UDP port

```bash
nc -u -l 5000
```

In another terminal:

```bash
nc -u 127.0.0.1 5000
```

UDP has no connection, so `nc -zu` cannot always tell if a UDP port is open. Sending real data, as in this example, gives a clearer result.

## Tips and common mistakes

- Ports below 1024 need root rights to listen on. Use a higher port such as `1234` or `8080` for tests.
- If a listener does not get any connection from another computer, check the firewall on the listening side (for example `sudo ufw status`).
- Some guides use `nc -l -p 1234`. Not every version of netcat accepts this form. `nc -l 1234` works in all common versions.
- Many security tools flag port scans. Only scan your own systems.

## Try it yourself

1. Start `nc -l 1234` in one terminal and connect with `nc localhost 1234` from another. Send a few lines in both directions.
2. Run `nc -zv example.com 80` and `nc -zv -w 3 example.com 81` and compare the results.
3. Send a small text file to yourself: run `nc -l 1234 > copy.txt` in one terminal and `nc -N localhost 1234 < notes.txt` in another. Then run `cat copy.txt`.

## Going further

- `nc -lk 8080` keeps a listener open for many connections, one after the other.
- `nc -U /tmp/demo.sock` talks to a Unix domain socket. Many local services, such as Docker, use these sockets.
- `nc -x PROXY:PORT HOST PORT` connects through a SOCKS proxy (OpenBSD version).

## Related commands

- `curl`: sends HTTP and other requests and shows the answer.
- `ss`: shows open connections and listening ports.
- `ssh`: opens an encrypted connection to a remote computer.
- `nmap`: scans hosts and ports in much more detail.
