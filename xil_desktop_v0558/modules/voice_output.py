# -*- coding: utf-8 -*-\n"""TTS"""
import threading

class VoiceOutput:
    def __init__(self):
        self.ok = False
        try:
            import pyttsx3
            self.e = pyttsx3.init()
            self.ok = True
        except:
            pass

    def speak(self, text):
        if self.ok:
            threading.Thread(target=lambda: (self.e.say(text), self.e.runAndWait()), daemon=True).start()
