# -*- coding: utf-8 -*-\n"""智能家居MQTT"""
class SmartHome:
    def __init__(self):
        self.ok = False
        try:
            import paho.mqtt.client as mqtt
            self.c = mqtt.Client()
            self.c.connect("localhost", 1883, 60)
            self.ok = True
        except:
            pass

    def control(self, device, action):
        if self.ok:
            self.c.publish(f"home/{device}", action)
            return f"Sent: {device}={action}"
        return "MQTT not available"
