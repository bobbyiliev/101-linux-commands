import json
from pathlib import Path
from typing import Dict, List, Optional, TypedDict


class CommandInfo(TypedDict):
    name: str
    description: str
    usage: str
    example: str
    notes: str
    source: str


FALLBACK_COMMANDS: List[CommandInfo] = [
    {
        "name": "ls",
        "description": (
            "List information about the files in the current directory. Options can "
            "modify output format, sort order, and more."
        ),
        "usage": "ls [OPTION]... [FILE]...",
        "example": "ls -la /var/log",
        "notes": (
            "- `-l` : use a long listing format\n"
            "- `-a` : show hidden files (starting with `.`)\n"
            "- `-h` : with -l, print sizes in human-readable format"
        ),
        "source": "",
    },
    {
        "name": "grep",
        "description": (
            "Search input files for lines containing a match to the given pattern."
        ),
        "usage": "grep [OPTION]... PATTERN [FILE]...",
        "example": 'grep -R "TODO" .',
        "notes": (
            "- `-i` : ignore case distinctions\n"
            "- `-R` : recursively search subdirectories\n"
            "- `-n` : show line numbers of matches"
        ),
        "source": "",
    },
    {
        "name": "cat",
        "description": "Concatenate files and print on the standard output.",
        "usage": "cat [OPTION] [FILE]...",
        "example": "cat /etc/passwd",
        "notes": (
            "- `-n` : number all output lines\n"
            "- `-b` : number non-blank lines"
        ),
        "source": "",
    },
    {
        "name": "mkdir",
        "description": "Create directories if they do not already exist.",
        "usage": "mkdir [OPTION]... DIRECTORY...",
        "example": "mkdir -p projects/python/app",
        "notes": (
            "- `-p` : create parent directories as needed\n"
            "- `-v` : print a message for each created directory"
        ),
        "source": "",
    },
]


def _data_path() -> Path:
    return Path(__file__).parent.parent / "data" / "commands.json"


def _normalize_item(item: Dict[str, object]) -> Optional[CommandInfo]:
    name = str(item.get("name", "")).strip().lower()
    if not name:
        return None

    return {
        "name": name,
        "description": str(item.get("description", "")).strip(),
        "usage": str(item.get("usage", "")).strip(),
        "example": str(item.get("example", "")).strip(),
        "notes": str(item.get("notes", "")).strip(),
        "source": str(item.get("source", "")).strip(),
    }


def load_commands() -> List[CommandInfo]:
    data_path = _data_path()
    if not data_path.exists():
        return FALLBACK_COMMANDS

    try:
        raw_data = json.loads(data_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return FALLBACK_COMMANDS

    if not isinstance(raw_data, list):
        return FALLBACK_COMMANDS

    commands: List[CommandInfo] = []
    seen = set()
    for item in raw_data:
        if not isinstance(item, dict):
            continue
        command = _normalize_item(item)
        if command is None or command["name"] in seen:
            continue
        commands.append(command)
        seen.add(command["name"])

    return commands or FALLBACK_COMMANDS


def load_command_map() -> Dict[str, CommandInfo]:
    command_map: Dict[str, CommandInfo] = {}
    for command in load_commands():
        command_map[command["name"]] = command
        for alias in command["name"].replace("/", " ").split():
            command_map.setdefault(alias, command)
    return command_map
