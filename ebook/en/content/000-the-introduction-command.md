# 101 Linux Commands

This free, open-source ebook explains the Linux commands you use every day. It is written for people who are new to Linux and the command line. If you are a developer, a system administrator, a DevOps engineer or a student, you will use the terminal sooner or later, and this book helps you get started.

## How to use this book

Each chapter covers one command and has the same parts:

- **What it does**: what the command is for and when you would use it.
- **Syntax**: how to write the command.
- **Common options**: a table of the options you will use most.
- **Examples**: numbered examples, from simple to more advanced, with example output.
- **Tips and common mistakes**: things that often confuse beginners.
- **Try it yourself**: a few small exercises.
- **Related commands**: other commands that do similar jobs or work well together.

You do not have to read the chapters in order. Start with the commands you need, such as `ls`, `cd`, `cp` and `mv`, and come back to the others later.

Commands are shown in code blocks like this:

```bash
ls -l
```

The output of a command, when shown, is in a separate block under the words "Example output". Your output will look a little different, because your files, users and system are different.

## Practice safely

The best way to learn is to type the commands yourself. Some commands, for example `rm`, `mkfs` or `fdisk`, can delete data. Their chapters have clear warnings, and the exercises only use files that you create.

If you want a separate machine to practice on, you can:

- run Linux in a virtual machine on your computer, for example with VirtualBox
- use Windows Subsystem for Linux (WSL) on Windows
- create a small Linux server in the cloud, for example on [DigitalOcean](https://m.do.co/c/2a9bba940f39) with this referral link

## The book in your terminal

The `l101` command line tool contains the whole book. You can read a chapter, search for a command or test yourself without leaving the terminal:

```bash
pipx install "git+https://github.com/bobbyiliev/101-linux-commands#subdirectory=cli"
l101 ls
l101 search disk space
```

## About the author

My name is Bobby Iliev. I have worked as a Linux DevOps engineer since 2014. I love Linux and open source, and I believe in sharing knowledge.

You can find my blog at [bobbyiliev.com](https://bobbyiliev.com), and follow me on Twitter [@bobbyiliev_](https://twitter.com/bobbyiliev_) and [YouTube](https://www.youtube.com/channel/UCQWmdHTeAO0UvaNqve9udRw).

## Sponsors

### DevOps Daily

[DevOps Daily](https://devops-daily.com/) has hands-on DevOps tutorials, interactive simulators, quizzes, exercises and a weekly newsletter. It covers Docker, Kubernetes, Terraform, CI/CD and more, and is a good next step after this book.

### DigitalOcean

DigitalOcean is a cloud platform where you can create Linux servers, databases and storage. If you are new to DigitalOcean, you can create an account and start your own servers with this referral link:

[Sign up for DigitalOcean](https://m.do.co/c/2a9bba940f39)

### DevDojo

The DevDojo is a place to learn web development and web design, and to share what you build with other developers.

[Join DevDojo](https://devdojo.com?ref=bobbyiliev)

## Hacktoberfest and contributors

This ebook started during [Hacktoberfest](https://hacktoberfest.com/), and many people from the open source community have added chapters, examples and fixes since then. Thank you to everyone who contributed.

## Ebook generation tool

This ebook is generated with [Ibis Next](https://github.com/Hi-Folks/ibis-next), developed by [Roberto Butti](https://github.com/roberto-butti) and based on the original [Ibis](https://github.com/themsaid/ibis/) by [Mohamed Said](https://github.com/themsaid). Ibis Next is a PHP tool that turns Markdown into PDF, EPUB and HTML.

## Book cover

The cover of the earlier editions was created by [Suhail Kakar](https://twitter.com/SuhailKakar).

## License

MIT License

Copyright (c) 2020 Bobby Iliev

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
