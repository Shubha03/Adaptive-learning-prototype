import time

class PerformanceTracker:
    """
    Tracks correctness and response time for each attempt.
    """

    def __init__(self):
        self.records = []

    def start_timer(self):
        self.start_time = time.time()

    def log(self, correct):
        end_time = time.time()
        self.records.append({
            "correct": correct,
            "time": round(end_time - self.start_time, 2)
        })

    def summary(self):
        total = len(self.records)
        correct = sum(r["correct"] for r in self.records)
        avg_time = sum(r["time"] for r in self.records) / total if total else 0

        return {
            "total": total,
            "accuracy": round(correct / total * 100, 2),
            "avg_time": round(avg_time, 2)
        }
