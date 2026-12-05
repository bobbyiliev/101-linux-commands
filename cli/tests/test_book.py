from l101.book import find_chapter, load_book, search, slug_from_filename


def test_loads_command_chapters_only():
    slugs = [chapter.slug for chapter in load_book()]

    assert slugs == ["ls", "cat-tac", "tar", "ping"]


def test_reads_title_summary_options_and_examples():
    ls = find_chapter("ls")

    assert ls.names == ["ls"]
    assert ls.summary == "The ls command lists the files and folders in a directory."
    assert [option.label for option in ls.options] == [
        "-l",
        "-a, --all",
        "-h, --human-readable",
    ]
    assert [example.command for example in ls.examples] == ["ls", "ls -a"]
    assert ls.category == "Moving around and viewing files"


def test_finds_a_chapter_by_any_of_its_names():
    assert find_chapter("tac").slug == "cat-tac"
    assert find_chapter("CAT").slug == "cat-tac"
    assert find_chapter("cat-tac").slug == "cat-tac"
    assert find_chapter("nope") is None


def test_option_values_are_not_part_of_the_flag():
    tar = find_chapter("tar")

    assert tar.find_option("-f").long_flags == ["--file"]
    assert tar.find_option("--gzip").flags == ["-z"]


def test_search_ranks_name_matches_first():
    assert [c.slug for c in search("ls")][0] == "ls"
    assert [c.slug for c in search("archive")] == ["tar"]
    assert search("nothing matches this") == []


def test_slug_from_filename():
    assert slug_from_filename("003-the-cat-tac-command.md") == "cat-tac"
    assert slug_from_filename("019-the-top-htop-command.md") == "top-htop"
    assert slug_from_filename("121-the-wait-commands.md") == "wait"
