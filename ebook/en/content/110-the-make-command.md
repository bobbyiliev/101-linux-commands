# The `make` command

The `make` command runs the commands written in a file called `Makefile`, and runs only the steps whose files need to be updated.

## What it does

`make` was made to build programs from source code, but you can use it to automate any series of commands. You write the steps once in a file named `Makefile`, and then run them with a short command such as `make` or `make clean`.

A `Makefile` contains rules. Each rule has:

- a **target**: the name of the rule, often the name of a file to create.
- **prerequisites** (optional): files the target needs. If one of them is newer than the target, `make` runs the rule again.
- a **recipe**: the shell commands to run. Each recipe line must start with a tab character, not spaces.

With no arguments, `make` looks for a file named `GNUmakefile`, `makefile` or `Makefile` in the current directory and builds the first target in it. If the target file exists and is newer than its prerequisites, `make` does nothing, because the work is already done.

`make` is often not installed by default. Install it with `sudo apt install make` (or `sudo apt install build-essential` for a full set of build tools) on Ubuntu and Debian, or `sudo dnf install make` on Fedora and RHEL.

## Syntax

```bash
make [OPTIONS] [TARGET...] [VARIABLE=VALUE...]
```

- `OPTIONS` change how `make` runs, for example `-n` to show the commands without running them.
- `TARGET` is the rule to run. If you leave it out, `make` runs the first target in the file.
- `VARIABLE=VALUE` sets a variable for this run, for example `NAME=Sam`.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-f FILE` | `--file=FILE` | Reads `FILE` instead of `Makefile` |
| `-C DIRECTORY` | `--directory=DIRECTORY` | Changes to `DIRECTORY` before doing anything |
| `-n` | `--dry-run` | Prints the commands without running them |
| `-j N` | `--jobs=N` | Runs up to `N` recipes at the same time |
| `-k` | `--keep-going` | Continues with other targets after an error |
| `-B` | `--always-make` | Runs all rules, even if the targets are up to date |
| `-s` | `--silent` | Does not print the commands before running them |
| `-i` | `--ignore-errors` | Ignores errors in recipes |
| `-q` | `--question` | Runs nothing. The exit status shows whether the target is up to date |
| `-v` | `--version` | Shows the version and exits |

## Examples

### 1. Write a Makefile

Create a file named `Makefile` with this content. The indented lines must start with a tab.

```makefile
NAME = Alex

report.txt: names.txt
	sort names.txt > report.txt

hello:
	@echo "Hello, $(NAME)"

clean:
	rm -f report.txt

.PHONY: hello clean
```

This file has three targets:

- `report.txt` needs `names.txt` and creates a sorted copy of it.
- `hello` prints a greeting. The `@` at the start of the line hides the command itself, so you see only its output.
- `clean` deletes the file that the first rule created.

`NAME = Alex` defines a variable, and `$(NAME)` uses it. `.PHONY` tells `make` that `hello` and `clean` are names of tasks, not files.

### 2. Build the first target

Create a file `names.txt` with a few names, one per line, then run:

```bash
make
```

Example output:

```text
sort names.txt > report.txt
```

`make` prints each command before it runs it. Now `report.txt` contains the sorted names.

### 3. Run make again

```bash
make
```

Example output:

```text
make: 'report.txt' is up to date.
```

`report.txt` is newer than `names.txt`, so there is nothing to do. If you change `names.txt` and run `make` again, `make` runs the `sort` command again. This is what makes `make` fast for large projects: it only redoes the work that is needed.

### 4. Run a specific target

```bash
make hello
```

Example output:

```text
Hello, Alex
```

### 5. Set a variable on the command line

```bash
make hello NAME=Sam
```

Example output:

```text
Hello, Sam
```

A value on the command line replaces the value in the `Makefile`.

### 6. See what would run

```bash
make -n clean
```

Example output:

```text
rm -f report.txt
```

`-n` prints the commands but does not run them. Use it to check a `Makefile` before it deletes or changes anything.

### 7. Build software from source code

Many programs are built from source with these three steps:

```bash
./configure
make -j$(nproc)
sudo make install
```

`./configure` checks your system and creates a `Makefile`. `make` compiles the program, and `-j$(nproc)` uses all your CPUs to make it faster. `make install` copies the program to system directories, so it needs `sudo`. Always read the project's `README` or `INSTALL` file first, because the steps can be different.

### 8. Run make in another directory

```bash
make -C ~/projects/website build
```

This runs the `build` target from the `Makefile` in `~/projects/website`, without changing your current directory.

## Tips and common mistakes

- The error `Makefile:4: *** missing separator.  Stop.` almost always means that a recipe line starts with spaces instead of a tab. Many editors replace tabs with spaces, so check your editor settings.
- `make: *** No targets specified and no makefile found.  Stop.` means there is no `Makefile` in the current directory. Check where you are with `pwd`.
- `make: *** No rule to make target 'names.txt', needed by 'report.txt'.  Stop.` means a prerequisite file is missing.
- Each recipe line runs in its own shell. A `cd` on one line does not affect the next line. Write `cd build && ./run.sh` on one line instead.
- `make` names are case sensitive. `make Clean` and `make clean` are different targets.

## Try it yourself

1. Create the `Makefile` from example 1 and a `names.txt` file. Run `make` two times and compare the output.
2. Add a new name to `names.txt`, run `make` again, and check `report.txt`.
3. Add a target `count` that runs `wc -l names.txt`, then run `make count`.

## Going further

- Projects often have targets such as `all`, `test`, `install` and `clean`. Read the `Makefile` to see which ones exist.
- Automatic variables help you write shorter rules: `$@` is the target name and `$<` is the first prerequisite.
- [makefiletutorial.com](https://makefiletutorial.com/) explains Makefiles step by step with many examples.

## Related commands

- `gcc`: the C compiler that many `Makefile` rules call.
- `cmake`: a tool that creates Makefiles for larger projects.
- `nproc`: prints the number of CPUs, often used with `make -j`.
- `bash`: runs shell scripts, another way to automate commands.
