# The `ln` command

The `ln` command creates links, which are extra names that point to a file or directory.

## What it does

A link lets you reach a file from another place or under another name, without making a copy. Linux has two kinds of links, and `ln` creates both:

- **Symbolic link** (also called a soft link or symlink): a small file that contains the path to another file or directory. It works like a shortcut. It can point to a directory and to files on another disk. If you delete or move the original, the symbolic link breaks and points to nothing.
- **Hard link**: a second name for the same data on the disk. Both names are equal, and neither is the "original". The data stays on the disk until you delete every name. A hard link cannot point to a directory, and it must be on the same file system as the file.

By default, `ln` creates hard links. Most of the time you want a symbolic link, so you add `-s`.

## Syntax

```bash
ln [OPTIONS] TARGET LINK_NAME
ln [OPTIONS] TARGET... DIRECTORY
```

- `OPTIONS` choose the kind of link and what to do if the link name already exists.
- `TARGET` is the existing file or directory that the link points to.
- `LINK_NAME` is the name of the new link. If you leave it out, `ln` creates a link with the same name as the target in the current directory.
- `DIRECTORY` is an existing directory. `ln` creates one link inside it for each target.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-s` | `--symbolic` | Creates a symbolic link instead of a hard link |
| `-f` | `--force` | Replaces an existing file or link with the same name |
| `-i` | `--interactive` | Asks before replacing an existing file or link |
| `-v` | `--verbose` | Prints the name of each link it creates |
| `-r` | `--relative` | With `-s`, stores a path relative to the link's location |
| `-n` | `--no-dereference` | Treats an existing link to a directory as a normal file. Use it with `-sf` to replace such a link |
| `-b` | | Makes a backup of an existing file before replacing it |
| `-t DIRECTORY` | `--target-directory=DIRECTORY` | Creates the links inside `DIRECTORY` |

## Examples

### 1. Create a symbolic link to a file

```bash
ln -s notes.txt shortcut.txt
ls -l shortcut.txt
```

Example output:

```text
lrwxrwxrwx 1 alex alex 9 Mar  3 10:32 shortcut.txt -> notes.txt
```

The `l` at the start and the arrow `->` show that `shortcut.txt` is a symbolic link to `notes.txt`.

### 2. Create a symbolic link to a directory

```bash
ln -s /var/log logs
ls -l logs
```

Example output:

```text
lrwxrwxrwx 1 alex alex 8 Mar  3 10:32 logs -> /var/log
```

Now `cd logs` takes you to `/var/log`.

### 3. Create a hard link

```bash
ln notes.txt notes-hard.txt
ls -li notes.txt notes-hard.txt
```

Example output:

```text
6711978 -rw-r--r-- 2 alex alex 6 Mar  3 10:32 notes-hard.txt
6711978 -rw-r--r-- 2 alex alex 6 Mar  3 10:32 notes.txt
```

Both names have the same inode number (the first column), so they share the same data. The `2` after the permissions is the number of names (links) the file has.

### 4. Replace an existing link

`ln` refuses to overwrite an existing name:

```text
ln: failed to create symbolic link 'shortcut.txt': File exists
```

Add `-f` to replace it:

```bash
ln -sfv /etc/hosts shortcut.txt
```

Example output:

```text
'shortcut.txt' -> '/etc/hosts'
```

### 5. Create a relative symbolic link

```bash
ln -sr config/app.conf bin/app.conf
ls -l bin
```

Example output:

```text
total 0
lrwxrwxrwx 1 alex alex 18 Mar  3 10:32 app.conf -> ../config/app.conf
```

`ln` works out the relative path for you. A relative link keeps working if you move or rename the parent directory that holds both `config` and `bin`.

### 6. Link several files into a directory

```bash
sudo ln -s /opt/myapp/bin/myapp /opt/myapp/bin/myapp-cli /usr/local/bin/
```

This puts a link to each program in `/usr/local/bin`, so you can run them by name from anywhere. You need `sudo` because `/usr/local/bin` belongs to root.

### 7. See what happens when the target is deleted

This example uses the hard link `notes-hard.txt` from example 3.

```bash
ln -s notes.txt shortcut-to-notes.txt
rm notes.txt
cat shortcut-to-notes.txt
cat notes-hard.txt
```

Example output:

```text
cat: shortcut-to-notes.txt: No such file or directory
hello
```

The symbolic link is now broken, because it pointed to the name `notes.txt`. The hard link still works, because the data stays on the disk while any name points to it.

## Tips and common mistakes

- The order is `ln -s TARGET LINK_NAME`, the same order as `cp SOURCE DESTINATION`. The existing file comes first and the new name comes second.
- A relative target is stored as text and read from the link's location, not from your current directory. `ln -s notes.txt ~/Desktop/notes` creates a link that looks for `~/Desktop/notes.txt`. Use an absolute path or `-r` to avoid this.
- To see where a link points, use `ls -l LINK` or `readlink -f LINK`.
- Deleting a symbolic link with `rm LINK` deletes only the link, not the target. Do not add a trailing slash (`rm logs/`) when the link points to a directory.
- To update a link that points to a directory, use `ln -sfn NEW_TARGET LINK`. Without `-n`, `ln` creates the new link inside the old target directory.

## Try it yourself

1. Run `echo hello > original.txt`, then `ln -s original.txt link.txt` and `cat link.txt`.
2. Run `ls -l link.txt` and look for the arrow.
3. Run `ln original.txt hard.txt`, then `rm original.txt`. Compare `cat link.txt` and `cat hard.txt`.

## Going further

- `find . -xtype l` lists broken symbolic links below the current directory.
- `stat FILE` shows the number of hard links in the `Links:` field.
- Many systems use symbolic links to switch between versions, for example `/usr/bin/python3 -> python3.12`. On Debian and Ubuntu, the `update-alternatives` tool manages these links for you.

## Related commands

- `readlink`: prints where a symbolic link points.
- `ls`: shows links with `ls -l`, and inode numbers with `ls -i`.
- `cp`: copies files, and `cp -s` creates symbolic links.
- `stat`: shows the link count and other details of a file.
- `unlink`: deletes one file or link.
