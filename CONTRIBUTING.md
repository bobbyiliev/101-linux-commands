# Contributing

## Pull Requests

### Creating a Pull Request

This book has been designed so that people can easily expand it.
To request us to review changes that you create, you will need to create a pull request.
Creating a pull request is described in
 [this tutorial](https://www.digitalocean.com/community/tutorials/how-to-create-a-pull-request-on-github).

### Writing or updating a chapter

Every command chapter follows the same structure and writing style. Read [Guidelines.md](Guidelines.md) before you start, and use the [`ls` chapter](ebook/en/content/001-the-ls-command.md) as an example.

### File Location/Types

### [`ebook`](./ebook)

This directory holds all of the translations of the eBook.

### [`ebook/{LANG}`](./ebook/{LANG})

In the `ebook` directory we have the translations of the eBook in different languages.

If you are adding a new translation, make sure to make a copy of the `./ebook/en` directory and use the language code as the new directory name.

### [`ebook/{LANG}/content`](./ebook/{LANG}/content)

All the Markdown files for the '101 Linux commands' eBook are located within the [`content`](./content) directory for the specific language.

For example if you are adding a Bulgarian translation copy the `./ebook/en` folder to `./ebook/bg`, translate the `.md` files in the `content` directory and submit a PR.

### eBook Generation

The project uses [Ibis Next](https://github.com/Hi-Folks/ibis-next) developed by [Roberto Butti](https://github.com/roberto-butti), forked from the original [Ibis](https://github.com/themsaid/ibis/) by [Mohamed Said](https://github.com/themsaid).

Ibis Next supports generating PDF, EPUB, and HTML formats from Markdown content.

## Setup and Usage

1. Install dependencies:

```bash
composer install
```

1. Generate PDF (light theme):

```bash
composer run pdf
```

1. Generate PDF (dark theme):

```bash
composer run pdf-dark
```

1. Generate EPUB:

```bash
composer run epub
```

1. Generate HTML:

```bash
composer run html
```

For more information about Ibis Next, visit: [Getting started with Ibis Next](https://github.com/Hi-Folks/ibis-next)

## Contribution Examples

### Typical Git workflow

1. Fork the repository on GitHub and clone your fork locally.

```bash
git clone https://github.com/<your-user>/101-linux-commands.git
cd 101-linux-commands
```

1. Create a dedicated branch for your changes.

```bash
git checkout -b feature/add-cli-example
```

1. While you work, check your status and stage files deliberately.

```bash
git status
git add CONTRIBUTING.md
```

1. Commit with a descriptive message and push your branch.

```bash
git commit -m "docs: add CLI contribution examples"
git push origin feature/add-cli-example
```

### Working on the CLI

The `cli` folder holds `l101`, a command line tool that reads the chapters of this book. See [cli/README.md](cli/README.md) for how to run it and its tests.

## Issue Creation

In the event that you have an issue using the guide or have a suggestion for a change but don't want to contribute changes,
 we are more than happy to help.
Make sure that when you create your issue, it follows the format for the type of issue you select
 (it has individual templates for each issue type).

Issue template types include the following:

- Bug Reporting
- Feature Requests
- Help Requests
