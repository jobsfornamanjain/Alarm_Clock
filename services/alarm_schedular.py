class AlarmSchedular(threading.Thread):
    def __init__(self, manager):
        super().__init__(daemon = True)
        self.manager = manager
        self.running = True
    def run (self):
        while self.running:
            self.manager.check_due_alarms()
            time.sleep(1)
    def stop(self):
        self.running = False

    