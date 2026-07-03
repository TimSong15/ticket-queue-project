from abc import ABC, abstractmethod


class ITicketProcessor(ABC):

    @abstractmethod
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
        pass
