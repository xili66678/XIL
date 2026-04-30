# -*- coding: utf-8 -*-\n"""安全"""
import re

class SafetyLayer:
    D = [(r"delete\s*(all)?\s*(file|doc)", "file_delete"), (r"format", "disk"), (r"shutdown|restart", "power")]

    def check(self, cmd):
        for p, d in self.D:
            if re.search(p, cmd):
                return True, d
        return False, None
