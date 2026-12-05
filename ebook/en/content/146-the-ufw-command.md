# The `ufw` command

The `ufw` command manages a firewall on Linux with short, readable rules such as `ufw allow 22/tcp`.

## What it does

UFW means Uncomplicated Firewall. It is the default firewall tool on Ubuntu. It creates the `iptables` (or nftables) rules for you, so you do not need to learn their longer syntax.

A firewall decides which network traffic may reach your computer. With `ufw`, you set a default policy (for example "block all incoming traffic") and then add rules for the services you want to allow, such as SSH or a web server. Rules are kept after a restart.

`ufw` is installed on Ubuntu but turned off (inactive) by default. On Debian, install it with `sudo apt install ufw`. Fedora and RHEL use `firewalld` and the `firewall-cmd` tool instead. All `ufw` commands that change or show the firewall need `sudo`.

## Syntax

```bash
sudo ufw [--dry-run] COMMAND [ARGUMENTS]
```

- `COMMAND` is what you want to do, such as `enable`, `allow`, `deny` or `status`.
- `ARGUMENTS` describe the rule. The short form is `PORT[/PROTOCOL]`, for example `80/tcp`. The long form is `from ADDRESS to any port PORT`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `enable` | | Turns the firewall on and starts it at every boot |
| `disable` | | Turns the firewall off |
| `status` | | Shows whether the firewall is active and lists the rules. Add `verbose` or `numbered` for more detail |
| `allow RULE` | | Adds a rule that allows matching traffic |
| `deny RULE` | | Adds a rule that blocks matching traffic without an answer |
| `reject RULE` | | Adds a rule that blocks matching traffic and sends an error back |
| `limit RULE` | | Allows traffic but blocks an address that opens 6 or more connections in 30 seconds |
| `delete RULE` | | Deletes a rule, by repeating it or by its number |
| `insert NUM RULE` | | Adds a rule at position `NUM` instead of at the end |
| `default POLICY DIRECTION` | | Sets the default policy (`allow`, `deny` or `reject`) for `incoming`, `outgoing` or `routed` traffic |
| `reset` | | Turns the firewall off and deletes all rules |
| | `--dry-run` | Shows what would change without changing anything |

## Examples

### 1. Check the status

```bash
sudo ufw status verbose
```

Example output:

```text
Status: inactive
```

After you turn the firewall on, the output also shows the default policies and the rules:

```text
Status: active
Logging: on (low)
Default: deny (incoming), allow (outgoing), deny (routed)
New profiles: skip

To                         Action      From
--                         ------      ----
22/tcp                     ALLOW IN    Anywhere
22/tcp (v6)                ALLOW IN    Anywhere (v6)
```

### 2. Allow SSH, then turn on the firewall

On a remote server, always allow SSH before you turn on the firewall. Otherwise the firewall blocks your own connection.

```bash
sudo ufw allow 22/tcp
sudo ufw enable
```

Example output:

```text
Rules updated
Rules updated (v6)
Command may disrupt existing ssh connections. Proceed with operation (y|n)? y
Firewall is active and enabled on system startup
```

By default, `ufw` blocks all incoming traffic and allows all outgoing traffic, so only SSH can now reach the server. If your SSH server uses another port, allow that port instead. You can also use the service name with `sudo ufw allow ssh` or, on Ubuntu, the profile name with `sudo ufw allow OpenSSH`.

### 3. Allow a web server

```bash
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
```

`ufw` adds each rule for IPv4 and IPv6.

### 4. Allow a port only from one network

```bash
sudo ufw allow from 192.168.1.0/24 to any port 3306
```

This lets computers on your local network reach a MySQL database on port 3306, and blocks everyone else.

### 5. Block one IP address

```bash
sudo ufw insert 1 deny from 203.0.113.45
```

`insert 1` puts the rule at the top. `ufw` uses the first rule that matches, so a `deny` rule added at the end has no effect on ports that an earlier rule already allows.

### 6. Delete a rule by its number

```bash
sudo ufw status numbered
```

Example output:

```text
Status: active

     To                         Action      From
     --                         ------      ----
[ 1] 22/tcp                     ALLOW IN    Anywhere
[ 2] 80/tcp                     ALLOW IN    Anywhere
[ 3] 3306                       ALLOW IN    192.168.1.0/24
[ 4] 22/tcp (v6)                ALLOW IN    Anywhere (v6)
[ 5] 80/tcp (v6)                ALLOW IN    Anywhere (v6)
```

Then delete the rule you want:

```bash
sudo ufw delete 2
```

Example output:

```text
Deleting:
 allow 80/tcp
Proceed with operation (y|n)? y
Rule deleted
```

The numbers change after each delete, so run `sudo ufw status numbered` again before you delete another rule. You can also delete a rule by repeating it: `sudo ufw delete allow 80/tcp`.

### 7. Protect SSH from password guessing

```bash
sudo ufw limit 22/tcp
```

`limit` allows SSH but blocks an address for a while if it opens 6 or more connections within 30 seconds.

## Tips and common mistakes

- A wrong rule on a remote server can lock you out of SSH, and you then need console access (for example from your hosting provider's web panel) to fix it. Always run `sudo ufw allow 22/tcp` (or your SSH port) before `sudo ufw enable`, and check it with `sudo ufw status` before you log out.
- `sudo ufw reset` deletes all rules. When you turn the firewall on again, it blocks SSH unless you allow it first.
- Rules are checked from top to bottom and the first match wins. Use `insert` for rules that must come before others.
- Docker changes `iptables` rules on its own. Ports published by Docker containers can be reachable even when `ufw` should block them.
- Do not use `ufw` and `firewalld` on the same system.

## Try it yourself

1. Run `sudo ufw status verbose` and check whether the firewall is active.
2. Run `sudo ufw --dry-run allow 8080/tcp` and read the rules it would add, without changing anything.
3. On a test machine, allow port 8080, find it with `sudo ufw status numbered`, then delete it.

## Going further

- `sudo ufw app list` lists application profiles, such as `OpenSSH` or `Nginx Full`. Packages install these profiles in `/etc/ufw/applications.d/`. Use `sudo ufw app info "Nginx Full"` to see which ports a profile opens.
- `sudo ufw allow 6000:6007/tcp` allows a range of ports. A range needs a protocol.
- `sudo ufw logging medium` logs more traffic. Read the log in `/var/log/ufw.log` or with `sudo journalctl -k`.
- `sudo ufw route allow ...` adds rules for traffic that passes through the computer, for example on a router.

## Related commands

- `iptables`: the lower-level tool for the same firewall rules.
- `firewall-cmd`: the firewall tool on Fedora and RHEL.
- `ss`: shows which ports are open on your computer.
- `nc`: tests whether a port can be reached.
