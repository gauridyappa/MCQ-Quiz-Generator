
from quiz_generator import generate_mcqs


sample_material = """
Machine Learning is a subset of Artificial Intelligence.

Supervised Learning uses labelled data to train models.
Examples include Linear Regression and Decision Trees.

Unsupervised Learning identifies hidden patterns in
unlabelled data. K-Means is a common example.

Reinforcement Learning involves an agent learning
through rewards and penalties.
"""


if __name__ == "__main__":

    print("\nGenerating MCQs using Gemini AI...\n")

    try:
        quiz = generate_mcqs(
            study_material=sample_material,
            number_of_questions=3,
            difficulty="Medium"
        )

        for index, mcq in enumerate(quiz["questions"], start=1):

            print(f"\nQuestion {index}: {mcq['question']}")

            for label, option in mcq["options"].items():
                print(f"{label}. {option}")

            print(f"Correct Answer: {mcq['answer']}")
            print(f"Explanation: {mcq['explanation']}")
            print("-" * 60)

        print("\nSUCCESS: Gemini generated the quiz!")

    except Exception as error:
        print(f"\nERROR: {error}")
