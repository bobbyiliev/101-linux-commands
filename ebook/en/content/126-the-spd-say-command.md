# The `spd-say` command

The `spd-say` command reads text aloud through your speakers.

## What it does

`spd-say` sends text to Speech Dispatcher, a service that turns text into speech. Speech Dispatcher passes the text to a speech engine, such as eSpeak NG, and plays the result on your sound card.

You can use `spd-say` to have a script tell you when a long job is done, or to test that text-to-speech works for screen readers such as Orca.

`spd-say` needs a sound device and a running speech service. You hear the result, so this chapter cannot show it. By default, `spd-say` returns at once and the speech plays in the background.

On Ubuntu and Debian, install the `speech-dispatcher` package. It is already installed on most desktop systems.

```bash
sudo apt install speech-dispatcher
```

On Fedora, `spd-say` is in the `speech-dispatcher-utils` package.

## Syntax

```bash
spd-say [OPTIONS] "TEXT"
```

- `OPTIONS` change the voice, speed, pitch and volume.
- `TEXT` is what to say. Put it in quotes.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-r NUMBER` | `--rate NUMBER` | Sets the speed, from `-100` to `100`. The default is `0` |
| `-p NUMBER` | `--pitch NUMBER` | Sets the pitch, from `-100` to `100` |
| `-i NUMBER` | `--volume NUMBER` | Sets the volume, from `-100` to `100` |
| `-l CODE` | `--language CODE` | Sets the language, for example `en`, `de` or `fr` |
| `-t TYPE` | `--voice-type TYPE` | Sets the voice, for example `male1` or `female1` |
| `-s` | `--spelling` | Spells the text letter by letter |
| `-w` | `--wait` | Waits until the text is spoken before it returns |
| `-S` | `--stop` | Stops the text that is being spoken |
| `-C` | `--cancel` | Cancels all text that is waiting to be spoken |

## Examples

### 1. Say a sentence

```bash
spd-say "Hello, welcome to Linux"
```

### 2. Speak slower

```bash
spd-say -r -50 "This is slower"
```

### 3. Use another language

```bash
spd-say -l de "Guten Tag"
```

### 4. Tell yourself when a job is done

```bash
./backup.sh && spd-say -w "Backup finished"
```

`-w` makes `spd-say` wait until the message is spoken, which is useful at the end of a script.

### 5. Stop the speech

```bash
spd-say -S
```

## Tips and common mistakes

- If you hear nothing, check that your sound works with `aplay` or `speaker-test` first.
- The voices available depend on the speech engine. Run `spd-say -L` to list the voices of the current engine.

## Related commands

- `aplay`: plays sound files.
- `espeak-ng`: a speech engine that you can also run directly.
- `echo`: prints text on the screen instead of speaking it.
