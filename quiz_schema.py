
from typing import Literal
from pydantic import BaseModel, Field, model_validator


class MCQOptions(BaseModel):
    A: str = Field(description="First answer option")
    B: str = Field(description="Second answer option")
    C: str = Field(description="Third answer option")
    D: str = Field(description="Fourth answer option")


class MCQQuestion(BaseModel):
    question: str = Field(description="The multiple-choice question")
    options: MCQOptions
    answer: Literal["A", "B", "C", "D"]
    explanation: str = Field(
        description="Brief explanation of the correct answer"
    )


class QuizResponse(BaseModel):
    questions: list[MCQQuestion]


def validate_quiz(data, expected_count):
    """
    Validate generated quiz data before displaying it.
    """

    if isinstance(data, QuizResponse):
        quiz = data
    else:
        quiz = QuizResponse.model_validate(data)

    questions = quiz.questions

    if len(questions) != expected_count:
        raise ValueError(
            f"Expected {expected_count} questions, "
            f"but received {len(questions)}."
        )

    seen_questions = set()

    for index, mcq in enumerate(questions, start=1):

        if not mcq.question.strip():
            raise ValueError(f"Question {index} is empty.")

        if not mcq.explanation.strip():
            raise ValueError(f"Question {index} has no explanation.")

        options = mcq.options.model_dump()

        if any(not option.strip() for option in options.values()):
            raise ValueError(f"Question {index} has an empty option.")

        if mcq.answer not in options:
            raise ValueError(
                f"Question {index} has an invalid answer."
            )

        normalized = mcq.question.strip().lower()

        if normalized in seen_questions:
            raise ValueError(
                f"Duplicate question detected at question {index}."
            )

        seen_questions.add(normalized)

    return quiz
