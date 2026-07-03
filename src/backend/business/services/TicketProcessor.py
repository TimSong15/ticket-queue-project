from ...presentation.interfaces.ITicketProcessor import ITicketProcessor
from ..interfaces import IClientInputRepository


class TicketProcessor(ITicketProcessor):

    def __init__(self, repository: IClientInputRepository):
        self.repository = repository

    def add_user(
        self,
        client_input_id,
        name,
        description,
        error_msg,
        scope,
        start,
        frequency,
        most_recent,
        urgency,
    ):
        self.repository.add(
            client_input_id,
            name,
            description,
            error_msg,
            scope,
            start,
            frequency,
            most_recent,
            urgency,
        )
