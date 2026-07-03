from .. import database
from typing import Any
from datetime import date
from ...business.interfaces.IClientInputRepository import IClientInputRepository


class ClientInputRepository(IClientInputRepository):

    def query(self) -> list:
        with database.get_connection() as connection:
            cursor = connection.cursor()
            cursor.execute("select * from queue_project.client_input")
            results = cursor.fetchall()
            return results

    def add(
        self,
        client_input_id: int,
        name: str,
        description: str,
        error_msg: str,
        scope: str,
        start: date,
        frequency: int,
        most_recent: date,
        urgency: int,
    ) -> None:
        with database.get_connection() as connection:
            cursor = connection.cursor()
            cursor.execute(
                "Insert into queue_project.client_input (client_input_id, name, description, error_msg, scope, start, frequency, most_recent, urgency) "
                "Values (%s, %s, %s, %s, %s, %s, %s, %s, %s)",
                (
                    client_input_id,
                    name,
                    description,
                    error_msg,
                    scope,
                    start,
                    frequency,
                    most_recent,
                    urgency,
                ),
            )
            connection.commit()

    def delete(self, client_id_num: int) -> None:
        with database.get_connection() as connection:
            cursor = connection.cursor()
            cursor.execute(
                "Delete from queue_project.client_input " "Where client_input_id = %s",
                (client_id_num,),
            )
            connection.commit()

    def update(self, column: str, new_val: Any, client_id_num: int) -> None:
        with database.get_connection() as connection:
            cursor = connection.cursor()
            cursor.execute(
                "Update queue_project.client_input "
                f"Set {column} = %s "
                "Where client_input_id = %s ",
                (new_val, client_id_num),
            )
            connection.commit()


if __name__ == "__main__":
    print(ClientInputRepository.query())
