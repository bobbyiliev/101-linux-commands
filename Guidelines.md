# Guidelines

This file contains some information and guidelines for contributing to the project.

## Why?
With multiple writers, editors, and PRs, keeping everything consistent for the reader should be a huge goal,
otherwise, going from page to page can lead the reader into more confusion rather than quickly helping them learn and grow.

## The Guidelines

*Obviously, this isn't a rulebook, and this itself should be discussed by everyone to ensure we get the best possible guidelines and design of the pages.*

The `ls` command by ZeusDes and BobbyIliev is used as an example because it has good formatting and useful information.

Commands and flags outside of code blocks should be highlighted with inline code, like so: `ls`.

- The start of the document should contain "The `X` command".
- Below this, add a short summary of what the command does, followed by code block examples.
- Next, add syntax information, such as where flags, extra options, directories, and other arguments go.
- Afterwards, include a table of common flags with the short flag, long flag, and description.
- Lastly, include any extra information, such as videos, interactive tutorials, useful links, or safety notes.


## Example

# The `ls` command

The `ls` command lets you see the files and directories inside a specific directory *(current working directory by default)*.
It normally lists files and directories in ascending alphabetical order.

### Examples:

1. To show the files inside your current working directory:

```
ls
```

2. To show the files and directories inside a specific directory:

```
ls {Directory_Path}
```

### Syntax:

```
ls [-OPTION] [DIRECTORY_PATH]
```

### Interactive training

In this interactive tutorial, you will learn the different ways to use the `ls` command:

[The ls command by Tony](https://devdojo.com/tnylea/ls-command)

### Additional Flags and their Functionalities:

|**Short Flag**   |**Long Flag**   |**Description**   |
|:---|:---|:---|
|`-l`|<center>-</center>|Show results in long format|
|`-S`|<center>-</center>|Sort results by file size|
|`-t`|<center>-</center>|Sort results by modification time|
|`-r`|`--reverse`|Show files and directories in reverse order *(descending alphabetical order)*|
|`-a`|`--all`|Show all files, including hidden files *(file names which begin with a period `.`)*|
|`-A`|`--almost-all`|Shows all like `-a` but without showing `.` (current working directory) and `..` (parent directory)|
|`-d`|`--directory`|Instead of listing the files and directories inside the directory, it shows information about the directory itself. It can be used with `-l` to show long format information|
|`-F`|`--classify`|Appends an indicator character to the end of each listed name, as an example: `/` character is appended after each directory name listed|
|`-h`|`--human-readable`|Like `-l`, but displays file sizes in human-readable units instead of bytes|
