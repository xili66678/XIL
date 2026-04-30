# -*- coding: utf-8 -*-\n"""机器?""
import socket
import json

class RobotCommander:
    def __init__(self):
        self.s = None
        self.c = False
        self.ip = None

    def connect(self, ip):
        try:
            self.s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            self.ip = ip
            self.c = True
            return "Connected"
        except:
            return "Failed"

    def send(self, cmd):
        if not self.c:
            return "Not connected"
        self.s.sendto(json.dumps({"cmd": cmd}).encode(), (self.ip, 8888))
        return f"Sent: {cmd}"

    def close(self):
        if self.s:
            self.s.close()
