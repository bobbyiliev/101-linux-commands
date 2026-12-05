import random
from datetime import date

from l101.book import find_chapter, load_book
from l101.quiz import command_of_the_day, hide_names, make_questions, what_option_does


def test_questions_have_one_right_answer():
    questions = make_questions(load_book(), 4, random.Random(1))

    assert len(questions) == 4
    for question in questions:
        assert len(question.choices) == 4
        assert len(set(question.choices)) == 4
        assert 0 <= question.answer < 4


def test_option_questions_use_the_options_table():
    tar = find_chapter("tar")

    for seed in range(5):
        question = what_option_does(tar, random.Random(seed))
        assert question.text.endswith("do in tar?")
        assert question.choices[question.answer] in {o.description for o in tar.options}


def test_summary_questions_hide_the_command_name():
    tar = find_chapter("tar")

    assert hide_names(tar, tar.summary_markdown) == (
        "This command packs many files into one archive file and unpacks them again."
    )


def test_needs_at_least_four_commands():
    assert make_questions(load_book()[:3], 5, random.Random(1)) == []


def test_command_of_the_day_changes_daily_and_is_stable():
    chapters = load_book()

    assert command_of_the_day(chapters, date(2026, 1, 1)) == command_of_the_day(
        chapters, date(2026, 1, 1)
    )
    days = {command_of_the_day(chapters, date(2026, 1, d)).slug for d in range(1, 5)}
    assert len(days) == 4
