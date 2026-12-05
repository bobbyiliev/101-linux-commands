# The `nslookup` command

The `nslookup` command looks up the IP address of a domain name, or other DNS records, by asking a DNS server.

## What it does

DNS (Domain Name System) turns names such as `example.com` into IP addresses. `nslookup` sends a question to a DNS server and prints the answer in a short, readable form.

With a name, `nslookup` shows the IPv4 and IPv6 addresses of that name. With an IP address, it shows the name that belongs to the address (a reverse lookup). By default, it uses the DNS server from `/etc/resolv.conf`.

`nslookup` also works on Windows and macOS, so many people already know it. On Linux, `dig` gives more detail and is the usual choice for deeper DNS checks. `nslookup` is part of the `dnsutils` package on Ubuntu and Debian (`bind9-dnsutils` on newer releases) and the `bind-utils` package on Fedora and RHEL.

## Syntax

```bash
nslookup [OPTIONS] NAME [SERVER]
```

- `OPTIONS` set the record type, the port and other settings. They start with `-`.
- `NAME` is the domain name or IP address to look up.
- `SERVER` is the DNS server to ask, such as `1.1.1.1`. If you leave it out, `nslookup` uses your system's DNS server.

If you run `nslookup` with no arguments, it starts in interactive mode, where you type one name after another.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-type=a` | | Shows the IPv4 address (`A` record) |
| `-type=aaaa` | | Shows the IPv6 address (`AAAA` record) |
| `-type=mx` | | Shows the mail servers of the domain |
| `-type=ns` | | Shows the name servers of the domain |
| `-type=txt` | | Shows the text records of the domain |
| `-type=soa` | | Shows the start of authority record, with the main name server and contact address |
| `-type=ptr` | | Shows the name for an address (used for reverse lookups) |
| `-port=PORT` | | Sends the query to another port (default is 53) |
| `-timeout=SECONDS` | | Waits `SECONDS` for an answer before trying again |
| `-debug` | | Shows the full answer, with all sections and TTL values |

## Examples

### 1. Look up the address of a domain

```bash
nslookup example.com
```

Example output:

```text
Server:		127.0.0.53
Address:	127.0.0.53#53

Non-authoritative answer:
Name:	example.com
Address: 172.66.147.243
Name:	example.com
Address: 2606:4700:10::ac42:93f3
```

The first two lines show the DNS server that answered. `Non-authoritative answer` means the answer came from a server that stores a copy (a cache), not from the domain's own name server. This is normal.

### 2. Find the mail servers of a domain

```bash
nslookup -type=mx google.com
```

Example output:

```text
Server:		127.0.0.53
Address:	127.0.0.53#53

Non-authoritative answer:
google.com	mail exchanger = 10 smtp.google.com.
```

### 3. Find the name for an IP address

```bash
nslookup 8.8.8.8
```

Example output:

```text
8.8.8.8.in-addr.arpa	name = dns.google.
```

### 4. Ask a specific DNS server

```bash
nslookup example.com 1.1.1.1
```

Example output:

```text
Server:		1.1.1.1
Address:	1.1.1.1#53

Non-authoritative answer:
Name:	example.com
Address: 172.66.147.243
```

Use this to check whether a public DNS server gives the same answer as your own server.

### 5. Find the name servers of a domain

```bash
nslookup -type=ns example.com
```

### 6. Use interactive mode

```bash
nslookup
```

At the `>` prompt, type a name to look it up. Type `set type=mx` to change the record type, and `exit` to quit.

```text
> set type=mx
> google.com
Server:		127.0.0.53
Address:	127.0.0.53#53

Non-authoritative answer:
google.com	mail exchanger = 10 smtp.google.com.
> exit
```

## Tips and common mistakes

- `nslookup` asks DNS servers directly and does not read `/etc/hosts`. Names you set in that file do not appear in its answers.
- `** server can't find NAME: NXDOMAIN` means the name does not exist. Check the spelling.
- On Ubuntu, the server `127.0.0.53` is the local `systemd-resolved` service. It forwards your queries to the real DNS server.

## Try it yourself

1. Run `nslookup example.com` and find the IPv4 and IPv6 addresses.
2. Run `nslookup -type=mx` for the domain of your email provider.
3. Run the same lookup with `1.1.1.1` and then `8.8.8.8` as the server, and compare the answers.

## Going further

- [Nslookup on Wikipedia](https://en.wikipedia.org/wiki/Nslookup) explains the history of the tool.

## Related commands

- `dig`: a more detailed DNS lookup tool.
- `host`: a short and simple DNS lookup tool.
- `whois`: shows who registered a domain.
- `ping`: checks whether a host answers.
