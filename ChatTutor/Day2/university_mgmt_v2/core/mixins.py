# Mixins are small reusable classes that add specific behaviors 
# (not identities)

from datetime import datetime

class LoggableMixin:
    def log(self, message):
        print(f"[{datetime.now()}][{self.__class__.__name__}] {message}")

class ExportableMixin:
    def export_data(self):
        """Return a serializable dictionary of public attributes."""
        return {k: v for k, v in self.__dict__.items() if not k.startswith("_")}

class NotifiableMixin:
    def notify(self, message):
        print(f"🔔 {self.__class__.__name__}: {message}")


