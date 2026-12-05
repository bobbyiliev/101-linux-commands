# The `iptables` command

The `iptables` command shows and changes the firewall rules of the Linux kernel, which decide which network packets are allowed, blocked or changed.

## What it does

The Linux kernel has a built-in firewall called netfilter. `iptables` is the classic tool to manage its rules. Each rule says which packets it matches (for example "TCP packets to port 22") and what to do with them (for example "accept").

Rules are grouped in chains. The three chains you use most are in the default `filter` table:

- `INPUT`: packets that come in to your computer.
- `OUTPUT`: packets that your computer sends out.
- `FORWARD`: packets that pass through your computer to another one (for example on a router).

The kernel checks the rules of a chain from top to bottom. The first rule that matches decides what happens, so the order of the rules matters. If no rule matches, the chain's default policy decides. The most common actions (targets) are `ACCEPT` (let the packet through), `DROP` (throw it away without an answer) and `REJECT` (throw it away and send an error back).

All `iptables` commands need root rights. Rules you add are active right away but are lost after a restart unless you save them. On current systems, `iptables` uses the newer nftables system in the background (`iptables -V` shows `nf_tables`). For everyday use, simpler tools such as `ufw` (Ubuntu) and `firewall-cmd` (Fedora and RHEL) manage these rules for you.

## Syntax

```bash
sudo iptables [-t TABLE] COMMAND CHAIN [MATCHES] [-j TARGET]
```

- `TABLE` is the rule table. The default is `filter`. Others are `nat` (address translation) and `mangle` (changing packets).
- `COMMAND` is what to do, for example `-A` to add a rule or `-L` to list rules.
- `CHAIN` is the chain, such as `INPUT`.
- `MATCHES` describe the packets, for example `-p tcp --dport 22`.
- `TARGET` is the action, such as `ACCEPT`, `DROP` or `REJECT`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-L [CHAIN]` | `--list` | Lists the rules |
| `-S [CHAIN]` | `--list-rules` | Lists the rules as the commands that create them |
| `-A CHAIN` | `--append` | Adds a rule at the end of the chain |
| `-I CHAIN [NUM]` | `--insert` | Inserts a rule at position `NUM` (default is 1, the top) |
| `-D CHAIN RULE` | `--delete` | Deletes a rule, by its number or by repeating the rule |
| `-P CHAIN TARGET` | `--policy` | Sets the default policy of a chain |
| `-F [CHAIN]` | `--flush` | Deletes all rules in a chain, or in all chains |
| `-p PROTOCOL` | `--protocol` | Matches a protocol, such as `tcp`, `udp` or `icmp` |
| `--dport PORT` | | Matches a destination port. Use it after `-p tcp` or `-p udp` |
| `-s ADDRESS` | `--source` | Matches the source address, such as `203.0.113.45` or `10.0.0.0/8` |
| `-i INTERFACE` | `--in-interface` | Matches the interface the packet comes in on |
| `-j TARGET` | `--jump` | Sets the action for matching packets |

When you list rules, add `-n` (show numbers, not names), `-v` (show counters and interfaces) and `--line-numbers` (show the position of each rule).

## Examples

### 1. List the current rules

```bash
sudo iptables -L -n -v --line-numbers
```

Example output:

```text
Chain INPUT (policy ACCEPT 0 packets, 0 bytes)
num   pkts bytes target     prot opt in     out     source               destination

Chain FORWARD (policy ACCEPT 0 packets, 0 bytes)
num   pkts bytes target     prot opt in     out     source               destination

