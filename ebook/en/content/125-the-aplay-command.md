# The `aplay` command

The `aplay` command plays sound files from the command line.

## What it does

`aplay` is a simple audio player for ALSA (Advanced Linux Sound Architecture), the part of Linux that talks to the sound card. It plays WAV files and a few other simple formats. It does not play MP3 or other compressed formats. For those, use a media player such as `mpv` or `ffplay`.

You can use `aplay` to test if your speakers work, to play a sound at the end of a script, or to list the sound devices on your computer. Its partner command, `arecord`, records sound.

`aplay` needs a sound card or other audio device. You hear the result, so this chapter cannot show it. On a server or virtual machine without sound, `aplay -l` reports `no soundcards found`.

`aplay` is part of the `alsa-utils` package, which is installed on most desktop systems. If it is missing, install it with:

```bash
sudo apt install alsa-utils      # Ubuntu and Debian
sudo dnf install alsa-utils      # Fedora and Red Hat
```

## Syntax

```bash
aplay [OPTIONS] [FILE...]
```

- `OPTIONS` choose the device, the duration and the audio format.
- `FILE` is the sound file to play. You can give several files.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-l` | `--list-devices` | Lists the sound cards and audio devices |
| `-L` | `--list-pcms` | Lists the device names you can use with `-D` |
| `-D NAME` | `--device=NAME` | Plays on this device |
| `-d SECONDS` | `--duration=SECONDS` | Stops after this many seconds |
| `-q` | `--quiet` | Does not print the information line |
| `-f FORMAT` | `--format=FORMAT` | Sets the sample format for raw data, for example `S16_LE` or `cd` |
| `-r RATE` | `--rate=RATE` | Sets the sample rate in Hz for raw data, for example `44100` |
| `-c NUMBER` | `--channels=NUMBER` | Sets the number of channels for raw data (`1` mono, `2` stereo) |

## Examples

### 1. Play a test sound

The `alsa-utils` package includes some test files.

```bash
aplay /usr/share/sounds/alsa/Front_Center.wav
```

Example output:

```text
Playing WAVE '/usr/share/sounds/alsa/Front_Center.wav' : Signed 16 bit Little Endian, Rate 48000 Hz, Mono
```

You hear a voice that says "Front center". `aplay` reads the format from the header of the WAV file.

### 2. Play only the first seconds of a file

```bash
aplay -d 5 notes.wav
```

### 3. List the sound cards

```bash
aplay -l
```

The output shows each card and device with its number, for example `card 0` and `device 0`.

### 4. Play on a specific device

```bash
aplay -D plughw:1,0 notes.wav
```

This plays on card 1, device 0. `plughw` converts the sound to a format the device supports.

### 5. Play a sound at the end of a script

```bash
./backup.sh; aplay -q /usr/share/sounds/alsa/Front_Center.wav
```

## Tips and common mistakes

- If you play an MP3 or another unsupported file, `aplay` treats it as raw data and you hear loud noise. Convert the file to WAV first, or use another player.
- If you hear nothing, check the volume and mute settings with `alsamixer`.
- On desktops with PulseAudio or PipeWire, `aplay` plays through them by default, so the normal volume controls work.

## Related commands

- `arecord`: records sound from a microphone.
- `alsamixer`: changes the volume in the terminal.
- `speaker-test`: plays test tones on each speaker.
- `spd-say`: reads text aloud.
