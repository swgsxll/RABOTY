from datetime import datetime

class AuditEvent:
    def __init__(self, user, table):
        self.user = user
        self.table = table
        self.time = datetime.now().strftime("%H:%M:%S")

    def get_info(self):
        raise NotImplementedError()

class SelectEvent(AuditEvent):
    def get_info(self):
        return f"[{self.time}] SELECT by {self.user} from {self.table}"

class InsertEvent(AuditEvent):
    def get_info(self):
        return f"[{self.time}] INSERT by {self.user} into {self.table}"

class UpdateEvent(AuditEvent):
    def get_info(self):
        return f"[{self.time}] UPDATE by {self.user} in {self.table}"

class DeleteEvent(AuditEvent):
    def get_info(self):
        return f"[{self.time}] DELETE by {self.user} from {self.table}"

class AuditEventFactory:
    _registry = {
        "select": SelectEvent,
        "insert": InsertEvent,
        "update": UpdateEvent,
        "delete": DeleteEvent,
    }

    @classmethod
    def create(cls, event_type, user, table):
        if event_type not in cls._registry:
            raise ValueError(f"Неизвестный тип: {event_type}")
        return cls._registry[event_type](user, table)