Chain OUTPUT (policy ACCEPT 0 packets, 0 bytes)
num   pkts bytes target     prot opt in     out     source               destination
```

This system has no rules, and every chain has the policy `ACCEPT`, so all traffic is allowed.

### 2. Allow SSH first

If you work on a remote server, always allow SSH before you add any rule that blocks traffic:

```bash
sudo iptables -A INPUT -p tcp --dport 22 -j ACCEPT
```

If your SSH server uses another port, use that port number instead of `22`.

### 3. Allow local and reply traffic

```bash
sudo iptables -A INPUT -i lo -j ACCEPT
sudo iptables -A INPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
```

The first rule allows traffic on the loopback interface (`lo`), which programs on your computer use to talk to each other. The second rule allows answers to connections that your computer started, for example the replies from a website you open.

### 4. Allow a web server

```bash
sudo iptables -A INPUT -p tcp --dport 80 -j ACCEPT
sudo iptables -A INPUT -p tcp --dport 443 -j ACCEPT
```

### 5. Block everything else

Check that the SSH rule from example 2 is in the list, then set the default policy of `INPUT` to `DROP`:

```bash
sudo iptables -L INPUT -n --line-numbers
sudo iptables -P INPUT DROP
```

Now incoming packets that match none of the rules are dropped. Run `sudo iptables -L -n -v` again to see the policy and the counters for each rule.

### 6. Block one IP address

```bash
sudo iptables -I INPUT 1 -s 203.0.113.45 -j DROP
```

`-I INPUT 1` puts the rule at the top of the chain. If you used `-A`, the rule would be at the end, and the earlier `ACCEPT` rules for ports 22, 80 and 443 would still let this address in.

### 7. Delete a rule

```bash
sudo iptables -L INPUT -n --line-numbers
sudo iptables -D INPUT 1
```

Example output of the first command:

```text
Chain INPUT (policy DROP)
num  target     prot opt source               destination
1    DROP       0    --  203.0.113.45         0.0.0.0/0
2    ACCEPT     6    --  0.0.0.0/0            0.0.0.0/0            tcp dpt:22
3    ACCEPT     0    --  0.0.0.0/0            0.0.0.0/0
4    ACCEPT     0    --  0.0.0.0/0            0.0.0.0/0            ctstate RELATED,ESTABLISHED
5    ACCEPT     6    --  0.0.0.0/0            0.0.0.0/0            tcp dpt:80
6    ACCEPT     6    --  0.0.0.0/0            0.0.0.0/0            tcp dpt:443
```

Find the number of the rule, then delete it with `-D`. The rules below it move up by one, so list them again before you delete another one.

### 8. Save the rules

Rules are lost after a restart. On Ubuntu and Debian, install the `iptables-persistent` package and save the rules:

```bash
sudo apt install iptables-persistent
sudo netfilter-persistent save
```

The rules are saved in `/etc/iptables/rules.v4` and loaded again at boot. You can also save and load them by hand with `sudo iptables-save` and `sudo iptables-restore`.

## Tips and common mistakes

- A wrong rule on a remote server can lock you out of SSH, and you then need console access (for example from your hosting provider's web panel) to fix it. Always allow SSH before you set the policy to `DROP` or add blocking rules.
- `sudo iptables -F` deletes all rules but does not change the policy. If the `INPUT` policy is `DROP`, flushing the rules blocks everything, including your SSH session. Set `sudo iptables -P INPUT ACCEPT` first.
- Rule order matters. A `DROP` rule at the end of the chain has no effect on packets that an earlier `ACCEPT` rule already matched.
- `iptables` only handles IPv4. Use `ip6tables` with the same options for IPv6, or your server stays open over IPv6.
- Do not mix `iptables` rules with `ufw` or `firewalld` on the same system. They overwrite each other's rules.

## Try it yourself

1. Run `sudo iptables -L -n -v` and look at the policy of each chain.
2. Run `sudo iptables -S` to see the rules in the same form you would type them.
3. On a test machine (not a remote server), add a rule with `sudo iptables -A INPUT -p tcp --dport 8080 -j DROP`, find it with `--line-numbers`, then delete it with `-D`.

## Going further

- `sudo iptables -t nat -A POSTROUTING -s 192.168.1.0/24 -o eth0 -j MASQUERADE` shares one internet connection with a local network (NAT). You also need to turn on IP forwarding with `sudo sysctl -w net.ipv4.ip_forward=1`.
- `sudo iptables -t nat -A PREROUTING -p tcp --dport 8080 -j DNAT --to-destination 192.168.1.100:80` forwards a port to another computer.
- `-m multiport --dports 22,80,443` matches several ports in one rule.
- `-j LOG --log-prefix "DROPPED: "` writes matching packets to the kernel log. Read them with `sudo journalctl -k`.
- `nft` is the tool for nftables, the newer firewall system that replaces `iptables`.

## Related commands

- `ufw`: a simpler firewall tool, used on Ubuntu.
- `firewall-cmd`: the firewall tool on Fedora and RHEL.
- `ss`: shows which ports are open on your computer.
- `nc`: tests whether a port can be reached.
