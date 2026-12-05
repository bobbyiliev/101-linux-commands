# The `dig` command

The `dig` command asks DNS servers for the records of a domain name and shows their answers.

## What it does

DNS (Domain Name System) turns names such as `example.com` into IP addresses and stores other data about a domain, such as its mail servers. `dig` sends a question to a DNS server and prints the full answer. It is the standard tool for checking DNS records and fixing DNS problems.

By default, `dig` asks for the `A` record (the IPv4 address) of the name you give. It uses the DNS server set in `/etc/resolv.conf`. You can ask for other record types and send the question to any DNS server you choose.

`dig` is part of the `dnsutils` package on Ubuntu and Debian (`bind9-dnsutils` on newer releases) and the `bind-utils` package on Fedora and RHEL.

## Syntax

```bash
dig [@SERVER] NAME [TYPE] [+QUERY-OPTIONS]
```

- `@SERVER` is the DNS server to ask, for example `@1.1.1.1`. If you leave it out, `dig` uses your system's DNS server.
- `NAME` is the domain name to look up.
- `TYPE` is the record type. The default is `A`. The most common types are:
  - `A`: the IPv4 address of a name.
  - `AAAA`: the IPv6 address of a name.
  - `MX`: the mail servers that receive email for the domain.
  - `NS`: the name servers that hold the records for the domain.
  - `TXT`: text data, often used for email checks (SPF, DKIM) and domain verification.
  - `CNAME`: an alias that points one name to another name.
- `+QUERY-OPTIONS` start with `+` and change what `dig` shows, for example `+short`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-t TYPE` | | Sets the record type, the same as giving `TYPE` after the name |
| `-x ADDRESS` | | Does a reverse lookup: finds the name for an IP address |
| `-p PORT` | | Sends the query to another port (default is 53) |
| `-4` | | Uses IPv4 only to send the query |
| `-6` | | Uses IPv6 only to send the query |
| `-f FILE` | | Reads a list of names from `FILE` and looks them all up |
| `+short` | | Shows only the answer, without the extra sections |
| `+noall +answer` | | Hides every section except the answer section |
| `+trace` | | Follows the lookup from the root servers down to the final answer |
| `+tcp` | | Uses TCP instead of UDP |

## Examples

### 1. Look up the address of a domain

```bash
dig example.com
```

Example output:

```text
; <<>> DiG 9.18.39-0ubuntu0.24.04.9-Ubuntu <<>> example.com
;; global options: +cmd
;; Got answer:
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 21646
;; flags: qr rd ra; QUERY: 1, ANSWER: 2, AUTHORITY: 0, ADDITIONAL: 1

;; QUESTION SECTION:
;example.com.			IN	A

;; ANSWER SECTION:
example.com.		343	IN	A	172.66.147.243
example.com.		343	IN	A	104.20.23.154

;; Query time: 10 msec
;; SERVER: 127.0.0.53#53(127.0.0.53) (UDP)
;; WHEN: Sat Dec 05 10:31:36 UTC 2026
;; MSG SIZE  rcvd: 94
```

The most important parts are:

- `status: NOERROR`: the lookup worked. `NXDOMAIN` means the name does not exist.
- `ANSWER SECTION`: the records. Each line shows the name, the TTL (how many seconds the answer may be cached), the class (`IN` for internet), the type and the value.
- `SERVER`: the DNS server that answered.

### 2. Show only the answer

```bash
dig +short example.com
```

Example output:

```text
172.66.147.243
104.20.23.154
```

This form is short and works well in scripts.

### 3. Find the mail servers of a domain

```bash
dig google.com MX +short
```

Example output:

```text
10 smtp.google.com.
```

The number before the name is the priority. Mail goes to the server with the lowest number first.

### 4. Ask a specific DNS server

```bash
dig @1.1.1.1 example.com +short
```

This sends the question to Cloudflare's public DNS server instead of your own. Compare the answers from two servers to see if a DNS change has reached them both.

### 5. Find the name for an IP address

```bash
dig -x 8.8.8.8 +short
```

Example output:

```text
dns.google.
```

### 6. Show the name servers and TXT records

```bash
dig example.com NS +short
dig example.com TXT +short
```

Example output:

```text
elliott.ns.cloudflare.com.
hera.ns.cloudflare.com.
"v=spf1 -all"
```

### 7. Show only the answer section with full details

```bash
dig example.com MX +noall +answer
```

Example output:

```text
example.com.		377	IN	MX	0 .
```

This keeps the TTL and type in the output but hides the header and statistics.

## Tips and common mistakes

- `dig` asks DNS servers directly. It does not read `/etc/hosts`. Use `getent hosts NAME` to see what your system really uses.
- DNS answers are cached. After you change a record, old answers can stay for as long as the TTL. Ask the domain's own name server (`dig @NAMESERVER NAME`) to see the new value right away.
- Many servers refuse or shorten `ANY` queries today. Ask for each record type on its own instead.
- On Ubuntu, `SERVER: 127.0.0.53` is the local `systemd-resolved` service, which forwards your queries to the real DNS server.

## Try it yourself

1. Run `dig +short example.com` and `dig +short example.com AAAA` and compare the IPv4 and IPv6 addresses.
2. Run `dig +short MX` for the domain of your email provider.
3. Run `dig -x` with one of the addresses from step 1.

## Going further

- `dig +trace example.com` shows each step of the lookup, from the root servers to the server that holds the domain.
- Put options you always use in a `~/.digrc` file, for example `+noall +answer`.
- `dig +dnssec example.com` also asks for DNSSEC signatures.

## Related commands

- `nslookup`: an older, interactive tool for DNS lookups.
- `host`: a short and simple DNS lookup tool.
- `whois`: shows who registered a domain.
- `ping`: checks whether a host answers.
