class AdaptiveEngine:
    """
    Rule-based adaptive engine.
    Adjusts difficulty based on recent performance.
    """

    levels = ["Easy", "Medium", "Hard"]

    def next_level(self, current, recent_accuracy, avg_time):
        idx = self.levels.index(current)

        # Increase difficulty
        if recent_accuracy >= 80 and avg_time < 5 and idx < 2:
            return self.levels[idx + 1]

        # Decrease difficulty
        if recent_accuracy < 50 and idx > 0:
            return self.levels[idx - 1]

        return current
