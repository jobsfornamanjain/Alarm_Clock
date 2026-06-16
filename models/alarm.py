from dataclass import dataclass
from datetime import datetime, timedelta
@dataclass
Class Alarm:
    id: int
    alarm_time = datetime
    label : str = ""
    triggered : bool = False