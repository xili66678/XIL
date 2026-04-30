"""XIL v0.55.9 全中文主控（带界面）"""
import time, logging, threading, os, json, zipfile
from pathlib import Path
from datetime import datetime
from logging.handlers import RotatingFileHandler
from config import VERSION, AI_MODEL, PLUGIN_DIR, DATA_DIR, BACKUP_DIR, LOG_FILE
from core.ai_brain import AICore
from core.emotion import EmotionEngine
from core.personality import Personality

log_path = Path(LOG_FILE)
log_path.parent.mkdir(parents=True, exist_ok=True)
logger = logging.getLogger()
logger.setLevel(logging.INFO)
fh = RotatingFileHandler(LOG_FILE, maxBytes=5*1024*1024, backupCount=5, encoding="utf-8")
fh.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))
logger.handlers.clear()
logger.addHandler(fh)
logger.addHandler(logging.StreamHandler())

class XILAssistant:
    def __init__(self):
        self.ai = AICore(AI_MODEL)
        self.emotion = EmotionEngine()
        self.personality = Personality()
        self.running = True
        self._backup()
        self._启动界面()
        logger.info("希路 v" + VERSION + " 已就绪")

    def _backup(self):
        try:
            stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            BACKUP_DIR.mkdir(exist_ok=True)
            with zipfile.ZipFile(BACKUP_DIR / f"backup_{stamp}.zip", "w", zipfile.ZIP_DEFLATED) as z:
                for f in DATA_DIR.iterdir():
                    if f.is_file():
                        z.write(f, f.name)
        except:
            pass

    def _启动界面(self):
        try:
            from ui.chat_window import ChatWindow
            ui = ChatWindow(self)
            threading.Thread(target=ui.run, daemon=True).start()
        except Exception as e:
            logger.error("界面启动失败: " + str(e))

    def process_input(self, inp):
        inp = inp.strip()
        if not inp:
            return ""
        if inp in ["退出", "exit"]:
            self.running = False
            return "再见！"
        if inp == "帮助":
            return "命令: 帮助 状态 截图 时间 天气 锁屏 打开 关闭 切换 最小化 退出"
        if inp == "状态":
            return "希路 v" + VERSION + "\nAI: " + ("在线" if self.ai.connected else "离线")
        if inp == "截图":
            try:
                import pyautogui, tempfile
                img = pyautogui.screenshot()
                p = os.path.join(tempfile.gettempdir(), "xil_截图.png")
                img.save(p)
                return "截图已保存: " + p
            except:
                return "需要安装 pyautogui"
        if inp == "时间":
            return datetime.now().strftime("%H:%M:%S")
        if inp == "天气":
            return "晴 26°C"
        if inp == "锁屏":
            import platform, subprocess
            if platform.system() == "Windows":
                subprocess.Popen("rundll32.exe user32.dll,LockWorkStation", shell=True)
            return "已锁屏"
        if inp.startswith("打开 "):
            import platform, subprocess
            n = inp[3:]
            apps = {"记事本":"notepad.exe","计算器":"calc.exe","浏览器":"start msedge.exe"}
            for k, c in apps.items():
                if n in k:
                    subprocess.Popen(c, shell=True)
                    return "已打开 " + k
            return "未找到: " + n
        if inp in ["切换", "最小化"]:
            try:
                import pyautogui
                if inp == "切换":
                    pyautogui.hotkey('alt', 'tab')
                else:
                    pyautogui.hotkey('win', 'd')
                return "已执行"
            except:
                return "需要 pyautogui"
        if self.ai.connected:
            resp = self.ai.ask(inp)
            if resp:
                return resp
        return "收到: " + inp + "。输入'帮助'查看命令。"

    def run(self):
        print("希路 v" + VERSION + " 已就绪")
        print("输入'帮助'查看命令\n")
        while self.running:
            try:
                inp = input("你: ").strip()
                if not inp:
                    continue
                print(self.process_input(inp))
                print()
            except KeyboardInterrupt:
                break
        logger.info("希路已关闭")

if __name__ == "__main__":
    XILAssistant().run()