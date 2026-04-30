# -*- coding: utf-8 -*-\n"""人格"""
import random

class Personality:
    def __init__(self):
        self.current = "default"

    def set(self, n):
        if n in ["default", "cute", "serious"]:
            self.current = n
            return True
        return False

    def greet(self):
        g = {"default": ["Hello!", "Hi!"], "cute": ["Hey!", "Nya~"], "serious": ["Ready.", "Standing by."]}
        return random.choice(g[self.current])

    def bye(self):
        b = {"default": ["Bye!"], "cute": ["Bye bye!"], "serious": ["Done."]}
        return random.choice(b[self.current])
