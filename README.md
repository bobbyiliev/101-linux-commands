<p align="center"><img src="https://raw.githubusercontent.com/bobbyiliev/101-linux-commands/main/ebook/en/assets/cover.jpg" height="450" width="auto" alt="101 Linux Commands cover"></p>

<div align="center">
    <p>
        <a name="stars"><img src="https://img.shields.io/github/stars/bobbyiliev/101-linux-commands?style=for-the-badge"></a>
        <a name="forks"><img src="https://img.shields.io/github/forks/bobbyiliev/101-linux-commands?logoColor=green&style=for-the-badge"></a>
        <a name="contributions"><img src="https://img.shields.io/github/contributors/bobbyiliev/101-linux-commands?logoColor=green&style=for-the-badge"></a>
        <a name="ebook" href="https://bobbyiliev.github.io/101-linux-commands/" target="_blank"><img src="https://img.shields.io/static/v1?label=eBook&message=Read%20Online&color=orange&logoColor=green&style=for-the-badge&logo=github"></a>
        <a name="license"><img src="https://img.shields.io/github/license/bobbyiliev/101-linux-commands?style=for-the-badge"></a>
    </p>
</div>

# 101 Linux Commands

A free, open-source ebook that explains the Linux commands you use every day. It is written for people who are new to Linux and the command line.

Each chapter covers one command and follows the same structure:

- what the command does and when to use it
- the syntax and the most common options
- examples with real output
- common mistakes and tips
- a few small exercises to try on your own machine

**If the book helps you, please give the repository a star.**

## Read the book

