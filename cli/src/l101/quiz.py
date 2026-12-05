"""Practice questions made from the chapters."""

from __future__ import annotations

import random
import re
from dataclasses import dataclass
from datetime import date
from typing import List, Optional

from l101.book import Chapter, strip_markdown

LETTERS = "ABCD"


@dataclass
class Question:
    text: str
    choices: List[str]
    answer: int
    chapter: Chapter

    @property
    def answer_letter(self) -> str:
        return LETTERS[self.answer]


def hide_names(chapter: Chapter, text: str) -> str:
    """Hide the command names in a summary, so the question does not give away the answer.

    Only names written as code (in backticks) are hidden, so a word like "exit" in
    "exit status" stays readable.
    """
    text = re.sub(r"^The `[^`]+`(?: and `[^`]+`)? commands? ", "This command ", text)
    for name in chapter.names:
        text = text.replace(f"`{name}`", "____")
    return strip_markdown(text)


def which_command(chapter: Chapter, others: List[Chapter], rng: random.Random) -> Question:
    wrong = rng.sample([c.name for c in others if c.name != chapter.name], 3)
    choices = wrong + [chapter.name]
    rng.shuffle(choices)
    return Question(
        f"Which command does this?\n{hide_names(chapter, chapter.summary_markdown)}",
        choices,
        choices.index(chapter.name),
        chapter,
    )


def what_option_does(chapter: Chapter, rng: random.Random) -> Question:
    unique = list({o.description: o for o in chapter.options}.values())
    option, *wrong = rng.sample(unique, 4)
    choices = [o.description for o in wrong] + [option.description]
    rng.shuffle(choices)
    flag = (option.flags or option.long_flags)[0]
    return Question(
        f"What does {flag} do in {chapter.name}?",
        choices,
        choices.index(option.description),
        chapter,
    )


def make_questions(
    chapters: List[Chapter],
    count: int,
    rng: random.Random,
    category: Optional[str] = None,
) -> List[Question]:
    pool = [c for c in chapters if c.summary]
    if category:
        pool = [c for c in pool if category.lower() in c.category.lower()]
    if len(pool) < 4:
        return []

    questions = []
    for chapter in rng.sample(pool, min(count, len(pool))):
        descriptions = {o.description for o in chapter.options}
        if len(descriptions) >= 4 and rng.random() < 0.5:
            questions.append(what_option_does(chapter, rng))
        else:
            others = [c for c in pool if c.category == chapter.category]
            if len(others) < 4:
                others = pool
            questions.append(which_command(chapter, others, rng))
    return questions


def command_of_the_day(chapters: List[Chapter], day: date) -> Chapter:
    """The same command for everyone on a given day."""
    return sorted(chapters, key=lambda c: c.slug)[day.toordinal() % len(chapters)]
