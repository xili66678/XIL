# -*- coding: utf-8 -*-\n"""桌面控制"""
import platform
import subprocess

class DesktopController:
    def __init__(self):
        self.s = platform.system()
        self.a = {"notepad": "notepad.exe", "calc": "calc.exe", "browser": "start msedge.exe", "cmd": "cmd.exe"} if self.s == "Windows" else {"browser": "firefox"}

    def open(self, n):
        for k, c in self.a.items():
            if n in k or k in n:
                subprocess.Popen(c, shell=True)
                return f"Opened {k}"
        return f"Not found: {n}"

    def close(self, n):
        try:
            import psutil
            for p in psutil.process_iter(['name']):
                if n.lower() in p.info['name'].lower():
                    p.terminate()
                    return f"Closed {n}"
            return f"Not running: {n}"
        except:
            return "Need psutil"

    def switch(self):
        try:
            import pyautogui
            pyautogui.hotkey('alt', 'tab')
            return "Switched"
        except:
            return "Need pyautogui"

    def minimize(self):
        try:
            import pyautogui
            if self.s == "Windows":
                pyautogui.hotkey('win', 'd')
            return "Minimized"
        except:
            return "Need pyautogui"

    def lock(self):
        if self.s == "Windows":
            subprocess.Popen("rundll32.exe user32.dll,LockWorkStation", shell=True)
        return "Locked"

    def type_text(self, text):
        try:
            import pyautogui
            pyautogui.write(text, interval=0.05)
            return "Typed"
        except:
            return "Need pyautogui"

    def press(self, key):
        try:
            import pyautogui
            pyautogui.press(key)
            return f"Pressed {key}"
        except:
            return "Need pyautogui"
