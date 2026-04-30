# -*- coding: utf-8 -*-\n"""语音输入"""
import threading
import time

class VoiceInput:
    def __init__(self, ast):
        self.ast = ast
        self.on = False
        self.ok = False
        try:
            import speech_recognition as sr
            self.sr = sr
            self.rec = sr.Recognizer()
            self.ok = True
        except:
            pass

    def listen(self):
        if not self.ok:
            return None
        try:
            with self.sr.Microphone() as s:
                audio = self.rec.listen(s, timeout=5)
            return self.rec.recognize_google(audio, language='zh-CN')
        except:
            return None

    def start(self):
        if not self.ok:
            return
        self.on = True
        threading.Thread(target=self._loop, daemon=True).start()

    def _loop(self):
        while self.on:
            t = self.listen()
            if t:
                resp = self.ast.process_input(t)
                print(f"\nVoice: {t}\n> {resp}\nYou: ", end="")
            time.sleep(1)

    def stop(self):
        self.on = False
