import random

def generate_mcq(question, options, correct_answer):
    """
    Generates a multiple choice question.

    Args:
        question (str): The question text.
        options (list): List of possible answers.
        correct_answer (str): The correct answer.
    """
    print(question)
    # Shuffle options for randomness
    shuffled_options = options[:]
    random.shuffle(shuffled_options)
    correct_index = shuffled_options.index(correct_answer) + 1

    for i, opt in enumerate(shuffled_options, 1):
        print(f"{i}. {opt}")

    print(f"\nCorrect answer: {correct_index}. {correct_answer}")

# Example usage
if __name__ == "__main__":
    generate_mcq(
        "What is the capital of France?",
        ["Paris", "London", "Berlin", "Madrid"],
        "Paris"
    )