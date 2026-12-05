# The `tar` command

The `tar` command packs many files into one archive file and unpacks them again.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-c` | `--create` | Creates a new archive |
| `-x` | `--extract` | Extracts files from an archive |
| `-z` | `--gzip` | Compresses or decompresses with gzip |
| `-v` | `--verbose` | Lists each file as it is processed |
| `-f FILE` | `--file=FILE` | Sets the archive file name |

## Examples

### 1. Unpack an archive

```bash
tar -xzvf backup.tar.gz
```
