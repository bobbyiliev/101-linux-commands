from l101.explain import explain_line, split_line


def parts(line):
    return [(part.text, part.meaning) for part in explain_line(line)[0].parts]


def test_splits_pipes_and_lists():
    assert split_line("ls -la | grep notes && echo done; pwd") == [
        ["ls", "-la"],
        ["grep", "notes"],
        ["echo", "done"],
        ["pwd"],
    ]


def test_short_options_written_together():
    assert parts("tar -xzvf backup.tar.gz") == [
        ("-x", "Extracts files from an archive"),
        ("-z", "Compresses or decompresses with gzip"),
        ("-v", "Lists each file as it is processed"),
        ("-f", "Sets the archive file name (value: backup.tar.gz)"),
    ]


def test_tar_letters_without_a_dash():
    assert [text for text, _ in parts("tar xzf a.tgz")] == ["-x", "-z", "-f"]


def test_long_options_with_and_without_equals():
    assert parts("tar --extract --file=a.tar") == [
        ("--extract", "Extracts files from an archive"),
        ("--file", "Sets the archive file name (value: a.tar)"),
    ]
    assert parts("tar --file a.tar")[0][1] == "Sets the archive file name (value: a.tar)"


def test_unknown_options_and_arguments():
    explained = explain_line("ls -lZ notes.txt")[0].parts

    assert [(p.text, p.known) for p in explained] == [("-lZ", False), ("notes.txt", True)]
    assert explained[1].meaning == "argument"


def test_single_dash_long_names_are_not_split():
    assert [text for text, _ in parts("ls -name")] == ["-name"]


def test_sudo_and_variables_are_noted():
    segment = explain_line("LANG=C sudo ls -a")[0]

    assert segment.command == "ls"
    assert len(segment.notes) == 2
    assert [p.text for p in segment.parts] == ["-a"]


def test_command_not_in_the_book():
    segment = explain_line("htop -d 5")[0]

    assert segment.chapter is None
    assert "man htop" in segment.notes[0]
