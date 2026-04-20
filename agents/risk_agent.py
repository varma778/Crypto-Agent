class RiskAgent:
    def __init__(self):
        pass

    def kelly_formula(self, win_prob, reward_ratio=1.0):
        """
        Kelly formula:
        K = p - (1 - p) / r
        """
        return win_prob - ((1 - win_prob) / reward_ratio)

    def calculate_risk(self, prediction):
        score = prediction.get("score", 0.5)

        # convert score → probability
        win_prob = float(score)

        kelly = self.kelly_formula(win_prob)

        # clamp between 0 and 1
        kelly = max(0, min(kelly, 1))

        return {
            "win_probability": win_prob,
            "kelly_position_size": round(kelly, 3),
        }
