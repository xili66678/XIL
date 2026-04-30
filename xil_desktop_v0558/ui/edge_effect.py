# -*- coding: utf-8 -*-\n"""呼吸光效"""
import tkinter as tk
import threading

class EdgeEffect:
    def __init__(self):
        self.r = None
        self.on = False

    def start(self):
        if self.on:
            return
        threading.Thread(target=self._run, daemon=True).start()

    def _run(self):
        self.r = tk.Tk()
        self.r.overrideredirect(True)
        self.r.attributes('-topmost', True)
        self.r.configure(bg='black')
        self.r.wm_attributes('-transparentcolor', 'black')
        sw = self.r.winfo_screenwidth()
        sh = self.r.winfo_screenheight()
        bw = 4
        for x, y, w, h in [(0, 0, sw, bw), (0, sh-bw, sw, bw), (0, 0, bw, sh), (sw-bw, 0, bw, sh)]:
            tk.Frame(self.r, bg='#00d4aa', width=w, height=h).place(x=x, y=y)
        self.r.geometry(f"{sw}x{sh}+0+0")
        self.on = True
        self._breathe(0.1, 0.01)
        self.r.mainloop()

    def _breathe(self, a, s):
        if not self.on or not self.r:
            return
        a += s
        if a >= 0.6 or a <= 0.1:
            s = -s
        try:
            self.r.attributes('-alpha', a)
            self.r.after(50, self._breathe, a, s)
        except:
            pass

    def stop(self):
        self.on = False
