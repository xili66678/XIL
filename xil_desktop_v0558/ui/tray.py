# -*- coding: utf-8 -*-\n"""系统托盘"""
import threading
import logging
logger = logging.getLogger(__name__)

class SystemTray:
    def __init__(self, ast):
        self.ast = ast
        self.icon = None
        self.ok = False

    def start(self):
        try:
            import pystray
            from PIL import Image, ImageDraw
            img = Image.new('RGBA', (64, 64), (0, 0, 0, 0))
            d = ImageDraw.Draw(img)
            d.ellipse((8, 8, 56, 56), fill='#00d4aa', outline='white', width=3)
            d.text((18, 22), "XIL", fill='black')
            menu = pystray.Menu(
                pystray.MenuItem("Show", self.ast.chat_window.run if hasattr(self.ast, 'chat_window') else None),
                pystray.MenuItem("Exit", self._exit)
            )
            self.icon = pystray.Icon("xil", img, "XIL", menu)
            self.ok = True
            threading.Thread(target=self.icon.run, daemon=True).start()
        except:
            pass

    def _exit(self):
        self.ast.running = False
        if self.icon:
            self.icon.stop()

    def stop(self):
        if self.icon:
            self.icon.stop()
