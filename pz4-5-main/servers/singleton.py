class AuditLogger:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.events = []
        return cls._instance

    def log(self, event):
        self.events.append(event)

    def get_all(self):
        return self.events