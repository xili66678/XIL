# -*- coding: utf-8 -*-\n"""定时任务"""
import json
import threading
import time
from datetime import datetime
from config import DATA_DIR

class Scheduler:
    def __init__(self):
        self.f = DATA_DIR / "schedules.json"
        try:
            self.tasks = json.load(open(self.f))
        except:
            self.tasks = []
        self.cb = None
        self.on = False

    def set_callback(self, cb):
        self.cb = cb

    def add(self, t, cmd, r="once"):
        self.tasks.append({"time": t, "cmd": cmd, "repeat": r, "enabled": True})
        self._save()
        return len(self.tasks) - 1

    def remove(self, i):
        if 0 <= i < len(self.tasks):
            self.tasks.pop(i)
            self._save()
            return True
        return False

    def list_all(self):
        return self.tasks

    def _save(self):
        json.dump(self.tasks, open(self.f, 'w'))

    def start(self):
        self.on = True
        threading.Thread(target=self._loop, daemon=True).start()

    def _loop(self):
        last = ""
        while self.on:
            now = datetime.now().strftime("%H:%M")
            if now != last:
                last = now
                for t in self.tasks:
                    if t.get("enabled") and t["time"] == now and self.cb:
                        threading.Thread(target=self.cb, args=(t["cmd"],)).start()
            time.sleep(30)

    def stop(self):
        self.on = False
