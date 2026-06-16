class StorageService:
    FILE_NAME = "alarms.json"
    def save(cls,alarms):
        data = [{"id" : a.id,
        "alarm_time":a.alarm_time.isoformat(),
        "label": a.label,
        "triggered" : a.triggered}
        for a in alarms
        ]
        with open(cls.FILE_NAME, "w") as f: 
            json.dump(data, f, indent = 2)
    
    def load(cls):
        path = Path(cls.FILE_NAME)
        if not path.exists(): return []

        try : 
            with open(cls.FILE_NAME, "r") as f:
                data = json.load(f)
            
            alarms = []
            for item in data:
                alarm.append(
                    Alarm(id = item["id"],
                    alarm_time = datetime.fromisoformat(item["alarm_time"]),
                    label = item.get("label",""),
                    triggered = item.get("triggered",False),
                    )
                )
                return alarms
            except Exception: return []