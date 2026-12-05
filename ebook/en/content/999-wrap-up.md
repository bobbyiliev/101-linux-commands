---
title: Wrap Up
---

# Conclusion

You have reached the end of the **101 Linux Commands** ebook. You now know how to move around the file system, work with files and text, manage users and processes, check disks and networks, and install software from the command line.

## What to do next

- **Practice every day.** Use the terminal for small tasks, even when a graphical tool would work. Commands are easy to forget when you do not use them.
- **Read the manual.** Run `man COMMAND` or `COMMAND --help` when you need an option that this book does not cover.
- **Write small scripts.** When you run the same commands again and again, put them in a Bash script. The [Introduction to Bash Scripting](https://github.com/bobbyiliev/introduction-to-bash-scripting) ebook is a free place to start.
- **Learn Git.** Most projects keep their code and configuration in Git. See the free [Introduction to Git and GitHub](https://github.com/bobbyiliev/introduction-to-git-and-github-ebook) ebook.
- **Go further with DevOps.** [DevOps Daily](https://devops-daily.com/) has hands-on tutorials, interactive simulators, quizzes and exercises about Docker, Kubernetes, Terraform, CI/CD and more.
- **Practice on a real server.** If you do not have a Linux machine, use a virtual machine on your computer, or create a server on [DigitalOcean](https://m.do.co/c/2a9bba940f39) with this referral link.

## Keep the book in your terminal

The `l101` command line tool contains the whole book, so you can look up a command without leaving the terminal:

```bash
pipx install "git+https://github.com/bobbyiliev/101-linux-commands#subdirectory=cli"
l101 tar
l101 explain "tar -xzvf backup.tar.gz"
l101 quiz
```

## Contribute to the book

This ebook is open source, and many people have helped write it. You can help too:

- Fix a mistake or a typo.
- Add a better example to a chapter.
- Write a chapter about a command that is not in the book yet.
- Translate the book into another language.

Read the [contributing guide](https://github.com/bobbyiliev/101-linux-commands/blob/main/CONTRIBUTING.md) and the [chapter guidelines](https://github.com/bobbyiliev/101-linux-commands/blob/main/Guidelines.md), then open a pull request on [GitHub](https://github.com/bobbyiliev/101-linux-commands).

## Thank you

- [Mohamed Said](https://github.com/themsaid), who created [Ibis](https://github.com/themsaid/ibis/), and [Roberto Butti](https://github.com/roberto-butti), who maintains [Ibis Next](https://github.com/Hi-Folks/ibis-next). This ebook is built with Ibis Next.
- [Suhail Kakar](https://twitter.com/SuhailKakar), who designed the cover of the earlier editions.
- Everyone from the Hacktoberfest and open source community who added chapters, examples and fixes.
- [DevDojo](https://devdojo.com) for its support.

## Other formats

This ebook is available as a PDF (light and dark theme), an EPUB file and a single HTML page. Download them from the [releases page](https://github.com/bobbyiliev/101-linux-commands/releases), or read it online at [bobbyiliev.github.io/101-linux-commands](https://bobbyiliev.github.io/101-linux-commands/).
