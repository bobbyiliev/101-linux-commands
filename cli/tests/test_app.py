from typer.testing import CliRunner

from l101.app import app

runner = CliRunner()


def run(*args):
    return runner.invoke(app, list(args))


def test_help_lists_the_commands():
    result = run("--help")

    assert result.exit_code == 0
    for command in ("show", "list", "search"):
        assert command in result.output


def test_a_command_name_shows_its_chapter():
    result = run("ls", "--no-pager")

    assert result.exit_code == 0
    assert "lists the files and folders" in result.output
    assert "Common options" in result.output


def test_show_only_the_examples():
    result = run("show", "ls", "--examples", "--no-pager")

    assert result.exit_code == 0
    assert "Show hidden files" in result.output
    assert "Common options" not in result.output


def test_raw_prints_markdown():
    result = run("show", "tac", "--raw")

    assert result.exit_code == 0
    assert result.output.startswith("# The `cat` and `tac` commands")


def test_unknown_command_suggests_close_names():
    result = run("lss")

    assert result.exit_code == 1
    assert "no chapter about lss" in result.output
    assert "ls" in result.output


def test_list_groups_commands_by_topic():
    result = run("list")

    assert result.exit_code == 0
    assert "Archives and compression" in result.output
    assert "packs many files into one archive" in result.output


def test_list_names_only():
    result = run("list", "--names")

    assert result.output.split() == ["cat", "ls", "tar", "ping"]


def test_list_unknown_topic():
    result = run("list", "--category", "cooking")

    assert result.exit_code == 1
    assert "Networking" in result.output


def test_search():
    result = run("search", "archive")

    assert result.exit_code == 0
    assert "tar" in result.output


def test_search_without_results():
    result = run("search", "spaceship")

    assert result.exit_code == 1
    assert "Nothing in the book matches spaceship" in result.output


def test_version():
    result = run("--version")

    assert result.exit_code == 0
    assert result.output.startswith("l101 ")


def test_explain_a_command_line():
    result = run("explain", "tar -xzvf backup.tar.gz")

    assert result.exit_code == 0
    assert "Extracts files from an archive" in result.output
    assert "value: backup.tar.gz" in result.output
    assert "l101 tar" in result.output


def test_explain_without_quotes():
    result = run("explain", "ls", "-la")

    assert result.exit_code == 0
    assert "Shows hidden files" in result.output


def test_quiz_counts_the_score():
    result = runner.invoke(app, ["quiz", "-n", "2", "--seed", "1"], input="A\nA\n")

    assert result.exit_code == 0
    assert "Question 1 of 2" in result.output
    assert "You got" in result.output


def test_quiz_with_an_unknown_topic():
    result = run("quiz", "--category", "cooking")

    assert result.exit_code == 1
    assert "Not enough commands" in result.output


def test_today_shows_a_command_with_examples():
    result = run("today")

    assert result.exit_code == 0
    assert "Read the chapter: l101" in result.output
