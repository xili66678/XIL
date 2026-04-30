# -*- coding: utf-8 -*-\n"""AI大脑"""
import logging
from collections import deque
try:
    import ollama
    OLLAMA_OK = True
except:
    OLLAMA_OK = False
logger = logging.getLogger(__name__)

class AICore:
    def __init__(self, model="deepseek-r1:7b"):
        self.model = model
        self.connected = False
        self.history = deque(maxlen=30)
        if OLLAMA_OK:
            try:
                ollama.chat(model=self.model, messages=[{"role":"user","content":"hi"}])
                self.connected = True
            except:
                pass

    def ask(self, prompt, system=None):
        if not self.connected:
            return None
        msgs = []
        if system:
            msgs.append({"role":"system","content":system})
        msgs.extend(list(self.history)[-10:])
        msgs.append({"role":"user","content":prompt})
        try:
            resp = ollama.chat(model=self.model, messages=msgs, options={"temperature":0.7})
            c = resp["message"]["content"]
            self.history.append({"role":"user","content":prompt})
            self.history.append({"role":"assistant","content":c})
            return c
        except:
            return None
