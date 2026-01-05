class AdaptiveRisk:
    def __init__(self, base_risk=2.0):
        self.base_risk = base_risk  # Процент риска от депозита
        self.loss_streak = 0

    def get_current_risk(self):
        # Если рынок плохой и есть убытки, снижаем риск в 2 раза
        if self.loss_streak >= 3:
            return self.base_risk / 2
        return self.base_risk

    def update_status(self, last_trade_won):
        if last_trade_won:
            self.loss_streak = 0
        else:
            self.loss_streak += 1