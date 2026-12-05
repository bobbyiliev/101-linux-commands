# The `whois` command

The `whois` command shows registration details for a domain name or an IP address, such as the registrar, the important dates and the name servers.

## What it does

Every domain name and every block of IP addresses is registered with an organization. This information is kept in public databases called WHOIS databases. The `whois` command asks the right database and prints the record.

For a domain, the record usually shows the registrar (the company where the domain was bought), the creation and expiry dates, the status and the name servers. For an IP address, it shows the network range, the organization that owns it and an abuse contact for reporting problems.

`whois` finds the right server on its own, based on the domain ending (such as `.com` or `.org`) or the IP address. Many registries now hide personal contact details for privacy reasons, so you often see only the registrar.

`whois` is not always installed. Install it with `sudo apt install whois` on Ubuntu and Debian, or `sudo dnf install whois` on Fedora and RHEL.

## Syntax

```bash
whois [OPTIONS] OBJECT
```

- `OPTIONS` change which server is asked and what is shown.
- `OBJECT` is a domain name (such as `example.com`), an IP address or a network.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-H` | | Hides the long legal notices that many registries add |
| `-h HOST` | `--host HOST` | Asks the WHOIS server `HOST` instead of the default one |
| `-p PORT` | `--port PORT` | Connects to another port |
| `-I` | | Asks `whois.iana.org` first and follows its referral |
| | `--no-recursion` | Shows only the registry record and does not ask the registrar's server |
| | `--verbose` | Shows which servers `whois` connects to |
| `-b` | | For IP addresses on RIPE-like servers, shows only the address range and the abuse contact |

## Examples

### 1. Look up a domain

```bash
whois example.com
```

Example output:

```text
   Domain Name: EXAMPLE.COM
   Registry Domain ID: 2336799_DOMAIN_COM-VRSN
   Registrar WHOIS Server: whois.iana.org
   Updated Date: 2026-08-14T08:01:43Z
   Creation Date: 1995-08-14T04:00:00Z
   Registry Expiry Date: 2027-08-13T04:00:00Z
   Registrar: RESERVED-Internet Assigned Numbers Authority
   Domain Status: clientDeleteProhibited https://icann.org/epp#clientDeleteProhibited
   Name Server: ELLIOTT.NS.CLOUDFLARE.COM
   Name Server: HERA.NS.CLOUDFLARE.COM
   DNSSEC: signedDelegation
```

The output is long. The most useful lines are `Registrar`, `Creation Date`, `Registry Expiry Date` and `Name Server`.

### 2. Hide the legal notices

```bash
whois -H example.com
```

The record is the same, but the long disclaimer text is left out.

### 3. Show only the lines you need

```bash
whois example.com | grep -i -E 'registrar:|expiry|name server'
```

Example output:

```text
   Registry Expiry Date: 2027-08-13T04:00:00Z
   Registrar: RESERVED-Internet Assigned Numbers Authority
   Name Server: ELLIOTT.NS.CLOUDFLARE.COM
   Name Server: HERA.NS.CLOUDFLARE.COM
```

Use this to check when a domain expires or which name servers it uses.

### 4. Look up an IP address

```bash
whois 8.8.8.8
```

Example output:

```text
NetRange:       8.8.8.0 - 8.8.8.255
CIDR:           8.8.8.0/24
NetName:        GOGL
Organization:   Google LLC (GOGL)
Country:        US
```

This tells you which organization owns the address. It is useful when you see an unknown address in a log file.

### 5. Ask a specific WHOIS server

```bash
whois -h whois.verisign-grs.com example.com
```

This asks the `.com` registry server directly.

## Tips and common mistakes

- Use the domain name only, without `https://` or `www.`. Write `whois example.com`, not `whois https://www.example.com`.
- Fields such as `Registrant` often show `REDACTED FOR PRIVACY`. This is normal and is because of privacy rules.
- WHOIS servers limit how often you can ask. If you send many queries in a short time, you can get blocked for a while.
- The output format differs between registries, so field names are not always the same.

## Try it yourself

1. Run `whois -H example.com` and find the expiry date.
2. Run `whois` on a domain you use every day and find its registrar.
3. Run `whois 1.1.1.1` and find the organization that owns the address.

## Going further

- RIPE-like servers (used for European IP addresses) support more flags, such as `-l`, `-L`, `-m` and `-M`, to search for less or more specific networks. Run `whois --help` to see them.
- Many registries now also offer RDAP, a newer protocol that returns the same data in JSON format.

## Related commands

- `dig`: looks up DNS records for a domain.
- `nslookup`: looks up the IP address of a domain.
- `host`: a short and simple DNS lookup tool.
- `traceroute`: shows the routers between you and a host.
