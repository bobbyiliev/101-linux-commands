# l101: the 101 Linux Commands CLI

`l101` lets you read and search the [101 Linux Commands](https://github.com/bobbyiliev/101-linux-commands) ebook in your terminal. It works offline, because the chapters are included in the package.

## Install

You need Python 3.10 or newer. Install it with [pipx](https://pipx.pypa.io/) (recommended) or pip:

```bash
pipx install "git+https://github.com/bobbyiliev/101-linux-commands#subdirectory=cli"
```

## Usage

Read the chapter about a command:

```bash
l101 tar
```

This is the same as `l101 show tar`. Long chapters open in a pager. Press `q` to quit.

Show only one part of a chapter:

```bash
l101 show tar --examples
l101 show tar --options
```

Find a command when you do not know its name:

```bash
l101 search disk space
```

Find out what each part of a command line does:

```bash
l101 explain "tar -xzvf backup.tar.gz"
```

Example output:

```text
tar  The tar command packs many files into one archive file and unpacks them again.
  -x    Extracts files from an archive
  -z    Compresses or decompresses with gzip
  -v    Lists each file as it is processed
  -f    Sets the archive file name (value: backup.tar.gz)
```

Put the command in quotes when it contains a pipe (`|`), `;` or `&&`, so your shell passes it to `l101` as one piece.

Practice with a short quiz. Each question has four answers. Type the letter of your answer and press `Enter`:

```bash
l101 quiz
l101 quiz --questions 10 --category text
```

Learn one new command each day:

```bash
l101 today
l101 today --random
```

See all commands, grouped by topic:

```bash
l101 list
l101 list --category network
```

Run `l101 --help` or `l101 COMMAND --help` for all options.

| Command | What it does |
|:---|:---|
| `l101 NAME` | Shows the chapter about a command |
| `l101 show NAME` | Same as above, with options to show only the examples or the options |
| `l101 search WORDS` | Finds commands by name or by what they do |
| `l101 explain "COMMAND LINE"` | Explains each option in a command line |
| `l101 quiz` | Asks a few multiple choice questions |
| `l101 today` | Shows the command of the day with examples |
| `l101 list` | Lists all commands by topic |

## Development

The tool is written in Python with [Typer](https://typer.tiangolo.com/) and [Rich](https://rich.readthedocs.io/). It uses [uv](https://docs.astral.sh/uv/) to manage dependencies.

```bash
cd cli
uv sync --group dev
uv run l101 ls
```

When you run it from the repository, it reads the chapters from `ebook/en/content`, so changes to a chapter show up right away.

Run the checks before you open a pull request:

```bash
uv run pytest
uv run black --check .
uv run isort --check-only .
uv run flake8 .
uv run mypy src
```

### How it reads the chapters

`src/l101/book.py` parses each chapter. It relies on the structure described in [Guidelines.md](../Guidelines.md):

- The title line gives the command names.
- The first paragraph is the summary shown in `list` and `search`.
- The `Common options` table gives the options. `explain` uses it, so an option missing from the table shows as unknown.
- The numbered `Examples` give the example commands.

`src/l101/categories.py` assigns each chapter to a topic. When you add a chapter, add its name to the right topic there.
