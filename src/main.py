from puzzle_generator import PuzzleGenerator
from tracker import PerformanceTracker
from adaptive_engine import AdaptiveEngine

def main():
    print("🎯 Math Adventures — Adaptive Learning Prototype")

    name = input("Enter your name: ")
    difficulty = input("Choose difficulty (Easy / Medium / Hard): ").capitalize()

    generator = PuzzleGenerator()
    tracker = PerformanceTracker()
    engine = AdaptiveEngine()

    rounds = 5

    for i in range(rounds):
        print(f"\nRound {i+1} | Difficulty: {difficulty}")

        question, answer = generator.generate(difficulty)

        tracker.start_timer()
        user_answer = input(f"Solve: {question} = ")

        correct = False
        try:
            correct = int(user_answer) == answer
        except:
            pass

        tracker.log(correct)

        print("✅ Correct!" if correct else f"❌ Incorrect (Answer: {answer})")

        stats = tracker.summary()
        difficulty = engine.next_level(
            difficulty,
            stats["accuracy"],
            stats["avg_time"]
        )

    print("\n📊 Session Summary")
    stats = tracker.summary()
    print(f"Total Questions: {stats['total']}")
    print(f"Accuracy: {stats['accuracy']}%")
    print(f"Average Time: {stats['avg_time']} sec")
    print(f"Recommended Next Level: {difficulty}")

if __name__ == "__main__":
    main()
