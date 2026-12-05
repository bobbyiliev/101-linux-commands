# The `ssh` command

The `ssh` command opens a secure, encrypted connection to a remote computer so you can run commands on it.

## What it does

`ssh` means Secure Shell. It connects you to another computer over the network and gives you a terminal on it, as if you were sitting in front of it. All data, including your password, is encrypted, so other people on the network cannot read it. This is the standard way to manage Linux servers.

The remote computer must run an SSH server (usually `sshd`, from the `openssh-server` package). By default, it listens on TCP port 22. You log in with a password or, more safely, with an SSH key (a pair of files: a private key that stays on your computer and a public key that you put on the server).

If you leave out the user name, `ssh` uses the same user name you have on your own computer. When you are done, type `exit` or press `Ctrl+D` to close the connection.

## Syntax

```bash
ssh [OPTIONS] [USER@]HOST [COMMAND]
```

- `USER` is the user name on the remote computer.
- `HOST` is the host name or IP address of the remote computer.
- `COMMAND` is optional. If you give it, `ssh` runs only this command on the remote computer, prints the output and closes the connection.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-p PORT` | | Connects to `PORT` instead of port 22 |
| `-i FILE` | | Uses the private key in `FILE` to log in |
| `-l USER` | | Logs in as `USER`, the same as `USER@HOST` |
| `-v` | | Shows debug messages. Use `-vv` or `-vvv` for more detail |
| `-J HOST` | | Connects through a jump host (a server in the middle) |
| `-L LOCAL:HOST:PORT` | | Forwards a port on your computer to `HOST:PORT` through the server |
| `-N` | | Does not run a command. Use it with `-L` when you only need the port forward |
| `-t` | | Forces a terminal, needed for interactive programs such as `top` in `COMMAND` |
| `-C` | | Compresses the data, which can help on slow connections |
| `-X` | | Lets you run graphical programs from the server on your screen (X11 forwarding) |
| `-o OPTION` | | Sets an option from the SSH configuration file, for example `-o ConnectTimeout=5` |
| `-V` | | Shows the version and exits |

## Examples

### 1. Connect to a server

```bash
ssh alex@203.0.113.10
```

The first time you connect to a server, `ssh` asks you to confirm its identity:

```text
The authenticity of host '203.0.113.10 (203.0.113.10)' can't be established.
ED25519 key fingerprint is SHA256:4f2yR3vKk1q0x7cZtB9mG8w1hN5pLsQe2dUa6jYxVbE.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '203.0.113.10' (ED25519) to the list of known hosts.
alex@203.0.113.10's password:
```

Type `yes`, then your password. `ssh` saves the server's key in `~/.ssh/known_hosts` and checks it on every later connection.

### 2. Connect to another port

```bash
ssh -p 2222 alex@server.example.com
```

Use this when the SSH server does not listen on the default port 22.

### 3. Run one command on the server

```bash
ssh alex@server.example.com 'df -h /'
```

Example output:

```text
Filesystem      Size  Used Avail Use% Mounted on
/dev/vda1        25G  6.1G   19G  25% /
```

`ssh` runs the command, prints the output and closes the connection. Put the command in quotes so your local shell does not change it first.

### 4. Log in with an SSH key

First, create a key pair on your own computer:

```bash
ssh-keygen -t ed25519
```

Then copy the public key to the server:

```bash
ssh-copy-id alex@server.example.com
```

From now on, `ssh alex@server.example.com` logs you in with the key. If your key is not in the default place (`~/.ssh/id_ed25519`), tell `ssh` where it is:

```bash
ssh -i ~/.ssh/work_key alex@server.example.com
```

### 5. Find out why a connection fails

```bash
ssh -v alex@server.example.com
```

Example output:

```text
debug1: Connecting to server.example.com [203.0.113.10] port 22.
debug1: Connection established.
debug1: Authenticating to server.example.com:22 as 'alex'
debug1: Authentications that can continue: publickey,password
debug1: Offering public key: /home/alex/.ssh/id_ed25519 ED25519 SHA256:...
```

The debug lines show each step: the connection, the server key check and which keys and login methods are tried.

### 6. Reach a service on the server through a tunnel

```bash
ssh -N -L 8080:localhost:80 alex@server.example.com
```

While this runs, open `http://localhost:8080` on your computer to reach the web server on port 80 of the remote server. The traffic goes through the encrypted SSH connection. Press `Ctrl+C` to stop the tunnel.

### 7. Connect through a jump host

```bash
ssh -J alex@bastion.example.com alex@10.0.0.5
```

`ssh` first connects to `bastion.example.com` and from there to the private address `10.0.0.5`. Companies often use a jump host (also called a bastion) to protect servers that are not on the internet.

## Tips and common mistakes

- If you see `WARNING: REMOTE HOST IDENTIFICATION HAS CHANGED!`, the server's key is different from the one you saved. This happens after a server is reinstalled, but it can also mean someone is intercepting your connection. If you know the server was reinstalled, remove the old key with `ssh-keygen -R HOST` and connect again.
- `Permission denied (publickey)` means the server accepts only keys and did not accept yours. Check the user name and the key, and use `-v` to see which key was offered.
- Your private key must only be readable by you. If the permissions are too open, `ssh` refuses to use it. Fix it with `chmod 600 ~/.ssh/id_ed25519`.
- Never share your private key. Only the `.pub` file is safe to give to others.
- `ssh` uses a small `-p` for the port. `scp` uses a capital `-P`.

## Try it yourself

1. Run `ssh -V` to see which version of OpenSSH you have.
2. Run `ssh-keygen -t ed25519` and look at the two new files in `~/.ssh` with `ls -l ~/.ssh`.
3. If the SSH server runs on your own computer, run `ssh localhost 'hostname; whoami'`.

## Going further

- Save settings for servers you use often in `~/.ssh/config`. After that, `ssh web` is enough:

  ```text
  Host web
      HostName server.example.com
      User alex
      Port 2222
      IdentityFile ~/.ssh/work_key
  ```

- `ssh -D 1080 HOST` starts a SOCKS proxy, so a browser can send its traffic through the server.
- `ssh -R 9000:localhost:3000 HOST` does the opposite of `-L`. It makes a port on your computer reachable from the server.
- Type `~.` at the start of a line to close a connection that no longer responds.

## Related commands

- `scp`: copies files between computers over SSH.
- `rsync`: copies and syncs files over SSH, sending only the changes.
- `ssh-keygen`: creates and manages SSH keys.
- `ssh-copy-id`: copies your public key to a server.
- `sftp`: transfers files over SSH with an interactive prompt.
