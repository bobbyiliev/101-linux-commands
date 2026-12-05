# The `wget` command

The `wget` command downloads files from the web over HTTP, HTTPS and FTP.

## What it does

Give `wget` a URL, and it downloads the file into the current directory with the same name it has on the server. It shows a progress bar while it works and a short summary when it is done.

`wget` does not need a graphical interface, so it works well on servers and in scripts. It can resume a download that stopped, retry when the connection fails, keep running in the background, read a list of URLs from a file and download whole websites.

`wget` is installed on most Linux systems. If it is missing, install it with `sudo apt install wget` on Ubuntu and Debian, or `sudo dnf install wget` on Fedora and RHEL. (Fedora 40 and later install `wget2`, a newer version that accepts the same common options.)

## Syntax

```bash
wget [OPTIONS] URL...
```

- `OPTIONS` change where the file is saved, how the download runs, and more.
- `URL` is the address of the file to download. You can give more than one URL.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-O FILE` | `--output-document=FILE` | Saves the download as `FILE`. Use `-O -` to print it to the terminal |
| `-P DIRECTORY` | `--directory-prefix=DIRECTORY` | Saves the download in `DIRECTORY` |
| `-c` | `--continue` | Resumes a download that stopped before it finished |
| `-b` | `--background` | Runs the download in the background and writes progress to `wget-log` |
| `-q` | `--quiet` | Prints no output |
| `-i FILE` | `--input-file=FILE` | Downloads every URL listed in `FILE` |
| `-t NUMBER` | `--tries=NUMBER` | Tries `NUMBER` times before giving up (default is 20) |
| `-T SECONDS` | `--timeout=SECONDS` | Gives up on a connection after `SECONDS` |
| | `--limit-rate=RATE` | Limits the download speed, for example `--limit-rate=1m` |
| `-nc` | `--no-clobber` | Does not download a file again if it already exists |
| | `--spider` | Checks that the URL exists without downloading it |
| `-r` | `--recursive` | Follows links and downloads the linked pages too |

## Examples

### 1. Download a file

```bash
wget https://example.com/files/archive.tar.gz
```

Example output:

```text
--2026-12-05 10:36:31--  https://example.com/files/archive.tar.gz
Resolving example.com (example.com)... 172.66.147.243, 104.20.23.154
Connecting to example.com (example.com)|172.66.147.243|:443... connected.
HTTP request sent, awaiting response... 200 OK
Length: 10485760 (10M) [application/gzip]
Saving to: 'archive.tar.gz'

archive.tar.gz      100%[===================>]  10.00M  5.12MB/s    in 2.0s

2026-12-05 10:36:33 (5.12 MB/s) - 'archive.tar.gz' saved [10485760/10485760]
```

`200 OK` means the server found the file. The last line shows the file name and its size in bytes.

### 2. Save the file with another name

```bash
wget -O backup.tar.gz https://example.com/files/archive.tar.gz
```

### 3. Save the file in another directory

```bash
wget -P ~/Downloads https://example.com/files/archive.tar.gz
```

### 4. Resume a stopped download

```bash
wget -c https://example.com/files/ubuntu.iso
```

If a large download stops (for example because the connection drops), run the same command with `-c`. `wget` continues from where it stopped instead of starting again.

### 5. Download in the background

```bash
wget -b https://example.com/files/ubuntu.iso
```

Example output:

```text
Continuing in background, pid 4821.
Output will be written to 'wget-log'.
```

You can close the terminal and the download keeps running. Run `tail -f wget-log` to follow the progress.

### 6. Download a list of files

Put one URL per line in a text file, for example `urls.txt`, then run:

```bash
wget -i urls.txt
```

### 7. Print a page to the terminal

```bash
wget -q -O - https://example.com
```

`-O -` sends the content to the terminal instead of a file, and `-q` hides the progress messages. You can pipe the output into another command, such as `grep`.

### 8. Limit the download speed

```bash
wget --limit-rate=500k https://example.com/files/ubuntu.iso
```

This keeps the download from using all of your bandwidth. Use `k` for kilobytes and `m` for megabytes per second.

## Tips and common mistakes

- Put URLs that contain `&` or `?` in single quotes, for example `wget 'https://example.com/get?id=5&type=zip'`. Otherwise the shell treats `&` as a special character.
- If a file with the same name exists, `wget` does not overwrite it. It saves the new file as `archive.tar.gz.1`. Use `-O` to choose the name, or `-nc` to skip files that already exist.
- `-O` with a capital `O` sets the output file. `-o` with a small `o` writes the log messages to a file.
- Check downloaded files before you run them. Compare the checksum with the one on the website, for example with `sha256sum FILE`.

## Try it yourself

1. Run `wget https://example.com` and then `cat index.html`.
2. Run `wget -O example.html https://example.com` and check the new file with `ls -l`.
3. Run `wget --spider https://example.com` to check that the page exists without saving it.

## Going further

- `wget -m -k -np https://example.com/docs/` makes an offline copy (mirror) of a website. `-k` changes the links so they work offline, and `-np` stops `wget` from going to parent directories.
- `wget --user=alex --ask-password URL` downloads from a site that needs a login.
- `wget -N URL` downloads the file only if the server has a newer version than your copy.

## Related commands

- `curl`: transfers data to and from servers, and is often used to test web APIs.
- `scp`: copies files between computers over SSH.
- `rsync`: copies and syncs files, locally or over SSH.
- `sha256sum`: checks that a downloaded file is correct.
