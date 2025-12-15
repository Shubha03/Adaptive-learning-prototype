import random

class PuzzleGenerator:
    """
    Generates math puzzles based on difficulty level.
    Difficulty controls number range and operation.
    """

    def generate(self, difficulty):
        if difficulty == "Easy":
            return self._easy()
        elif difficulty == "Medium":
            return self._medium()
        else:
            return self._hard()

    def _easy(self):
        a, b = random.randint(1, 10), random.randint(1, 10)
        question = f"{a} + {b}"
        answer = a + b
        return question, answer

    def _medium(self):
        a, b = random.randint(5, 20), random.randint(5, 20)
        question = f"{a} - {b}"
        answer = a - b
        return question, answer

    def _hard(self):
        a, b = random.randint(2, 12), random.randint(2, 12)
        question = f"{a} × {b}"
        answer = a * b
        return question, answer
