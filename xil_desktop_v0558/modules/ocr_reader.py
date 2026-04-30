# -*- coding: utf-8 -*-\n"""OCR"""
class OCRReader:
    def read_screen(self):
        try:
            import pyautogui
            import pytesseract
            img = pyautogui.screenshot()
            return pytesseract.image_to_string(img, lang='chi_sim+eng').strip()[:500]
        except:
            return "OCR not available"
