# -*- coding: utf-8 -*-\n"""XIL v0.55.8 配置"""
from pathlib import Path
VERSION = "0.55.8"
AI_MODEL = "deepseek-r1:7b"
DATA_DIR = Path.home() / ".xil"
DATA_DIR.mkdir(exist_ok=True)
PLUGIN_DIR = DATA_DIR / "plugins"
PLUGIN_DIR.mkdir(exist_ok=True)
LOG_FILE = str(DATA_DIR / "xil.log")
BACKUP_DIR = DATA_DIR / "backups"
BACKUP_DIR.mkdir(exist_ok=True)
