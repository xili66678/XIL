# -*- coding: utf-8 -*-\n"""插件市场"""
import os

class PluginMarket:
    def __init__(self, d):
        self.dir = d

    def list(self):
        items = {"weather": "Weather", "health": "Heart rate", "code": "Git helper", "memo": "Voice memo"}
        lines = ["Market:"]
        for n, desc in items.items():
            ok = "Y" if os.path.exists(os.path.join(self.dir, f"{n}.py")) else "N"
            lines.append(f"  [{ok}] {n} - {desc}")
        return "\n".join(lines)

    def install(self, name):
        codes = {
            "weather": 'import random\ndef register(a):\n a.register_command("w",lambda:f"{random.choice([\"Sunny\",\"Rain\"])} {random.randint(15,35)}C")\nprint("Weather OK")',
            "health": 'import random\ndef register(a):\n a.register_command("hr",lambda:f"Heart: {random.randint(65,95)} bpm")\nprint("Health OK")',
            "code": 'import subprocess\ndef register(a):\n def gs():\n  try: r=subprocess.run(["git","status","--short"],capture_output=True,text=True); return r.stdout or "Clean"\n  except: return "Not git"\n a.register_command("git",gs)\nprint("Code OK")',
            "memo": 'import json,os\nfrom datetime import datetime\ndef register(a):\n f=os.path.expanduser("~/.xil/memos.json"); ms=[]\n try: ms=json.load(open(f))\n except: pass\n def add(c=""):\n  if c: ms.append({"t":datetime.now().isoformat(),"c":c}); json.dump(ms,open(f,"w")); return f"Saved: {c[:30]}"\n  return "Cancel"\n def lst(): return "\n".join(f"[{m[\"t\"][:16]}] {m[\"c\"][:50]}" for m in ms[-10:]) if ms else "Empty"\n a.register_command("memo",add); a.register_command("memos",lst)\nprint("Memo OK")',
        }
        if name not in codes:
            return f"Not found: {name}"
        p = os.path.join(self.dir, f"{name}.py")
        os.makedirs(self.dir, exist_ok=True)
        with open(p, 'w') as f:
            f.write(codes[name])
        return f"Installed: {name}"
