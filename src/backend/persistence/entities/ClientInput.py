# The Dataclass Way (Clean)
from dataclasses import dataclass
from datetime import date
from ...persistence.enums.Frequency import Frequency
from ...persistence.enums.Urgency import Urgency


@dataclass
class ClientInput:
    client_input_id: int
    name: str
    description: str
    error_msg: str
    scope: str
    start: date
    frequency: Frequency
    most_recent: date
    urgency: Urgency
    is_active: bool
