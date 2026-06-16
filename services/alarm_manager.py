class AlarmManager:
    def __init__(self):
        self.alarm = StorageService.load()
        self.next_id = (max((a.id for a in self.alarms),
        default = 0)+1)

    def add_alarm(self, time_str, label=""):
        try:
            hour, minute = map(int,time_str.split(":"))
            now = datatime.now()
            alarm_time = now.replace(
                hour = hour,
                minute = mintue,
                second = 0,
                micorsecond = 0,
            )
            if alarm_time <= now: alarm_time += timedelta(days=1)
            alarm = Alarm(id = self.next_id,
            alarm_time = alarm_time,
            label = label,
            )

            self.alarms.append(alarm)
            self.next_id += 1
            StorageService.save(self.alarms)
            print(f"Alarm added [{alarm.id}]")
        except Exception:
            print("Invalid time format. Use HH:MM")

    def delete_alarm(self,alarm_id):
        before  = len(self.alarms)
        self.alarms = [a for a in self.alarms 
                        if a.id != alarm_id ]
        if len(self.alarms) < before:
            StorageService.save(self.alarms)
            print("Alarm deleted.")
        else:
            print("Alarm not found")

    def check_due_alarms(self):
        now = datetime.now()
        for alarm in self.alarms:
            if(not alarm.triggered and now >= alarm.alarm_time):
                NotificationService.notify(alarm)
                alarm.triggered = True
        StorageService.save(self.alarms)            