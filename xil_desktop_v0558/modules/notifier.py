# -*- coding: utf-8 -*-\n"""通知"""
import platform

class SystemNotifier:
    def __init__(self):
        self.s = platform.system()
        self.ok = False
        if self.s == "Windows":
            try:
                from win10toast import ToastNotifier
                self.t = ToastNotifier()
                self.ok = True
            except:
                pass

    def notify(self, title, msg):
        if self.ok:
            self.t.show_toast(title, msg, duration=3)
