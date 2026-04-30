# -*- coding: utf-8 -*-\n"""情感引擎"""
from datetime import datetime

class EmotionEngine:
    def __init__(self):
        self.mood = 0.5

    def update(self, event=None):
        h = datetime.now().hour
        if 6 <= h < 12:
            self.mood = 0.7
        elif 12 <= h < 18:
            self.mood = 0.6
        elif 18 <= h < 22:
            self.mood = 0.5
        else:
            self.mood = 0.3
        if event == "task_done":
            self.mood = min(1.0, self.mood + 0.1)

    def get(self):
        if self.mood < 0.3:
            return "calm"
        elif self.mood < 0.5:
            return "normal"
        elif self.mood < 0.7:
            return "happy"
        else:
            return "excited"
