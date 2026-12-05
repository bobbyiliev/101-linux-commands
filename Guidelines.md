# Guidelines

This book is for people who are new to Linux. Every command chapter uses the same structure, so readers know where to look and can move from one chapter to the next without relearning the layout.

The [`ls` chapter](ebook/en/content/001-the-ls-command.md) is the reference. When in doubt, do what it does.

## Chapter structure

Use these sections, in this order. Keep the heading names exactly as written here.

````markdown
# The `name` command

One sentence that says what the command does.

## What it does

Two to four short paragraphs: what the command is for, when you would use it,
and what it does by default.

## Syntax

```bash
name [OPTIONS] ARGUMENT
```

- `OPTIONS` ...
- `ARGUMENT` ...

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-a` | `--all` | ... |
| `-l` | | ... |

## Examples

### 1. A short title that says what the example does

```bash
name -a
```

Example output:

```text
...
```

One or two sentences that explain the result.

## Tips and common mistakes

- ...

## Try it yourself

1. ...

## Going further

- ...

## Related commands

- `other`: what it does.
````

### Notes on each section

- **Title**: always `# The `name` command`, with the command name in backticks. For two related commands, use both names, for example `# The `cat` and `tac` commands`.
- **Summary**: the first paragraph is one sentence. The CLI shows it in search results, so it has to make sense on its own.
- **What it does**: explain the idea before the details. Mention what happens when you run the command with no options.
- **Syntax**: one code block, then a short list that explains each placeholder. Write placeholders in capital letters, such as `FILE` or `DIRECTORY`.
- **Common options**: up to about 12 options a beginner will use. Leave the long form cell empty when there is none. The CLI reads this table, so keep the three columns and their names.
- **Examples**: 4 to 8 numbered examples, from simple to more advanced. Each one has a short title, the command, example output when it helps, and a short explanation. Use `bash` for commands and `text` for output. Do not put a `$` prompt in front of commands. Add `sudo` when the command needs administrator rights.
- **Tips and common mistakes**: things that confuse beginners, safety warnings, and differences between Linux distributions.
- **Try it yourself**: two or three small tasks the reader can do on their own machine. They must be safe to run.
- **Going further**: optional. Advanced options and use cases go here, kept short.
- **Related commands**: commands that are often used together with this one, or that do a similar job.

If a section has nothing useful to say for a command, leave it out instead of filling it.

## Writing style

Many readers do not speak English as their first language. Write so that they can follow without a dictionary.

- Use short sentences and common words. Prefer "use" to "utilize", "start" to "initiate", "show" to "display".
- Write to the reader as "you", in the present tense.
- Explain a term the first time you use it, for example "the home directory (your personal folder, such as `/home/alex`)".
- Do not use em dashes (long dashes). Use a comma, a period or parentheses instead.
- Do not use rhetorical questions or phrases like "this is not X, it is Y".
- Avoid filler and hype words such as: simply, just, easily, powerful, robust, seamless, crucial, essential, comprehensive, leverage, utilize, delve, unlock, journey, handy, versatile, "it's worth noting", "whether you are ... or ...".
- Do not use emojis in chapters.
- Put commands, options, file names and paths in inline code, for example `ls -l` or `/etc/passwd`.
- Use realistic example names, such as `notes.txt`, `backup.tar.gz` or the user `alex`.

## File names

Chapter files live in `ebook/en/content` and are named `NNN-the-name-command.md`, where `NNN` is the next free number. Each number is used once.

When you add a new chapter, also add its name to the right topic in [`cli/src/l101/categories.py`](cli/src/l101/categories.py), so it shows up in `l101 list`.

## Automatic checks

The tests in `cli/tests/test_real_book.py` run on every pull request that changes a chapter. They check the title line, the section names and their order, the options table, long dashes, and that every chapter has a topic. To run them yourself:

```bash
cd cli
uv sync --group dev
uv run pytest tests/test_real_book.py
```
