# -*- coding: utf-8 -*-\n"""热更?""
import importlib.util
import threading
import time
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

class HotReloader:
    def __init__(self, ast, plugins_dir):
        self.ast = ast
        self.dir = Path(plugins_dir)
        self.on = False

    def start(self):
        self.on = True
        threading.Thread(target=self._loop, daemon=True).start()

    def _loop(self):
        last = {}
        while self.on:
            for f in self.dir.glob("*.py"):
                mtime = f.stat().st_mtime
                if f.name in last and mtime != last[f.name]:
                    logger.info(f"Reload: {f.name}")
                    try:
                        spec = importlib.util.spec_from_file_location(f.stem, f)
                        if spec:
                            mod = importlib.util.module_from_spec(spec)
                            spec.loader.exec_module(mod)
                            if hasattr(mod, "register"):
                                mod.register(self.ast)
                    except:
                        pass
                last[f.name] = mtime
            time.sleep(3)

    def stop(self):
        self.on = False
