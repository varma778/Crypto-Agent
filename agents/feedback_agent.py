import random


class FeedbackAgent:
    def __init__(self):
        pass

    def evaluate(self, prediction, risk_result):
        direction = prediction.get("direction")
        score = prediction.get("score")

        kelly = risk_result.get("kelly_position_size", 0)

        # simulate "mock outcome" (for demo)
        actual = random.choice(["UP", "DOWN"])

        correct = (direction == actual)

        if correct:
            feedback = "MODEL CORRECT - increase confidence"
            adjustment = +0.05
        else:
            feedback = "MODEL WRONG - reduce confidence"
            adjustment = -0.05

        return {
            "prediction": direction,
            "actual": actual,
            "correct": correct,
            "feedback": feedback,
            "confidence_adjustment": adjustment,
            "kelly_used": kelly,
        }
