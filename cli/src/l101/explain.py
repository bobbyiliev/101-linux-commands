"""Explain each part of a command line using the options tables in the book."""

from __future__ import annotations

import shlex
from dataclasses import dataclass, field
from typing import List, Optional

from l101.book import Chapter, Option, find_chapter

SEPARATORS = {"|", "||", "&&", ";"}
# Commands that also accept option letters without a leading dash, as in `tar xzf`
DASHLESS = {"tar", "ps"}


@dataclass
class Part:
    text: str
    meaning: str
    known: bool = True


@dataclass
class Segment:
    command: str
    chapter: Optional[Chapter]
    parts: List[Part] = field(default_factory=list)
    notes: List[str] = field(default_factory=list)


def split_line(line: str) -> List[List[str]]:
    """Split a command line into the commands joined by pipes, ;, && and ||."""
    lexer = shlex.shlex(line, posix=True, punctuation_chars="|&;")
    lexer.whitespace_split = True
    segments: List[List[str]] = [[]]
    for token in lexer:
        if token in SEPARATORS:
            segments.append([])
        else:
            segments[-1].append(token)
    return [segment for segment in segments if segment]


def explain_line(line: str) -> List[Segment]:
    return [explain_words(words) for words in split_line(line)]


def explain_words(words: List[str]) -> Segment:
    notes = []
    while words and "=" in words[0] and not words[0].startswith("-"):
        notes.append(f"{words[0]} sets an environment variable for this command.")
        words = words[1:]
    if len(words) > 1 and words[0] == "sudo":
        notes.append("sudo runs the command as the root user (administrator).")
        words = words[1:]

    command, args = words[0], words[1:]
    chapter = find_chapter(command)
    segment = Segment(command, chapter, notes=notes)
    if chapter is None:
        segment.notes.append(f"The book has no chapter about {command}. Try: man {command}")
        return segment

    if args and command in DASHLESS and not args[0].startswith("-") and args[0].isalpha():
        if all(chapter.find_option("-" + letter) for letter in args[0]):
            args = ["-" + args[0], *args[1:]]

    segment.parts = explain_args(chapter, args)
    return segment


def explain_args(chapter: Chapter, args: List[str]) -> List[Part]:
    parts: List[Part] = []
    i = 0
    options_done = False

    while i < len(args):
        arg = args[i]
        i += 1

        if options_done or not arg.startswith("-") or arg == "-":
            parts.append(Part(arg, "argument"))
            continue
        if arg == "--":
            options_done = True
            parts.append(Part(arg, "end of options, everything after it is an argument"))
            continue

        if arg.startswith("--"):
            name, _, value = arg.partition("=")
            option = chapter.find_option(name)
            if option is None:
                parts.append(unknown(chapter, arg))
                continue
            if option.takes_value and not value and i < len(args):
                value = args[i]
                i += 1
            parts.append(option_part(name, option, value))
            continue

        option = chapter.find_option(arg)
        if option is not None:
            value = ""
            if option.takes_value and i < len(args):
                value = args[i]
                i += 1
            parts.append(option_part(arg, option, value))
            continue

        if not is_cluster(chapter, arg):
            # Options like `find -name` use one dash for a long name
            parts.append(unknown(chapter, arg))
            continue
        i += explain_cluster(chapter, arg, args[i:], parts)

    return parts


def is_cluster(chapter: Chapter, arg: str) -> bool:
    """True for short options written together, like -xzvf, where each letter is known."""
    letters = arg[1:]
    for position, letter in enumerate(letters):
        option = chapter.find_option("-" + letter)
        if option is None:
            return False
        if option.takes_value:
            return True
    return len(letters) > 1


def explain_cluster(chapter: Chapter, arg: str, rest: List[str], parts: List[Part]) -> int:
    """Explain short options written together, like -xzvf. Returns how many values it used."""
    letters = arg[1:]
    for position, letter in enumerate(letters):
        flag = "-" + letter
        option = chapter.find_option(flag)
        if option is None:
            parts.append(unknown(chapter, flag))
            continue
        if option.takes_value:
            attached = letters[position + 1 :]
            if attached:
                parts.append(option_part(flag, option, attached))
                return 0
            if rest:
                parts.append(option_part(flag, option, rest[0]))
                return 1
        parts.append(option_part(flag, option, ""))
    return 0


def option_part(flag: str, option: Option, value: str) -> Part:
    meaning = option.description
    if value:
        meaning += f" (value: {value})"
    return Part(flag, meaning)


def unknown(chapter: Chapter, flag: str) -> Part:
    return Part(
        flag, f"not in the {chapter.name} chapter, see: man {chapter.name}", known=False
    )
