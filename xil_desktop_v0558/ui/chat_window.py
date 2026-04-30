"""希路聊天窗口 - 全中文界面"""
import tkinter as tk
import threading
import os

class ChatWindow:
    def __init__(self, ast):
        self.ast = ast
        self.root = None
        self.r = False

    def run(self):
        self.r = True
        self.root = tk.Tk()
        self.root.title("希路 XIL v0.55.9")
        self.root.geometry("450x650+100+60")
        self.root.configure(bg="#0a0a1a")

        # 标题栏
        bar = tk.Frame(self.root, bg="#1a1a3e", height=36)
        bar.pack(fill=tk.X)
        bar.pack_propagate(False)
        tk.Label(bar, text="X I L", font=("Arial", 18, "bold"), bg="#1a1a3e", fg="#00d4aa").pack(side=tk.LEFT, padx=12)

        # 快捷按钮栏
        btns = tk.Frame(self.root, bg="#0a0a1a", height=32)
        btns.pack(fill=tk.X, padx=6, pady=2)
        btns.pack_propagate(False)
        s = {"bg": "#16213e", "fg": "#e0e0e0", "font": ("微软雅黑", 8), "relief": "flat", "padx": 6, "pady": 2}

        # 中文按钮
        btn_list = [
            ("插件市场", "插件市场"),
            ("截图", "截图"),
            ("语音", "语音"),
            ("锁屏", "锁屏"),
            ("回家", "home"),
            ("拍照", "拍照"),
            ("识别", "ocr"),
        ]
        for t, c in btn_list:
            tk.Button(btns, text=t, command=lambda x=c: self._快捷命令(x), **s).pack(side=tk.LEFT, padx=2)

        # 消息显示区域
        self.msg = tk.Text(self.root, height=20, bg="#0a0a1a", fg="#e0e0e0",
                          font=("微软雅黑", 10), wrap=tk.WORD, state=tk.DISABLED,
                          insertbackground="#00d4aa")
        self.msg.pack(fill=tk.BOTH, expand=True, padx=8, pady=4)

        # 底部输入区
        inp = tk.Frame(self.root, bg="#0a0a1a")
        inp.pack(fill=tk.X, padx=8, pady=6)
        self.ent = tk.Entry(inp, bg="#16213e", fg="#e0e0e0",
                           font=("微软雅黑", 11), insertbackground="#00d4aa")
        self.ent.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.ent.bind("<Return>", self._发送)
        tk.Button(inp, text="发送", command=self._发送, bg="#00d4aa", fg="#000",
                 font=("微软雅黑", 10), padx=12).pack(side=tk.RIGHT, padx=4)

        # 文件拖放
        self._拖放()
        self._显示("希路 v0.55.9 已就绪\n输入'帮助'查看命令\n", "system")
        self.ent.focus_set()
        self.root.mainloop()
        self.r = False

    def _拖放(self):
        try:
            from tkinterdnd2 import DND_FILES
            self.root.drop_target_register(DND_FILES)
            self.root.dnd_bind('<<Drop>>', self._放下)
        except:
            try:
                import ctypes
                ctypes.windll.shell32.DragAcceptFiles(self.root.winfo_id(), True)
                self.root.bind("<Drop>", self._放下)
            except:
                pass

    def _放下(self, ev):
        p = ev.data if hasattr(ev, 'data') else ev
        p = p.strip('{}').strip()
        if os.path.exists(p):
            self._显示(f"拖入文件: {os.path.basename(p)}\n", "user")
            r = self.ast.process_input("", file_path=p)
            self._显示(f"{r}\n", "bot")

    def _发送(self, ev=None):
        t = self.ent.get().strip()
        if t:
            self.ent.delete(0, tk.END)
            self._显示(f"你: {t}\n", "user")
            r = self.ast.process_input(t)
            self._显示(f"希路: {r}\n", "bot")

    def _快捷命令(self, c):
        self._显示(f"执行: {c}\n", "user")
        r = self.ast.process_input(c)
        self._显示(f"希路: {r}\n", "bot")

    def _显示(self, m, tag):
        self.msg.configure(state=tk.NORMAL)
        self.msg.insert(tk.END, m, tag)
        self.msg.see(tk.END)
        self.msg.configure(state=tk.DISABLED)