- **Online**: [bobbyiliev.github.io/101-linux-commands](https://bobbyiliev.github.io/101-linux-commands/)
- **PDF**: [light theme](https://github.com/bobbyiliev/101-linux-commands/releases/latest/download/101-linux-commands-light.pdf) or [dark theme](https://github.com/bobbyiliev/101-linux-commands/releases/latest/download/101-linux-commands-dark.pdf)
- **EPUB** for e-readers: [101-linux-commands.epub](https://github.com/bobbyiliev/101-linux-commands/releases/latest/download/101-linux-commands.epub)
- **HTML**, one page: [101-linux-commands.html](https://github.com/bobbyiliev/101-linux-commands/releases/latest/download/101-linux-commands.html)

Older versions are on the [releases page](https://github.com/bobbyiliev/101-linux-commands/releases).

## Use the book in your terminal

`l101` is a small command line tool that has the whole book inside it, so it works offline. You need Python 3.10 or newer:

```bash
pipx install "git+https://github.com/bobbyiliev/101-linux-commands#subdirectory=cli"
```

Then:

```bash
l101 tar                               # read the chapter about tar
l101 search disk space                 # find a command by what it does
l101 explain "tar -xzvf backup.tar.gz" # explain each option in a command
l101 quiz                              # test yourself
l101 today                             # learn one command a day
```

See the [CLI README](cli/README.md) for more.

## Sponsors

Thank you to the sponsors who support this book.

- **[DevOps Daily](https://devops-daily.com/)**: hands-on DevOps tutorials, interactive simulators, quizzes and exercises, and a weekly newsletter. A good next step after this book, with topics like Docker, Kubernetes, Terraform and CI/CD.
- **[DigitalOcean](https://m.do.co/c/2a9bba940f39)**: if you need a Linux server to try the commands in this book, you can create one on DigitalOcean with this referral link.

## Chapters

### Moving around and viewing files

- [The `ls` command](ebook/en/content/001-the-ls-command.md)
- [The `cd` command](ebook/en/content/002-the-cd-command.md)
- [The `pwd` command](ebook/en/content/006-the-pwd-command.md)
- [The `dir` command](ebook/en/content/057-the-dir-command.md)
- [The `tree` command](ebook/en/content/095-the-tree-command.md)
- [The `cat` and `tac` commands](ebook/en/content/003-the-cat-tac-command.md)
- [The `head` command](ebook/en/content/004-the-head-command.md)
- [The `tail` command](ebook/en/content/005-the-tail-command.md)
- [The `less` command](ebook/en/content/132-the-less-command.md)
- [The `nl` command](ebook/en/content/129-the-nl-command.md)
- [The `stat` command](ebook/en/content/079-the-stat-command.md)

### Creating, copying and deleting files

- [The `touch` command](ebook/en/content/007-the-touch-command.md)
- [The `mkdir` command](ebook/en/content/014-the-mkdir-command.md)
- [The `cp` command](ebook/en/content/031-the-cp-command.md)
- [The `mv` command](ebook/en/content/032-the-mv-command.md)
- [The `rm` command](ebook/en/content/040-the-rm-command.md)
- [The `rmdir` command](ebook/en/content/103-the-rmdir-command.md)
- [The `ln` command](ebook/en/content/137-the-ln-command.md)
- [The `split` command](ebook/en/content/078-the-split-command.md)
- [The `basename` command](ebook/en/content/111-the-basename-command.md)

### Finding files and getting help

- [The `find` command](ebook/en/content/102-the-find-command.md)
- [The `locate` command](ebook/en/content/049-the-locate-command.md)
- [The `whereis` command](ebook/en/content/096-the-whereis-command.md)
- [The `which` command](ebook/en/content/114-the-which-command.md)
- [The `whatis` command](ebook/en/content/016-the-whatis-command.md)
- [The `apropos` command](ebook/en/content/155-the-apropos-command.md)
- [The `man` command](ebook/en/content/024-the-man-command.md)
- [The `help` command](ebook/en/content/011-the-help-command.md)

### Working with text

- [The `grep` command](ebook/en/content/107-the-grep-command.md)
- [The `sed` command](ebook/en/content/099-the-sed-command.md)
- [The `awk` command](ebook/en/content/090-the-awk-command.md)
- [The `cut` command](ebook/en/content/098-the-cut-command.md)
- [The `sort` command](ebook/en/content/059-the-sort-command.md)
- [The `uniq` command](ebook/en/content/074-the-uniq-command.md)
- [The `wc` command](ebook/en/content/118-the-wc-command.md)
- [The `tr` command](ebook/en/content/119-the-tr-command.md)
- [The `paste` command](ebook/en/content/060-the-paste-command.md)
- [The `diff` and `sdiff` commands](ebook/en/content/062-the-diff-sdiff-command.md)
- [The `cmp` command](ebook/en/content/134-the-cmp-command.md)
- [The `fold` command](ebook/en/content/123-the-fold-command.md)
- [The `column` command](ebook/en/content/162-the-column-command.md)
- [The `shuf` command](ebook/en/content/131-the-shuf-command.md)
- [The `echo` command](ebook/en/content/021-the-echo-command.md)
- [The `printf` command](ebook/en/content/097-the-printf-command.md)
- [The `xargs` command](ebook/en/content/092-the-xargs-command.md)
- [The `expr` command](ebook/en/content/135-the-expr-command.md)

### Archives and compression

- [The `tar` command](ebook/en/content/063-the-tar-command.md)
- [The `gzip` command](ebook/en/content/015-the-gzip-command.md)
- [The `gunzip` command](ebook/en/content/064-the-gunzip-command.md)
- [The `zcat` command](ebook/en/content/122-the-zcat-command.md)
- [The `bzip2` command](ebook/en/content/069-the-bzip2-command.md)
- [The `zip` command](ebook/en/content/054-the-zip-command.md)
- [The `unzip` command](ebook/en/content/055-the-unzip-command.md)
- [The `cpio` command](ebook/en/content/152-the-cpio-command.md)

### Users and permissions

- [The `chmod` command](ebook/en/content/106-the-chmod-command.md)
- [The `chown` command](ebook/en/content/101-the-chown-command.md)
- [The `useradd` command](ebook/en/content/080-the-useradd-command.md)
- [The `userdel` command](ebook/en/content/081-the-userdel-command.md)
- [The `usermod` command](ebook/en/content/082-the-usermod-command.md)
- [The `passwd` command](ebook/en/content/025-the-passwd-command.md)
- [The `groups` command](ebook/en/content/023-the-groups-command.md)
- [The `sudo` command](ebook/en/content/051-the-sudo-command.md)
- [The `su` command](ebook/en/content/044-the-su-command.md)
- [The `quota` command](ebook/en/content/124-the-quota-command.md)

### Logins and sessions

- [The `who` command](ebook/en/content/017-the-who-command.md)
- [The `w` command](ebook/en/content/026-the-w-command.md)
- [The `whoami` command](ebook/en/content/027-the-whoami-command.md)
- [The `finger` command](ebook/en/content/022-the-finger-command.md)
- [The `last` command](ebook/en/content/048-the-last-command.md)
- [The `login` command](ebook/en/content/029-the-login-command.md)
- [The `exit` command](ebook/en/content/061-the-exit-command.md)
- [The `wall` command](ebook/en/content/136-the-wall-command.md)
- [The `tty` command](ebook/en/content/158-the-tty-command.md)
- [The `clear` command](ebook/en/content/043-the-clear-command.md)

### Processes

- [The `ps` command](ebook/en/content/033-the-ps-command.md)
- [The `pstree` command](ebook/en/content/094-the-pstree-command.md)
- [The `kill` command](ebook/en/content/034-the-kill-command.md)
- [The `killall` command](ebook/en/content/035-the-killall-command.md)
- [The `pidof` command](ebook/en/content/130-the-pidof-command.md)
- [The `top` and `htop` commands](ebook/en/content/019-the-top-htop-command.md)
- [The `nice` and `renice` commands](ebook/en/content/117-the-nice-command.md)
- [The `ionice` command](ebook/en/content/083-the-ionice-command.md)
- [The `nohup` command](ebook/en/content/093-the-nohup-command.md)
- [The `sleep` command](ebook/en/content/077-the-sleep-command.md)
- [The `screen` command](ebook/en/content/108-the-screen-command.md)

### The shell and job control

- [The `jobs` command](ebook/en/content/141-the-jobs-command.md)
- [The `bg` command](ebook/en/content/142-the-bg-command.md)
- [The `fg` command](ebook/en/content/143-the-fg-command.md)
- [The `wait` command](ebook/en/content/121-the-wait-command.md)
- [The `watch` command](ebook/en/content/140-the-watch-command.md)
- [The `time` command](ebook/en/content/144-the-time-command.md)
- [The `history` command](ebook/en/content/028-the-history-command.md)
- [The `!!` command](ebook/en/content/157-the-bangbang-command.md)
- [The `alias` command](ebook/en/content/113-the-alias-command.md)
- [The `export` command](ebook/en/content/145-the-export-command.md)
- [The `env` command](ebook/en/content/036-the-env-command.md)
- [The `printenv` command](ebook/en/content/037-the-printenv-command.md)

### System information

- [The `uname` command](ebook/en/content/013-the-uname-command.md)
- [The `lscpu` command](ebook/en/content/030-the-lscpu-command.md)
- [The `free` command](ebook/en/content/018-the-free-command.md)
- [The `df` command](ebook/en/content/010-the-df-command.md)
- [The `du` command](ebook/en/content/084-the-du-command.md)
- [The `ncdu` command](ebook/en/content/073-the-ncdu-command.md)
- [The `iostat` command](ebook/en/content/050-the-iostat-command.md)
- [The `vmstat` command](ebook/en/content/071-the-vmstat-command.md)
- [The `mpstat` command](ebook/en/content/072-the-mpstat-command.md)
- [The `lsb_release` command](ebook/en/content/153-the-lsb_release-command.md)
- [The `dmidecode` command](ebook/en/content/154-the-dmidecode-command.md)
- [The `lspci` command](ebook/en/content/159-the-lspci-command.md)

### Services, logs and scheduling

- [The `systemctl` command](ebook/en/content/138-the-systemctl-command.md)
- [The `service` command](ebook/en/content/070-the-service-command.md)
- [The `journalctl` command](ebook/en/content/139-the-journalctl-command.md)
- [The `dmesg` command](ebook/en/content/156-the-dmesg-command.md)
- [The `shutdown` command](ebook/en/content/056-the-shutdown-command.md)
- [The `reboot` command](ebook/en/content/058-the-reboot-command.md)
- [The `crontab` command](ebook/en/content/091-the-crontab-command.md)
- [The `hostname` command](ebook/en/content/038-the-hostname-command.md)
- [The `hostnamectl` command](ebook/en/content/065-the-hostnamectl-command.md)
- [The `date` command](ebook/en/content/115-the-date-command.md)
- [The `cal` command](ebook/en/content/008-the-cal-command.md)

### Disks and file systems

- [The `lsblk` command](ebook/en/content/104-the-lsblk-command.md)
- [The `mount` command](ebook/en/content/116-the-mount-command.md)
- [The `fdisk` command](ebook/en/content/120-the-fdisk-command.md)
- [The `parted` command](ebook/en/content/128-the-parted-command.md)
- [The `cfdisk` command](ebook/en/content/160-the-cfdisk-command.md)
- [The `mkfs` command](ebook/en/content/151-the-mkfs-command.md)
- [The `fsck` command](ebook/en/content/150-the-fsck-command.md)
- [The `badblocks` command](ebook/en/content/149-the-badblocks-command.md)

### Networking

- [The `ping` command](ebook/en/content/085-the-ping-command.md)
- [The `traceroute` command](ebook/en/content/147-the-traceroute-command.md)
- [The `dig` command](ebook/en/content/087-the-dig-command.md)
- [The `nslookup` command](ebook/en/content/133-the-nslookup-command.md)
- [The `whois` command](ebook/en/content/088-the-whois-command.md)
- [The `ifconfig` command](ebook/en/content/041-the-ifconfig-command.md)
- [The `ip` command](ebook/en/content/042-the-ip-command.md)
- [The `netstat` command](ebook/en/content/067-the-netstat-command.md)
- [The `lsof` command](ebook/en/content/068-the-lsof-command.md)
- [The `nc` command](ebook/en/content/109-the-nc-command.md)
- [The `wget` command](ebook/en/content/045-the-wget-command.md)
- [The `curl` command](ebook/en/content/046-the-curl-command.md)
- [The `ssh` command](ebook/en/content/089-the-ssh-command.md)
- [The `scp` command](ebook/en/content/076-the-scp-command.md)
- [The `rsync` command](ebook/en/content/086-the-rsync-command.md)
- [The `nmcli` command](ebook/en/content/148-the-nmcli-command.md)
- [The `nmtui` command](ebook/en/content/163-the-nmtui-command.md)
- [The `ifplugstatus` command](ebook/en/content/161-the-ifplugstatus-command.md)
- [The `iptables` command](ebook/en/content/066-the-iptables-command.md)
- [The `ufw` command](ebook/en/content/146-the-ufw-command.md)

### Packages, editors and tools

- [The `apt` command](ebook/en/content/052-the-apt-command.md)
- [The `yum` command](ebook/en/content/053-the-yum-command.md)
- [The `rpm` command](ebook/en/content/075-the-rpm-command.md)
- [The `nano` command](ebook/en/content/039-the-nano-command.md)
- [The `vim` command](ebook/en/content/100-the-vim-command.md)
- [The `make` command](ebook/en/content/110-the-make-command.md)
- [The `bc` command](ebook/en/content/009-the-bc-command.md)
- [The `factor` command](ebook/en/content/012-the-factor-command.md)

### Fun and extras

- [The `yes` command](ebook/en/content/047-the-yes-command.md)
- [The `sl` command](ebook/en/content/020-the-sl-command.md)
- [The `cmatrix` command](ebook/en/content/105-the-cmatrix-command.md)
- [The `banner` command](ebook/en/content/112-the-banner-command.md)
- [The `xeyes` command](ebook/en/content/127-the-xeyes-command.md)
- [The `aplay` command](ebook/en/content/125-the-aplay-command.md)
- [The `spd-say` command](ebook/en/content/126-the-spd-say-command.md)

## More resources

- [Linux cheat sheet](CHEATSHEET.md): a short reference for the file system layout, wildcards, regular expressions, redirection, permissions, SSH, cron jobs and more.
- [Introduction to Linux](https://leanpub.com/introduction-to-linux): a guide to Linux for beginners.
- [Introduction to Bash Scripting](https://github.com/bobbyiliev/introduction-to-bash-scripting)
- [Introduction to Git and GitHub](https://github.com/bobbyiliev/introduction-to-git-and-github-ebook)
- [Introduction to SQL](https://github.com/bobbyiliev/introduction-to-sql)
- [Introduction to Docker](https://github.com/bobbyiliev/introduction-to-docker-ebook)
- [Introduction to Kubernetes](https://github.com/bobbyiliev/introduction-to-kubernetes-ebook)
- [Introduction to Laravel Go](https://github.com/bobbyiliev/introduction-to-laravel-go-ebook)
- [DevDojo](https://devdojo.com?ref=bobbyiliev), [Tails](http://devdojo.com/tails) and [Canva](https://www.canva.com/join/determined-cork-learn)

## Build the ebook

The ebook is built with [Ibis Next](https://github.com/Hi-Folks/ibis-next). You need PHP 8.1 or newer and Composer.

```bash
composer install
composer run pdf        # PDF, light theme
composer run pdf-dark   # PDF, dark theme
composer run epub       # EPUB
composer run html       # one HTML page, also copied to index.html
```

The files are saved in `ebook/en/export/`. Every merge to `main` rebuilds them and updates the online version. A new release is created by running the "eBook Build, Deploy & Release" workflow from the Actions tab.

## Contributing

Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) to get started, and [Guidelines.md](Guidelines.md) for the chapter structure and writing style.

## Star history

[![Star History Chart](https://api.star-history.com/svg?repos=bobbyiliev/101-linux-commands&type=date&legend=top-left)](https://www.star-history.com/#bobbyiliev/101-linux-commands&type=date&legend=top-left)

## License

[MIT](LICENSE)
