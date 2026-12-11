from dataclasses import dataclass
from datetime import datetime


VALID_STATUSES = {"ACTIVE","INACTIVE","READY"}

@dataclass
class Satellite:
    satellite_id: str
    name: str
    status: str
    launch_date: str

    def __post_init__(self):
        if not isinstance(self.satellite_id,str):
            raise TypeError("Invalid Type of ID")
        elif self.satellite_id.strip() == "":
            raise ValueError("Invalid ID")
        elif not isinstance(self.name,str):
            raise TypeError("Invalid Type of Name")
        elif self.name.strip() == "":
            raise ValueError("Invalid Name")
        elif not isinstance(self.status,str):
            raise TypeError("Invalid Type of Status") 
        elif self.status not in VALID_STATUSES:
            raise ValueError("Invalid Status")
        elif not isinstance(self.launch_date,str):
            raise TypeError("Invalid Type of launch date")
        try:
            datetime.strptime(self.launch_date, "%Y-%m-%d")
        except ValueError as error:
            raise ValueError("Invalid Launch Date") from error