# -*- coding: utf-8 -*-\n"""屏幕标注"""
import tkinter as tk
import time
import threading
import os

class ScreenMarker:
    def mark(self, x, y, w, h, label="", color="#ff4757", d=3):
        threading.Thread(target=self._show, args=(x, y, w, h, label, color, d), daemon=True).start()

    def _show(self, x, y, w, h, label, color, d):
        try:
            r = tk.Tk()
            r.overrideredirect(True)
            r.attributes("-topmost", True)
            r.geometry(f"{w}x{h}+{x}+{y}")
            r.configure(bg=color)
            r.attributes("-alpha", 0.35)
            if label:
                tk.Label(r, text=label, fg="white", bg=color, font=("Arial", 10, "bold")).pack(anchor="nw", padx=4, pady=2)
            r.update()
            time.sleep(d)
            r.destroy()
        except:
            pass

    def screenshot(self):
        try:
            import pyautogui
            import tempfile
            img = pyautogui.screenshot()
            p = os.path.join(tempfile.gettempdir(), "xil_ss.png")
            img.save(p)
            return f"Screenshot: {p}"
        except:
            return "Need pyautogui"
