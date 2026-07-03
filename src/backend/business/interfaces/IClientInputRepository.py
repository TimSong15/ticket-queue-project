from abc import ABC, abstractmethod


class IClientInputRepository(ABC):

    @abstractmethod
    def query(self):
        pass

    @abstractmethod
    def add(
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

    @abstractmethod
    def delete(self, client_id_num):
        pass

    @abstractmethod
    def update(self, column, new_val, client_id_num):
        pass
